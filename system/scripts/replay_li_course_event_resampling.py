import argparse
import base64
import hashlib
import json
import re
import zlib
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp


ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "raw/papers/gpt/query/20261201-nuclear-experiment-courses/advanced-5.1.html"
COURSE_SHA256 = "509b82f44993c69b7427b945782fa2ddd8c80de63dc86c1cf18bc74ebfafa876"
OUTPUT = ROOT / "tmp/20261205-li-course-event-resampling/results.json"
ENERGY_WINDOWS = ((119, 124), (242, 247), (864, 871))
PAIR_POSITIONS = ((0, 1), (0, 2), (1, 2))
PAIR_NAMES = ("121x244", "121x867", "244x867")
MARKS = np.array([
    [1, 0, 0, 0, 0, 0],
    [0, 1, 0, 0, 0, 0],
    [1, 1, 0, 0, 0, 0],
    [1, 1, 0, 0, 1, 0],
    [0, 0, 1, 0, 0, 0],
    [0, 0, 0, 1, 0, 0],
    [0, 0, 1, 1, 0, 0],
    [0, 0, 1, 1, 0, 1],
    [0, 0, 0, 0, 1, 0],
    [0, 0, 0, 0, 0, 1],
])
ALPHA = np.array([0.15, 0.34])
RATES = np.array([
    [20 + 100 * alpha, 28 + 110 * alpha, 40 + 45 * alpha, 30 * alpha,
     100, 110, 45, 30, 170 * alpha, 170]
    for alpha in ALPHA
])


def unpack_root(encoded):
    payload = base64.b64decode(encoded, validate=True)
    offset = 0
    blocks = []
    while offset < len(payload):
        header = payload[offset:offset + 9]
        if header[:2] != b"ZL":
            raise ValueError("unsupported compressed ROOT block")
        size = int.from_bytes(header[3:6], "little")
        block = zlib.decompress(payload[offset + 9:offset + 9 + size])
        assert len(block) == int.from_bytes(header[6:9], "little")
        blocks.append(block)
        offset += 9 + size
    assert offset == len(payload)
    return b"".join(blocks)


def histogram_objects(node):
    if isinstance(node, dict):
        if node.get("fName") in {"hgg_prompt", "hgg_random"} and "fArray" in node:
            yield node
            return
        node = list(node.values())
    if isinstance(node, list):
        for child in node:
            yield from histogram_objects(child)


def unpack_array(payload):
    if isinstance(payload, list):
        return np.asarray(payload, dtype=int)
    values = np.zeros(payload["len"], dtype=int)
    position = 0
    for index in range(len(payload)):
        suffix = str(index) if index else ""
        key = f"v{suffix}"
        if key not in payload:
            break
        position = payload.get(f"p{suffix}", position)
        entries = np.atleast_1d(payload[key])
        length = payload.get(f"n{suffix}", len(entries))
        assert np.all(entries == np.rint(entries))
        values[position:position + length] = entries
        position += length
    return values


def read_saved_matrices():
    original = COURSE.read_bytes()
    if hashlib.sha256(original).hexdigest() != COURSE_SHA256:
        raise ValueError(f"unexpected source edition: {COURSE}")
    html = original.decode("utf-8")
    saved = {}
    for match in re.finditer(r"Core\.unzipJSON\((\d+),'([^']+)'\)", html):
        decoded = unpack_root(match[2])
        assert len(decoded) == int(match[1])
        for histogram in histogram_objects(json.loads(decoded)):
            axis = [histogram[key] for key in ["fXaxis", "fYaxis"]]
            assert all((item["fNbins"], item["fXmin"], item["fXmax"]) == (1500, 0, 1500) for item in axis)
            rows = unpack_array(histogram["fArray"]).reshape(1502, 1502)
            np.testing.assert_array_equal(rows, rows.T)
            saved[histogram["fName"]] = (html.count("\n", 0, match.start()) + 1, rows[1:-1, 1:-1])
        if len(saved) == 2:
            return saved
    raise ValueError("prompt and random matrices were not found")


def exact_cell_packing(matrix):
    slices = [slice(*window) for window in ENERGY_WINDOWS]
    pair_boxes = [matrix[slices[first], slices[second]] for first, second in PAIR_POSITIONS]
    shape = tuple(item.stop - item.start for item in slices)
    cells = np.array(list(np.ndindex(shape)))
    pair_map = []
    for first, second in PAIR_POSITIONS:
        pair_map.append((cells[:, first, None] == np.arange(shape[first])[None, :]).astype(int)[:, :, None] *
                        (cells[:, second, None] == np.arange(shape[second])[None, :]).astype(int)[:, None, :])
    pair_map = np.concatenate([mapping.reshape(len(cells), -1).T for mapping in pair_map])
    capacity = np.concatenate([box.ravel() for box in pair_boxes])
    objective = -np.ones(len(cells))
    limits = LinearConstraint(pair_map, 0, capacity)
    solution = milp(objective, integrality=np.ones(len(cells)), bounds=Bounds(0, np.inf),
                    constraints=limits, options={"mip_rel_gap": 0})
    if not solution.success:
        raise RuntimeError(solution.message)
    triples = np.rint(solution.x).astype(int)
    remainder = capacity - pair_map @ triples
    assert np.all(triples >= 0) and np.all(remainder >= 0)
    assert np.isclose(-solution.fun, triples.sum())
    assert np.isclose(-solution.mip_dual_bound, triples.sum())
    assert np.array_equal(remainder + pair_map @ triples, capacity)
    ec_in_first_gate = pair_boxes[1].sum(axis=0)
    ec_in_second_gate = pair_boxes[2].sum(axis=0)
    target_bin_bound = int(np.minimum(ec_in_first_gate, ec_in_second_gate).sum())
    assert triples.sum() <= target_bin_bound
    entries = int(ec_in_first_gate.sum() + ec_in_second_gate.sum())
    max_overlap = int(triples.sum())
    return {
        "peak_boxes": {key: box.tolist() for key, box in zip(PAIR_NAMES, pair_boxes)},
        "pair_totals": {key: int(box.sum()) for key, box in zip(PAIR_NAMES, pair_boxes)},
        "three_box_total_only_upper": int(min(box.sum() for box in pair_boxes)),
        "exact_cell_synthetic_min_triples": 0,
        "target_energy_binwise_upper": target_bin_bound,
        "exact_cell_synthetic_max_triples": max_overlap,
        "target_or_unique_counts_endpoint_cases": [entries, entries - max_overlap],
        "target_sum_poisson_sd_endpoint_cases": [np.sqrt(entries), np.sqrt(entries + 2 * max_overlap)],
        "target_difference_poisson_sd_endpoint_cases": [np.sqrt(entries), np.sqrt(entries - 2 * max_overlap)],
        "nonzero_integer_triple_solution_idx_relative_to_window_and_count": np.c_[cells, triples][triples > 0].tolist(),
    }


def combined_estimands(totals, scale=None):
    random_control = totals[..., 5]
    if scale is None:
        scale = np.divide(totals[..., 4], random_control, out=np.full_like(random_control, np.nan, dtype=float),
                          where=random_control > 0)
    net = (totals[..., :2] - scale[..., None] * totals[..., 2:4]).sum(axis=-2)
    first, second = np.moveaxis(net, -1, 0)
    ratio = np.divide(first, second, out=np.full_like(first, np.nan), where=second > 0)
    return np.stack([first + second, first - second, ratio], axis=-1)


def bootstrap_diagnostics():
    rng = np.random.default_rng(20261205)
    truth = combined_estimands(RATES @ MARKS)
    np.testing.assert_allclose(truth, [256, -16, 120 / 136])
    outer, resamples = 640, 700
    observed = rng.poisson(RATES, size=(outer, *RATES.shape))
    totals = observed @ MARKS
    estimates = combined_estimands(totals)
    methods = {name: [] for name in ["event_joint", "independent_histograms", "event_frozen_alpha"]}
    for start in range(0, outer, 16):
        cluster_counts = observed[start:start + 16, None, :, :]
        counts = totals[start:start + 16, None, :, :]
        joint = rng.poisson(cluster_counts, size=(len(counts), resamples, *RATES.shape)) @ MARKS
        independent = rng.poisson(counts, size=(len(counts), resamples, *totals.shape[1:]))
        alternatives = {
            "event_joint": combined_estimands(joint),
            "independent_histograms": combined_estimands(independent),
            "event_frozen_alpha": combined_estimands(joint, counts[..., 4] / counts[..., 5]),
        }
        for method, samples in alternatives.items():
            methods[method].append(samples)
    output = {}
    for name, chunks in methods.items():
        samples = np.concatenate(chunks)
        valid = np.isfinite(samples).sum(axis=1)
        lower, upper = np.nanpercentile(samples, [2.5, 97.5], axis=1)
        output[name] = {
            "median_bootstrap_sd": np.median(np.nanstd(samples, axis=1, ddof=1), axis=0).tolist(),
            "coverage_percentile_95": np.mean((lower <= truth) & (truth <= upper), axis=0).tolist(),
            "nonfinite_bootstrap_replicas": (outer * resamples - valid.sum(axis=0)).tolist(),
        }
    marks_covariance = np.einsum("sk,ki,kj->sij", RATES, MARKS, MARKS)
    totals_mean = RATES @ MARKS
    gradient = np.zeros((len(ALPHA), 2, MARKS.shape[1]))
    gradient[:, :, :2] = np.eye(2)
    gradient[:, :, 2:4] = -ALPHA[:, None, None] * np.eye(2)
    gradient[:, :, 4] = -totals_mean[:, 2:4] / totals_mean[:, [5]]
    gradient[:, :, 5] = -ALPHA[:, None] * gradient[:, :, 4]
    total_difference_gradient = np.array([[1, 1], [1, -1], [1 / 136, -120 / 136**2]])
    jacobian = total_difference_gradient @ gradient
    estimated_variance = np.einsum("sqi,sij,sqj->q", jacobian, marks_covariance, jacobian)

    frozen = jacobian.copy()
    frozen[..., 4:] = 0
    frozen_variance = np.einsum("sqi,sij,sqj->q", frozen, marks_covariance, frozen)
    diagonal_variance = np.einsum("sqi,si,sqi->q", jacobian, totals_mean, jacobian)
    return {
        "order": ["net_sum", "net_difference", "net_ratio"],
        "raw_order_per_stratum": ["P_A", "P_B", "R_A", "R_B", "control_P", "control_R"],
        "event_marks": MARKS.tolist(),
        "event_rate_per_stratum_and_mark": RATES.tolist(),
        "true_control_scaling": ALPHA.tolist(),
        "true_estimands": truth.tolist(),
        "outer_replications": outer,
        "bootstrap_draws_per_experiment": resamples,
        "sampling_sd": np.std(estimates, axis=0, ddof=1).tolist(),
        "raw_branch_and_control_covariance_per_stratum": marks_covariance.tolist(),
        "analytic_delta_sd": {
            "event_joint": np.sqrt(estimated_variance).tolist(),
            "independent_histograms": np.sqrt(diagonal_variance).tolist(),
            "event_frozen_alpha": np.sqrt(frozen_variance).tolist(),
        },
        "methods": output,
    }


def main():
    parser = argparse.ArgumentParser(description="Replay course pair projections and joint event resampling.")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    packing = {}
    for name, (line, matrix) in read_saved_matrices().items():
        packing[name] = {"html_line": line, **exact_cell_packing(matrix)}
    results = {
        "archived_course_sha256": COURSE_SHA256,
        "windows_keV": ENERGY_WINDOWS,
        "saved_pair_boxes_and_synthetic_triple_bounds": packing,
        "synthetic_event_bootstrap": bootstrap_diagnostics(),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(results, indent=2, allow_nan=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

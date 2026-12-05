import argparse
import hashlib
import json
import re
from itertools import product
from pathlib import Path

import numpy as np
from scipy.special import xlogy

from replay_li_course_event_resampling import COURSE, read_saved_matrices, unpack_array, unpack_root


ROOT = Path(__file__).resolve().parents[2]
TIME_SOURCE = COURSE.with_name("advanced-5.2.html")
TIME_SHA256 = "4dc537bd6442ac1698e07fa98e51a6fd6ab97b5435c3ba70e035c7f5cea0184e"
OUTPUT = ROOT / "tmp/20261205-li-course-background-transfer/results.json"
FOIL_EDGES = [(400, 600), (1000, 1200), (1800, 2000), (2800, 3000)]
SM_WINDOWS = {121: (119, 124), 244: (242, 247), 867: (864, 871),
              964: (961, 968), 1112: (1109, 1116), 1408: (1404, 1412)}
GD_WINDOWS = {344: (342, 347), 411: (409, 414), 779: (776, 782), 1299: (1296, 1303)}
WIDTH_SCALE = 360 / 5200


def pick_histogram(node, name):
    if isinstance(node, dict):
        if node.get("fName") == name and "fArray" in node:
            return node
        node = node.values()
    elif not isinstance(node, list):
        return None
    for child in node:
        match = pick_histogram(child, name)
        if match is not None:
            return match
    return None


def time_controls():
    content = TIME_SOURCE.read_bytes()
    if hashlib.sha256(content).hexdigest() != TIME_SHA256:
        raise ValueError(f"unexpected course version: {TIME_SOURCE}")
    line = content.decode("utf-8").splitlines()[8037]
    match = re.search(r"Core\.unzipJSON\((\d+),'([^']+)'\)", line)
    decoded = unpack_root(match[2])
    assert len(decoded) == int(match[1])
    hist = pick_histogram(json.loads(decoded), "hdt_sym")
    axis = hist["fXaxis"]
    edges = np.linspace(axis["fXmin"], axis["fXmax"], axis["fNbins"] + 1)
    center, counts = (edges[1:] + edges[:-1]) / 2, unpack_array(hist["fArray"])[1:-1]
    shells = []
    for low, high in FOIL_EDGES:
        positive = (low <= center) & (center < high)
        negative = (-high < center) & (center <= -low)
        plus, minus = int(counts[positive].sum()), int(counts[negative].sum())
        assert plus == minus
        shells.append({"abs_delay_low_high_ns": [low, high], "unordered_pairs": plus})
    counts_in_shells = np.array([entry["unordered_pairs"] for entry in shells])
    prediction_ratio = np.array([1, (3000 - 2900) / (3000 - 500)])
    observed = counts_in_shells[-1] / counts_in_shells[0]
    return {
        "equal_width_200ns_shells": shells,
        "matched_positive_and_negative_are_symmetrized": True,
        "late_to_early_observed": float(observed),
        "late_to_early_flat_triangular_models": prediction_ratio.tolist(),
        "conditional_rank1_triangle_accidental_window_ratio": 180 * (6000 - 180) / 2600**2,
        "nominal_width_ratio": WIDTH_SCALE,
    }


def residual_and_scale(rows, scale, scale_se):
    for row in rows:
        prompt, random = row["prompt"], row["random"]
        row["predicted_prompt_from_random"] = scale * random
        row["residual_prompt_minus_scaled_random"] = prompt - scale * random
        row["conditional_residual_sd_diagnostic"] = float(np.sqrt(prompt + scale**2 * random + scale_se**2 * random**2))


def real_matrix_transfer():
    snapshots = read_saved_matrices()
    rows = []
    for first, second in product(SM_WINDOWS, GD_WINDOWS):
        box = slice(*SM_WINDOWS[first]), slice(*GD_WINDOWS[second])
        counts = [int(snapshots[key][1][box].sum()) for key in ["hgg_prompt", "hgg_random"]]
        rows.append({"Sm_peak_keV": first, "Gd_peak_keV": second, "prompt": counts[0], "random": counts[1]})
    anchor = [row for row in rows if row["Sm_peak_keV"] == 1408]
    anchor_prompt, anchor_random = [sum(row[key] for row in anchor) for key in ["prompt", "random"]]
    scale = anchor_prompt / anchor_random
    scale_se = np.sqrt(anchor_prompt + scale**2 * anchor_random) / anchor_random
    high_holdout = [row for row in rows if row["Sm_peak_keV"] in {867, 964, 1112}]
    stress = [row for row in rows if row["Sm_peak_keV"] in {121, 244}]
    residual_and_scale(high_holdout, scale, scale_se)
    residual_and_scale(stress, scale, scale_se)
    return {
        "sm_windows_keV": SM_WINDOWS,
        "gd_windows_keV": GD_WINDOWS,
        "same_decay_cross_daughter_negative_control": True,
        "anchor_Sm_1408_control": anchor,
        "anchor_prompt_random_totals": [anchor_prompt, anchor_random],
        "anchor_effective_scale": scale,
        "anchor_conditional_scale_sd_if_independent_poisson": scale_se,
        "high_energy_holdout": high_holdout,
        "low_energy_stress": stress,
    }


def grouped_fits(prompt, random):
    shape = prompt.shape
    model_axes = {
        "pooled": (0, 1, 2),
        "energy_pair": (0,),
        "block_energy_pair": (),
    }
    result = {}
    for name, axes in model_axes.items():
        numerator = prompt.sum(axis=axes, keepdims=True)
        denominator = random.sum(axis=axes, keepdims=True)
        assert np.all(denominator > 0)
        result[name] = np.broadcast_to(numerator / denominator, shape).copy()
    return result


def target_summary(scales, prompt, random):
    prediction = random * scales
    observed, expected = prompt.sum(), prediction.sum()
    log_terms = xlogy(prompt, prompt / np.maximum(prediction, 1e-12))
    deviance = 2 * (np.sum(log_terms) - observed + expected)
    return {
        "total_expected_accidentals": float(expected),
        "net_candidate_count": float(observed - expected),
        "raw_holdout_prediction_deviance": float(deviance),
        "heldout_residual_by_block": (prompt - prediction).sum(axis=(1, 2)).tolist(),
    }


def synthetic_holdout():
    rng = np.random.default_rng(20261205)
    block = np.array([0.065, 0.095, 0.160, 0.240, 0.265, 0.180])[:, None, None]
    detector = np.array([0.80, 1.30])[None, :, None]
    energy = np.array([1.18, 0.88])[None, None, :]
    actual = block * detector * energy
    train_random_mean = np.broadcast_to(np.array([[0.85, 1.15], [1.25, 0.9]]) * 3200, actual.shape)
    validation_mean = np.broadcast_to(np.array([[200, 1000], [350, 350]])[None, :, :], actual.shape)
    target_mean = np.array([0.2, 0.3, 0.6, 1.3, 1.6, 0.8])[:, None, None] * np.array([[150, 90], [1700, 240]])
    injected = np.zeros_like(actual)
    injected[3, 1, 0] = 120
    injected[4, 1, 0] = 120
    exact_expected_scales = grouped_fits(train_random_mean * actual, train_random_mean)
    expected_bias = {
        name: float(np.sum(target_mean * (actual - fitted)))
        for name, fitted in exact_expected_scales.items()
    }
    assert abs(expected_bias["block_energy_pair"]) < 1e-10
    fixed_control_random = rng.poisson(train_random_mean)
    fixed_control_prompt = rng.poisson(train_random_mean * actual)
    models = grouped_fits(fixed_control_prompt, fixed_control_random)
    models["window_width_only"] = np.broadcast_to(WIDTH_SCALE, actual.shape)
    fixed_valid_random = rng.poisson(validation_mean)
    fixed_valid_prompt = rng.poisson(validation_mean * actual)
    fixed_target_random = rng.poisson(target_mean)
    fixed_target_prompt = rng.poisson(target_mean * actual + injected)
    fixed_examples = {
        name: {"null_control": target_summary(fitted, fixed_valid_prompt, fixed_valid_random),
               "target_with_injection": target_summary(fitted, fixed_target_prompt, fixed_target_random)}
        for name, fitted in models.items()
    }
    replications = 5000
    train_shape = (replications, *actual.shape)
    train_prompt = rng.poisson(train_random_mean * actual, size=train_shape)
    train_random = rng.poisson(train_random_mean, size=train_shape)
    target_random = rng.poisson(target_mean, size=train_shape)
    target_prompt_false = rng.poisson(target_mean * actual, size=train_shape)
    target_prompt_true = target_prompt_false + rng.poisson(injected, size=train_shape)
    results = {}
    for name, axes in {
        "pooled": (1, 2, 3),
        "energy_pair": (1,),
        "block_energy_pair": (),
        "window_width_only": (),
    }.items():
        fit_prompt = train_prompt.sum(axis=axes, keepdims=True)
        fit_random = train_random.sum(axis=axes, keepdims=True)
        scale = fit_prompt / fit_random if name != "window_width_only" else np.full_like(fit_prompt, WIDTH_SCALE, dtype=float)
        scale_var = (fit_prompt + scale**2 * fit_random) / fit_random**2
        if name == "window_width_only":
            scale_var = np.zeros_like(scale_var)
        total_random = target_random.sum(axis=axes, keepdims=True)
        unique_axes = tuple(range(1, scale_var.ndim))
        scale_term = (total_random**2 * scale_var).sum(axis=unique_axes)
        pred_total = (scale * target_random).sum(axis=(1, 2, 3))
        rand_term = (scale**2 * target_random).sum(axis=(1, 2, 3))
        null_net = target_prompt_false.sum(axis=(1, 2, 3)) - pred_total
        inj_net = target_prompt_true.sum(axis=(1, 2, 3)) - pred_total
        se = np.sqrt(target_prompt_false.sum(axis=(1, 2, 3)) + rand_term + scale_term)
        results[name] = {
            "mean_null_net": float(null_net.mean()),
            "mean_injected_net": float(inj_net.mean()),
            "null_sd": float(null_net.std(ddof=1)),
            "nominal_one_sided_5_rate": float(np.mean(null_net > 1.645 * se)),
        }
    return {
        "strata_shape_blocks_detector_pairs_energy_classes": actual.shape,
        "true_alpha": actual.tolist(),
        "control_training_random_mean": train_random_mean.tolist(),
        "heldout_null_random_mean": validation_mean.tolist(),
        "target_random_mean": target_mean.tolist(),
        "injected_signal": int(injected.sum()),
        "pure_scale_bias_at_population_means": expected_bias,
        "single_fixed_training_and_heldout_draws": fixed_examples,
        "replications": replications,
        "simulation_coverage_diagnostics": results,
    }


def main():
    parser = argparse.ArgumentParser(description="Check course accidental-background scale transfer.")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    output = {
        "time_projection": time_controls(),
        "real_matrix_transfer": real_matrix_transfer(),
        "synthetic_holdout": synthetic_holdout(),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2, allow_nan=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

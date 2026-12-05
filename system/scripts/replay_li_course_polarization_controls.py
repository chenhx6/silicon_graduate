import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pymupdf
from scipy.optimize import minimize
from scipy.special import expit, xlogy


ROOT = Path(__file__).resolve().parents[2]
PDF = ROOT / "raw/papers/gpt/query/20261119-polarization-delta-collection/10.1088_1748-0221_18_11_p11031.pdf"
PDF_SHA256 = "5a7c8af47e870e6ba44f04450e81cab04555731d9c50673b03c17bace68b68c9"
THESIS = ROOT / "raw/theses/gpt/query/20261119-international-nuclear-structure/W594465998.pdf"
THESIS_SHA256 = "096fc82973057ae9e8f33671e8d15a2691eff42d0706c687b51132f37b2c5f85"
OUTPUT = ROOT / "tmp/20261205-li-course-polarization-controls/results.json"
ASYMMETRIES = (0.05, -0.05)
TRUE_RATE = np.array([160., 15., 25., 64.4, 75.6])
WITNESS_EXPOSURE = np.array([4., 4.])
CALIBRATION_TOTAL = 6000


def filmer_table_crosscheck():
    rows = [(346.9, 775, 557, 0.18), (356.6, 240, 229, 0.03)]
    geometry = 1.10
    output = []
    for energy, perpendicular, parallel, printed in rows:
        def contrast(weighted_perp, weighted_par):
            return (weighted_perp - weighted_par) / (weighted_perp + weighted_par)

        assert np.isclose(contrast(geometry, geometry), 0)
        output.append({
            "energy_keV": energy,
            "measured_net_perp_and_par": [perpendicular, parallel],
            "published_asymmetry": printed,
            "appendix_E3": contrast(perpendicular, parallel),
            "printed_equation_4_11": contrast(geometry * perpendicular, parallel),
            "zero_preserving_using_literal_4_10": contrast(perpendicular, geometry * parallel),
        })
    return output


def calibration_from_pdf(page):
    drawings = {path["seqno"]: path for path in page.get_drawings()}
    energies = [244.7, 344.3, 476.0, 661.7, 778.9, 964.1, 1408.0]
    output = {}
    for energy in energies:
        values = {}
        for run, frame, paths in [
            ("eu_source", 206, [154, 155, 156]),
            ("uranium_fission", 81, [29, 30, 31]),
        ]:
            box = drawings[frame]["rect"]
            target_x = box.x0 + (np.log10(energy) - 2) * box.width / 2
            ordinates = []
            for path_id in paths:
                items = drawings[path_id]["items"]
                points = np.array([tuple(items[0][1]), *(tuple(item[2]) for item in items)])
                assert points[0, 0] <= target_x <= points[-1, 0]
                height = np.interp(target_x, points[:, 0], points[:, 1])
                ordinates.append(float(0.97 + (box.y1 - height) / box.height * 0.10))
            center, lower, upper = ordinates
            assert lower <= center <= upper
            values[run] = {"a": center, "drawn_corridor": [lower, upper]}
        ratio = values["eu_source"]["a"] / values["uranium_fission"]["a"]
        values["A_if_true_zero_and_use_eu_on_fission"] = (ratio - 1) / (ratio + 1)
        output[str(energy)] = values
    return output


def response(asymmetry, witness):
    fractions = np.array([1 + asymmetry, 1 - asymmetry]) / 2
    target_and_side = np.vstack((np.column_stack((fractions, np.eye(2), np.eye(2))),
                                 np.column_stack((np.zeros(2), 4 * np.eye(2), np.zeros((2, 2))))))
    if witness is None:
        return target_and_side
    companion = np.column_stack((np.zeros((2, 3)), np.diag(witness)))
    return np.vstack((target_and_side, companion))


def mean_counts(rates, asymmetry, geometry, witness):
    factors = np.tile([1, geometry], 2 if witness is None else 3)
    return factors * (response(asymmetry, witness) @ rates)


def fit(counts, calibration, asymmetry, witness, fixed_geometry=None):
    use = len(counts) if witness is not None else 4
    selected = counts[:use]
    scale = max(1., sum(selected[:2]))
    ref_perp, ref_par = calibration
    geometry_estimate = (ref_par + 0.5) / (ref_perp + 0.5)
    if witness is None and np.all(selected[:2] >= selected[2:] / 4):
        shape = np.array([1, geometry_estimate])
        continuum = (selected[2:] / shape) / 4
        unresolved = selected[:2] / shape - continuum
        return 0., np.r_[0., continuum, unresolved], geometry_estimate
    design = response(asymmetry, witness)
    parallel = np.arange(use) % 2 == 1

    def objective(params):
        geometry = np.exp(params[-1]) if fixed_geometry is None else fixed_geometry
        factors = np.where(parallel, geometry, 1.)
        weighted = factors[:, None] * design
        mean = scale * (weighted @ params[:5])
        log_probability = np.log(geometry) - np.log1p(geometry)
        log_complement = -np.log1p(geometry)
        residual = 1 - selected / mean
        deviance = np.sum(mean - selected + xlogy(selected, selected / mean))
        control = (xlogy(ref_par, ref_par / sum(calibration)) - ref_par * log_probability
                   + xlogy(ref_perp, ref_perp / sum(calibration)) - ref_perp * log_complement)
        gradient_rates = scale * (weighted.T @ residual)
        if fixed_geometry is not None:
            return (deviance + control) / scale, gradient_rates / scale
        gradient_geometry = (residual[parallel] @ mean[parallel]
                             + sum(calibration) * expit(params[-1]) - ref_par)
        return (deviance + control) / scale, np.r_[gradient_rates, gradient_geometry] / scale

    estimate = [0.46, 0.05, 0.05, 0.18, 0.18]
    bounds = [(1e-10, None)] * len(estimate)
    if fixed_geometry is None:
        estimate.append(np.log(geometry_estimate))
        bounds.append((-1, 1))
    result = minimize(objective, estimate, jac=True, bounds=bounds,
                      method="L-BFGS-B", options={"ftol": 1e-12, "gtol": 1e-8, "maxiter": 300, "maxls": 50})
    if not result.success:
        raise RuntimeError(result.message)
    geometry = np.exp(result.x[-1]) if fixed_geometry is None else fixed_geometry
    return 2 * scale * result.fun, result.x[:5] * scale, geometry


def counterexample(geometry):
    alternate = TRUE_RATE.copy()
    alternate[3:] += TRUE_RATE[0] * ASYMMETRIES[0] * np.array([1., -1.])
    first = mean_counts(TRUE_RATE, ASYMMETRIES[0], geometry, None)
    second = mean_counts(alternate, ASYMMETRIES[1], geometry, None)
    assert (alternate >= 0).all() and np.allclose(first, second, rtol=0, atol=1e-12)
    return {
        "plus_rates": TRUE_RATE.tolist(),
        "minus_rates": alternate.tolist(),
        "same_expected_peak_and_sideband": first.tolist(),
        "plus_companion_expected": mean_counts(TRUE_RATE, ASYMMETRIES[0], geometry, WITNESS_EXPOSURE)[4:].tolist(),
        "minus_companion_expected": mean_counts(alternate, ASYMMETRIES[1], geometry, WITNESS_EXPOSURE)[4:].tolist(),
    }


def trials(geometry, source_geometry):
    rng = np.random.default_rng(20261205)
    models = [
        ("sidebands_only", None, None),
        ("matched_companion_and_run_cal", WITNESS_EXPOSURE, None),
        ("matched_companion_borrowed_source_cal", WITNESS_EXPOSURE, source_geometry),
        ("mistaken_companion_transfer", np.array([3.6, 4.4]), None),
    ]

    def fit_models(counts, calibration):
        records = {}
        for name, witness, fixed in models:
            values = [fit(counts, calibration, asymmetry, witness, fixed) for asymmetry in ASYMMETRIES]
            records[name] = {
                "twice_loglike_plus_minus_minus": values[1][0] - values[0][0],
                "fits": [
                    {"deviance": dev, "rates": rates.tolist(), "a": float(calibration_ratio)}
                    for dev, rates, calibration_ratio in values
                ],
            }
        return records

    scale = 4
    expected = scale * mean_counts(TRUE_RATE, ASYMMETRIES[0], geometry, WITNESS_EXPOSURE)
    ref_p = geometry / (1 + geometry)
    ref_par = int(round(CALIBRATION_TOTAL * ref_p))
    nominal_calibration = (CALIBRATION_TOTAL - ref_par, ref_par)
    probe = np.rint(expected).astype(int)
    results = fit_models(probe, nominal_calibration)
    power = {}
    sample_size = 128
    for asymmetry in ASYMMETRIES:
        expected = scale * mean_counts(TRUE_RATE, asymmetry, geometry, WITNESS_EXPOSURE)
        draws = rng.poisson(expected, size=(sample_size, 6))
        reference = rng.binomial(CALIBRATION_TOTAL, ref_p, size=sample_size)
        scores = {name: [] for name, _, _ in models}
        for counts, parallel in zip(draws, reference):
            calibration = (CALIBRATION_TOTAL - int(parallel), int(parallel))
            compared = fit_models(counts, calibration)
            for name, rows in compared.items():
                scores[name].append(rows["twice_loglike_plus_minus_minus"])
        power[str(asymmetry)] = {
            name: {
                "plus_preferred": int(np.sum(np.asarray(score) > 1e-4)),
                "minus_preferred": int(np.sum(np.asarray(score) < -1e-4)),
                "tied": int(np.sum(np.abs(score) <= 1e-4)),
                "median_twice_loglike_plus_minus_minus": float(np.median(score)),
            }
            for name, score in scores.items()
        }
    return {
        "order": ["peak_perp", "peak_par", "side_perp", "side_par", "companion_perp", "companion_par"],
        "synthetic_rounded_expectation_counts": probe.tolist(),
        "synthetic_unpolarized_perp_and_par": nominal_calibration,
        "synthetic_rate_scale": scale,
        "hypotheses_A": ASYMMETRIES,
        "fit_at_rounded_expectation": results,
        "replications_per_hypothesis": sample_size,
        "preference_counts_without_decision_threshold": power,
    }


def main():
    parser = argparse.ArgumentParser(description="Replay published polarimeter controls and a peak-overlap inference exercise.")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    for path, expected in [(PDF, PDF_SHA256), (THESIS, THESIS_SHA256)]:
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"unexpected source PDF: {path}")
    with pymupdf.open(PDF) as paper:
        table = calibration_from_pdf(paper[14])
    matched = table["476.0"]["uranium_fission"]["a"]
    borrowed = table["476.0"]["eu_source"]["a"]
    output = {
        "pdf_sha256": {PDF.name: PDF_SHA256, THESIS.name: THESIS_SHA256},
        "exill_urban_figure7": table,
        "agata_filmer_tables_D1_E1": filmer_table_crosscheck(),
        "synthetic_exact_nonidentifiability": counterexample(matched),
        "synthetic_peak_sideband_and_companion_likelihood": trials(matched, borrowed),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

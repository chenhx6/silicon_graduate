import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares, minimize
from scipy.special import xlogy

from replay_li_course_close_peaks import (
    AUXILIARY_EXPOSURE, BACKGROUND, CUTOFF, EDGES, SHIFTS, SIGMAS, STRONG_AREA,
    STRONG_FRACTIONS, TAIL_AREA, templates, left_tail_fraction, statistics,
)
from replay_li_course_decay_block_holdout import checked_bytes
from replay_li_course_event_resampling import ROOT
from replay_li_course_gain_alignment import COURSE, SPECTRUM, deviance_terms, fit_saved_peak, peak_fraction


OUTPUT = ROOT / "tmp/20261208-li-course-tail-transfer/results.json"
SEED = 2026120809
SLOPE = 1.189801090
PEAKS = [(121.7817, 135.9, 3.), (244.6974, 239.1, 3.5), (344.2785, 322.9, 3.5),
         (356.0129, 332.7, 3.5), (778.9045, 688.3, 4.5), (867.378, 762.7, 6.)]
PHYSICS_TRIALS = 192
TARGET_TAU = 1.10
REMOTE_TAU = 2.60
SPARSE_CONTROL = 0.25
RICH_CONTROL = 10.
CONTROL_EDGES = np.linspace(-12, 7, 77)
CONTROL_SCALE = np.array([650., 115., 150.])


def asymmetric_peak(edges, counts, guess, half_range, nominal):
    centers = (edges[1:] + edges[:-1]) / 2
    chosen = np.flatnonzero(np.abs(centers - guess) < half_range)
    bins = edges[chosen[0]:chosen[-1] + 2]
    values = counts[chosen]
    base = np.median(np.r_[values[:4], values[-4:]])
    axis = (centers[chosen] - guess) / half_range
    area_scale = nominal["gaussian_area"]

    def residual(params):
        center, sigma, core, tail, tau, height, tilt = params
        mean = area_scale * (core * peak_fraction(bins, center, sigma)
                             + tail * left_tail_fraction(bins, center, sigma, tau))
        mean += base * height * (1 + tilt * axis)
        return np.sign(values - mean) * np.sqrt(deviance_terms(values, mean))

    solutions = [
        least_squares(
            residual, [nominal["centroid_ch"], nominal["sigma_ch"], 0.9, 0.12, tau, 0.9, 0],
            bounds=([guess - 1.2, .22, 0, 0, .22, .001, -.98],
                    [guess + 1.2, 3, 3, 4, 4., 5, .98]),
            x_scale="jac", max_nfev=650,
        )
        for tau in (.45, 1., 2.5)
    ]
    fit = min((result for result in solutions if result.success), key=lambda result: result.cost)
    center, sigma, core, tail, tau, height, tilt = fit.x
    return {
        "centroid_ch": float(center), "sigma_keV": float(sigma * SLOPE), "tail_scale_keV": float(tau * SLOPE),
        "tail_fraction": float(tail / (core + tail)),
        "deviance_and_dof": [float(2 * fit.cost), len(values) - 7],
    }


def predict_wings(edges, observed, guess, radius, sigma, donor):
    center = guess
    centers = (edges[1:] + edges[:-1]) / 2
    bins = np.flatnonzero(np.abs(centers - center) < radius)
    count = observed[bins]
    x_axis = centers[bins]
    raw_edges = edges[bins[0]:bins[-1] + 2]
    left = (-4 * sigma <= x_axis - center) & (x_axis - center < -2 * sigma)
    right = (2 * sigma <= x_axis - center) & (x_axis - center < 4 * sigma)
    train = ~(left | right)
    offset = (x_axis - center) / radius
    baseline = np.median(count[train & (np.abs(offset) > .75)])
    scale = count[train].sum()
    tail_fraction = donor["tail_fraction"] if donor else 0.
    tau = donor["tail_scale_keV"] / SLOPE if donor else 1.

    def expectation(params):
        shift, width, area, background, tilt = params
        shape = (1 - tail_fraction) * peak_fraction(raw_edges, center + shift, width)
        shape += tail_fraction * left_tail_fraction(raw_edges, center + shift, width, tau)
        return scale * area * shape + baseline * background * (1 + tilt * offset)

    def residual(params):
        mean = expectation(params)[train]
        return np.sign(count[train] - mean) * np.sqrt(deviance_terms(count[train], mean))

    result = least_squares(residual, [0., sigma, .7, 1., 0.],
                           bounds=([-1., .25, 0, .01, -.98], [1., 2., 3, 5, .98]), max_nfev=600)
    if not result.success:
        raise RuntimeError("masked wing fit failed")
    mean = expectation(result.x)
    return {
        "held_out_bins_left_right": [int(left.sum()), int(right.sum())],
        "held_out_count_left_right": [int(count[left].sum()), int(count[right].sum())],
        "held_out_residual_left_right": [float((count - mean)[left].sum()), float((count - mean)[right].sum())],
        "held_out_deviance": float(deviance_terms(count[~train], mean[~train]).sum()),
    }


def course():
    import ROOT as pyroot

    checked_bytes(SPECTRUM, "325abf060662377c41ad610699b7786d171c13aa9979cbb95dac9e3220d68fa9")
    checked_bytes(COURSE, "8a47c3559e05b57804dd89c7332e31bba74381e733e8f69fd426b3a541cf68a5")
    with pyroot.TFile.Open(str(SPECTRUM)) as source:
        hist = source.Get("h0")
        slots = range(1, hist.GetNbinsX() + 1)
        edges = np.array([hist.GetBinLowEdge(slot) for slot in range(1, len(slots) + 2)])
        observed = np.array([hist.GetBinContent(slot) for slot in slots])
    centers = (edges[1:] + edges[:-1]) / 2
    results = {}
    for energy, guess, radius in PEAKS:
        nominal = fit_saved_peak(edges, observed, guess, radius)
        u = (centers - nominal["centroid_ch"]) / nominal["sigma_ch"]
        left = observed[(-4 <= u) & (u < -2)]
        right = observed[(2 <= u) & (u < 4)]
        diagnostic = (left.mean() - right.mean()) / (left.mean() + right.mean())
        results[str(energy)] = {
            "signed_gross_wing_asymmetry": float(diagnostic),
            "left_right_gross_counts": [int(left.sum()), int(right.sum())],
            "left_right_bins": [len(left), len(right)],
            "single_core_deviance_and_dof": [nominal["deviance"], nominal["dof"]],
            "asymmetric_nominal_window": asymmetric_peak(edges, observed, guess, radius, nominal),
            "asymmetric_wide_window": asymmetric_peak(edges, observed, guess, radius + 1.5, nominal),
        }
    donors = {energy: results[energy]["asymmetric_nominal_window"] for energy in ("244.6974", "778.9045")}
    wings = {}
    for energy, nominal_center, sigma in [(356.0129, 332.7, .69), (867.378, 762.7, .82)]:
        wings[str(energy)] = {
            label: predict_wings(edges, observed, nominal_center, 6., sigma, donor)
            for label, donor in {"symmetric": None, **donors}.items()
        }
    return {"line_fits": results, "masked_wing_transfer": wings}


def target_design(shifts, tau):
    design = templates(shifts)
    for idx, (shift, width, fraction) in enumerate(zip(shifts, SIGMAS, STRONG_FRACTIONS, strict=True)):
        design[idx, :, 2] = fraction * left_tail_fraction(EDGES, shift, width, tau)
    return design.reshape(-1, 4)


def isolated_shape(tau):
    return np.array([peak_fraction(CONTROL_EDGES, 0, .80),
                     left_tail_fraction(CONTROL_EDGES, 0, .80, tau),
                     np.diff(CONTROL_EDGES) / np.ptp(CONTROL_EDGES)]).T


def isolated_mean(tau, exposure):
    return exposure * (isolated_shape(tau) @ CONTROL_SCALE)


def isolated_fit(counts, exposure):
    def objective(params):
        core_tail_background = CONTROL_SCALE * params[:3]
        mean = exposure * isolated_shape(params[3]) @ core_tail_background + 1e-12
        return float(np.sum(mean - xlogy(counts, mean)))

    starts = [[1., 1., 1., 1.1], [1., 1., 1., 2.6]]
    fits = [minimize(objective, start, method="L-BFGS-B",
                     bounds=[(0.001, 8)] * 3 + [(.35, 4.5)], options={"ftol": 2e-12}) for start in starts]
    best = min((fit for fit in fits if fit.success), key=lambda fit: fit.fun)
    return float(best.x[3]), float(
        CONTROL_SCALE[1] * best.x[1] / (CONTROL_SCALE[:2] @ best.x[:2])
    )


def replay():
    rng = np.random.default_rng(SEED)
    modes = ("oracle_shape", "remote_rich_shape", "matched_sparse_shape", "matched_rich_shape")
    true_template = target_design(SHIFTS, TARGET_TAU)
    validation = {}
    for weak in (0., 24., 65.):
        rows = {label: [] for label in modes}
        shapes = {label: [] for label in modes}
        for index in range(PHYSICS_TRIALS):
            observed = rng.poisson(true_template @ [weak, STRONG_AREA, TAIL_AREA, BACKGROUND])
            shifts = SHIFTS + rng.normal(0, .075, len(SHIFTS))
            tail_aux = int(rng.poisson(AUXILIARY_EXPOSURE * TAIL_AREA))
            sparse_counts = rng.poisson(isolated_mean(TARGET_TAU, SPARSE_CONTROL))
            rich_counts = sparse_counts + rng.poisson(isolated_mean(TARGET_TAU, RICH_CONTROL - SPARSE_CONTROL))
            remote_counts = rng.poisson(isolated_mean(REMOTE_TAU, RICH_CONTROL))
            options = {
                "oracle_shape": (TARGET_TAU, TAIL_AREA / (TAIL_AREA + STRONG_AREA)),
                "remote_rich_shape": isolated_fit(remote_counts, RICH_CONTROL),
                "matched_sparse_shape": isolated_fit(sparse_counts, SPARSE_CONTROL),
                "matched_rich_shape": isolated_fit(rich_counts, RICH_CONTROL),
            }
            for mode, (shape, fraction) in options.items():
                shapes[mode].append([shape, fraction])
                design = target_design(shifts, shape)
                rows[mode].append(statistics(observed, design, tail_aux, weak, upper=index < 96))
        validation[str(weak)] = {}
        for label, records in rows.items():
            array = np.array(records, dtype=float)
            tau, fraction = np.asarray(shapes[label]).T
            validation[str(weak)][label] = {
                "mean_weak_area": float(array[:, 0].mean()),
                "above_nominal_q0_cutoff": int((array[:, 1] > CUTOFF).sum()),
                "included_in_one_sided_upper": int((array[:, 2] <= CUTOFF).sum()),
                "median_upper_first_96": float(np.median(array[:96, 3])),
                "estimated_tau_quantiles": np.quantile(tau, [.16, .5, .84]).tolist(),
                "estimated_tail_fraction_quantiles": np.quantile(fraction, [.16, .5, .84]).tolist(),
                "tau_at_either_bound": int((np.isclose(tau, .35) | np.isclose(tau, 4.5)).sum()),
            }
    return {"trials_per_weak_area": PHYSICS_TRIALS, "target_loss_scale_keV": TARGET_TAU,
            "remote_loss_scale_keV": REMOTE_TAU, "isolated_control_exposures": [SPARSE_CONTROL, RICH_CONTROL],
            "results": validation}


def deterministic_checks():
    cases = {}
    for label, true_tau, fitted_tau, weak in (
        ("false_line", TARGET_TAU, REMOTE_TAU, 0.),
        ("lost_line", REMOTE_TAU, TARGET_TAU, 24.),
    ):
        search = target_design(SHIFTS, true_tau) @ [weak, STRONG_AREA, TAIL_AREA, BACKGROUND]
        aux = AUXILIARY_EXPOSURE * TAIL_AREA
        fitted = target_design(SHIFTS, fitted_tau)
        estimate, q_zero, q_truth, _ = statistics(search, fitted, aux, weak, upper=False)
        _, scaled_q_zero, scaled_q_truth, _ = statistics(8 * search, fitted, 8 * aux, 8 * weak, upper=False)
        assert np.allclose([scaled_q_zero, scaled_q_truth], 8 * np.array([q_zero, q_truth]), atol=2e-5)
        cases[label] = {
            "true_tau_keV": true_tau, "fitted_tau_keV": fitted_tau, "injected_weak_area_per_unit_exposure": weak,
            "expected_fit_weak_area_per_unit_exposure": estimate, "q0_at_32_exposure": 32 * q_zero,
            "q_truth_at_32_exposure": 32 * q_truth,
        }
    wing_means = TAIL_AREA * left_tail_fraction(np.array([-8., -5., -3.]), 0., .8, TARGET_TAU)
    return {"transfer_bias": cases, "illustrative_tail_counts_in_two_control_windows": wing_means.tolist()}


def main():
    parser = argparse.ArgumentParser(description="Replay isolated HPGe line tails and transfer to a weak blend.")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    result = {"course_isolated_line_diagnostics": course(), "simulation": replay(),
              "expected_count_checks": deterministic_checks(), "seed": SEED}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(args.output)


if __name__ == "__main__":
    main()

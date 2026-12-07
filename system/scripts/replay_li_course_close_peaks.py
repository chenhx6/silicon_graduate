import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, least_squares, minimize
from scipy.special import xlogy
from scipy.stats import exponnorm

from replay_li_course_decay_block_holdout import checked_bytes
from replay_li_course_gain_alignment import ARCHIVE, COURSE, SPECTRUM, deviance_terms, peak_fraction
from replay_li_course_event_resampling import ROOT


OUTPUT = ROOT / "tmp/20261207-li-course-close-peaks/results.json"
BA = ARCHIVE / "20261202-li-course-case-followup/Ba-133_tables.pdf"
SEED = 2026120705
SEPARATION = 80.9979 - 79.6142
EDGES = np.linspace(-9, 7, 65)
SHIFTS = np.array([-0.95, -0.38, 0.45, 1.05])
SIGMAS = np.array([.70, .78, .84, .92])
STRONG_FRACTIONS = np.array([.44, .30, .17, .09])
WEAK_FRACTIONS = STRONG_FRACTIONS[::-1]
STRONG_AREA = 650.
TAIL_AREA = 115.
TAIL_TIME = 1.35
BACKGROUND = 440.
AUXILIARY_EXPOSURE = .35
CUTOFF = 2.705543454095404
REPEATS = 192
CALIBRATION_TRIALS = 384
MODES = ("aligned_symmetric", "native_symmetric", "aligned_tail_control", "native_tail_control")
SCALES = np.array([60., 650., 115., 440.])


def left_tail_fraction(edges, center, width, time):
    return -np.diff(exponnorm.cdf((center - edges) / width, time / width))


def empirical():
    import ROOT as pyroot

    checked_bytes(SPECTRUM, "325abf060662377c41ad610699b7786d171c13aa9979cbb95dac9e3220d68fa9")
    checked_bytes(COURSE, "8a47c3559e05b57804dd89c7332e31bba74381e733e8f69fd426b3a541cf68a5")
    checked_bytes(BA, "852dbcd8e7928652db8e1dbc88ea26128418c1c04227fb426f6794c5f854ce1b")
    with pyroot.TFile.Open(str(SPECTRUM)) as stream:
        hist = stream.Get("h0")
        slots = range(1, hist.GetNbinsX() + 1)
        axis = np.array([hist.GetBinCenter(index) for index in slots])
        counts = np.array([hist.GetBinContent(index) for index in slots])
        width = hist.GetBinWidth(1)
    projected_separation = SEPARATION / 1.189801090
    records = {}
    for window in (3.0, 4.5, 6.0):
        selected = np.abs(axis - 101.7) < window
        x_axis, count = axis[selected], counts[selected]
        edges = np.r_[x_axis - width / 2, x_axis[-1] + width / 2]
        offset = (x_axis - 101.7) / window

        def fit(mode):
            start = [101.9, .70, 4.7, .1, 0.]
            low = [100.8, .25, .01, .001, -.95]
            high = [103., 2.0, 10., 4., .95]
            if mode != "one":
                start.append(.4)
                low.append(0.)
                high.append(6.)
            if mode == "double_tail":
                start.append(.2)
                low.append(0.)
                high.append(6.)

            def residual(params):
                center, sigma, strong, background, tilt = params[:5]
                mean = strong * 1e6 * peak_fraction(edges, center, sigma) + background * 1e5 * (1 + tilt * offset)
                if mode != "one":
                    mean += params[5] * 1e6 * peak_fraction(edges, center - projected_separation, sigma)
                if mode == "double_tail":
                    mean += params[6] * 1e6 * left_tail_fraction(edges, center, sigma, 1.0)
                return np.sign(count - mean) * np.sqrt(deviance_terms(count, mean))

            result = least_squares(residual, start, bounds=(low, high), max_nfev=600, x_scale="jac")
            if not result.success:
                raise RuntimeError(f"source fit failed: {mode}")
            return {
                "deviance": float(2 * result.cost), "dof": len(count) - len(result.x),
                "strong_core_area": float(result.x[2] * 1e6),
                "weak_core_area": float(result.x[5] * 1e6) if mode != "one" else None,
                "strong_tail_area": float(result.x[6] * 1e6) if mode == "double_tail" else None,
                "centroid_channel": float(result.x[0]), "sigma_channel": float(result.x[1]),
            }

        records[str(window)] = {mode: fit(mode) for mode in ("one", "double", "double_tail")}
    wings = [(99.6, 101.0), (101.0, 102.4), (102.4, 103.8)]
    wing_counts = [int(counts[(low <= axis) & (axis < high)].sum()) for low, high in wings]
    return {"line_energies_keV": [79.6142, 80.9979], "separation_keV": SEPARATION,
            "raw_window_edges_ch": wings, "raw_window_gross_counts": wing_counts,
            "separation_channels": projected_separation, "model_diagnostics_by_window_half_width_ch": records}


def templates(shift):
    matrices = []
    for position, sigma, strong, weak in zip(shift, SIGMAS, STRONG_FRACTIONS, WEAK_FRACTIONS, strict=True):
        hold = EDGES - position
        background = np.maximum(0, np.minimum(hold[1:], 8) - np.maximum(hold[:-1], -10)) / (4 * 18)
        matrices.append(np.column_stack([
            weak * peak_fraction(hold, -SEPARATION, sigma), strong * peak_fraction(hold, 0, sigma),
            strong * left_tail_fraction(hold, 0, sigma, TAIL_TIME), background,
        ]))
    return np.asarray(matrices)


def simulate(rng, weak_area):
    measured_shifts = SHIFTS + rng.normal(0, .075, len(SHIFTS))
    native, aligned = [], []
    for index, (shift, sigma, strong, weak) in enumerate(zip(SHIFTS, SIGMAS, STRONG_FRACTIONS, WEAK_FRACTIONS, strict=True)):
        core = rng.normal(0, sigma, rng.poisson(STRONG_AREA * strong))
        tail_count = rng.poisson(TAIL_AREA * strong)
        tail = rng.normal(0, sigma, tail_count) - rng.exponential(TAIL_TIME, tail_count)
        weak_peak = rng.normal(-SEPARATION, sigma, rng.poisson(weak_area * weak))
        background = rng.uniform(-10, 8, rng.poisson(BACKGROUND / 4))
        energies = np.r_[core, tail, weak_peak, background]
        native.append(np.histogram(energies + shift, bins=EDGES)[0])
        aligned.append(np.histogram(energies + shift - measured_shifts[index], bins=EDGES)[0])
    aux = int(rng.poisson(AUXILIARY_EXPOSURE * TAIL_AREA))
    return np.asarray(native), np.sum(aligned, axis=0), measured_shifts, aux


def fit(counts, design, auxiliary, fixed=None, initial=None):
    ids = [0, 1, 2, 3] if auxiliary is not None else [0, 1, 3]
    if fixed is not None:
        ids.remove(0)
    scale = SCALES[ids]
    matrix = design[:, ids] * scale
    fixed_signal = design[:, 0] * fixed if fixed is not None else np.zeros(len(counts))
    aux_gradient = np.zeros(len(ids))
    if auxiliary is not None:
        aux_gradient[ids.index(2)] = AUXILIARY_EXPOSURE * SCALES[2]

    def objective(params):
        mean = matrix @ params + fixed_signal + 1e-12
        cost = np.sum(mean - xlogy(counts, mean))
        gradient = matrix.T @ (1 - counts / mean)
        if auxiliary is not None:
            control_mean = aux_gradient @ params + 1e-12
            cost += control_mean - xlogy(auxiliary, control_mean)
            gradient += aux_gradient * (1 - auxiliary / control_mean)
        return float(cost), gradient

    guess = np.ones(len(ids)) if initial is None else initial[ids] / scale
    result = minimize(objective, guess, jac=True, method="L-BFGS-B",
                      bounds=[(0, 20)] * len(ids), options={"ftol": 4e-13})
    if not result.success:
        result = minimize(objective, np.ones(len(ids)), jac=True, method="SLSQP",
                          bounds=[(0, 20)] * len(ids), options={"ftol": 1e-9})
    if not result.success:
        raise RuntimeError("shape and area fit failed")
    params = np.zeros(4)
    params[ids] = result.x * scale
    if fixed is not None:
        params[0] = fixed
    return params, result.fun


def statistics(counts, design, auxiliary, truth, upper):
    best, base = fit(counts, design, auxiliary)

    def likelihood_ratio(value):
        _, cost = fit(counts, design, auxiliary, fixed=value, initial=best)
        return max(0., 2 * (cost - base))

    score_zero = likelihood_ratio(0)
    score_truth = likelihood_ratio(truth) if best[0] < truth else 0.
    limit = None
    if upper:
        high = max(45., best[0] + 25)
        while likelihood_ratio(high) < CUTOFF:
            high = 1.5 * high + 20
        limit = float(brentq(lambda value: likelihood_ratio(value) - CUTOFF, best[0], high, xtol=.005))
        assert (limit >= truth) == (score_truth <= CUTOFF)
    return float(best[0]), score_zero, score_truth, limit


def replay():
    rng = np.random.default_rng(SEED)
    calibration_rng = np.random.default_rng(SEED + 1)
    table = {}
    aligned_design = templates(np.zeros(len(SHIFTS))).sum(axis=0)
    for truth in (0., 24., 65.):
        rows = {name: [] for name in MODES}
        calibration = {name: [] for name in MODES[2:]}
        for _ in range(CALIBRATION_TRIALS):
            native, aligned, shift, aux = simulate(calibration_rng, truth)
            calibration["aligned_tail_control"].append(statistics(aligned, aligned_design, aux, truth, upper=False))
            calibration["native_tail_control"].append(
                statistics(native.ravel(), templates(shift).reshape(-1, 4), aux, truth, upper=False)
            )
        for iteration in range(REPEATS):
            native, aligned, shift, auxiliary = simulate(rng, truth)
            native_design = templates(shift).reshape(-1, 4)
            for name in MODES:
                in_raw = name.startswith("native")
                counts = native.ravel() if in_raw else aligned
                design = native_design if in_raw else aligned_design
                control = auxiliary if name.endswith("tail_control") else None
                rows[name].append(statistics(counts, design, control, truth, upper=iteration < 96))
        table[str(truth)] = {}
        for name, data in rows.items():
            array = np.array(data, dtype=float)
            table[str(truth)][name] = {
                "mean_fitted_weak_area": float(array[:, 0].mean()),
                "median_fitted_weak_area": float(np.median(array[:, 0])),
                "nominal_one_sided_95_percent_upper_coverage": float(np.mean(array[:, 2] <= CUTOFF)),
                "q0_above_asymptotic_cutoff": float(np.mean(array[:, 1] > CUTOFF)),
                "upper_q16_q50_q84_first_96": np.quantile(array[:96, 3], [.16, .5, .84]).tolist(),
            }
            if name in calibration:
                key = 1 if truth == 0 else 2
                rank = int(np.ceil(.95 * (CALIBRATION_TRIALS + 1)))
                cutoff = float(np.sort(np.asarray(calibration[name])[:, key])[rank - 1])
                table[str(truth)][name]["pointwise_cutoff_from_independent_replay"] = cutoff
                table[str(truth)][name]["heldout_fraction_above_pointwise_cutoff"] = float(np.mean(array[:, key] > cutoff))
    return {
        "seed": SEED, "repeats_per_area": REPEATS, "cutoff": CUTOFF, "tail_area": TAIL_AREA, "strong_core_area": STRONG_AREA,
        "pointwise_calibration_trials_per_area": CALIBRATION_TRIALS,
        "weak_block_fractions": WEAK_FRACTIONS.tolist(), "strong_block_fractions": STRONG_FRACTIONS.tolist(),
        "auxiliary_exposure": AUXILIARY_EXPOSURE, "results": table,
    }


def main():
    parser = argparse.ArgumentParser(description="Replay HPGe close peaks, aligned spectra and one-sided limits.")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    observed = empirical()
    result = {"source_spectrum": observed, "weak_peak_replay": replay()}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(args.output)


if __name__ == "__main__":
    main()

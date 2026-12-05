import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares, minimize
from scipy.special import ndtr, xlogy

from replay_li_course_decay_block_holdout import checked_bytes
from replay_li_course_event_resampling import ROOT


ARCHIVE = ROOT / "raw/papers/gpt/query"
SPECTRUM = ARCHIVE / "20261201-nuclear-experiment-courses/gamma.root"
COURSE = ARCHIVE / "20261202-li-course-case-followup/hpge-full-code.html"
OUTPUT = ROOT / "tmp/20261206-li-course-gain-alignment/results.json"
SEED = 2026120617
ENERGIES = np.array([121.7817, 344.2785, 778.9045, 867.378, 964.079, 1112.076, 1408.013])
GUESSES = [135.9, 322.9, 688.3, 762.7, 843.9, 968.3, 1217.1]
WINDOWS = [3., 3.5, 4.5, 6., 4.5, 5., 5.]
ANCHORS = np.array([0, 1, 2, 4, 6])
TARGETS = np.array([3, 5])
PIVOT = 800.
SPAN = 1000.
FWHM = np.sqrt(8 * np.log(2))
BLOCKS = 12
TRIALS = 480
SHARED_SD = np.array([0.12, 0.33])
ANCHOR_SD = np.array([0.13, 0.19, 0.21, 0.26, 0.31])
BIN_WIDTH = 0.25
FIT_EDGES = np.arange(-12, 12 + BIN_WIDTH, BIN_WIDTH)


def peak_fraction(edges, center, sigma):
    return np.diff(ndtr((edges - np.asarray(center)[..., None]) / np.asarray(sigma)[..., None]), axis=-1)


def deviance_terms(counts, mean):
    return 2 * np.maximum(mean - counts + xlogy(counts, counts / mean), 0)


def fit_saved_peak(edges, counts, guess, half_window):
    centers = (edges[1:] + edges[:-1]) / 2
    chosen = np.flatnonzero(np.abs(centers - guess) < half_window)
    values = counts[chosen]
    bins = edges[chosen[0]:chosen[-1] + 2]
    offset = (centers[chosen] - guess) / half_window
    base = np.median(values[np.abs(offset) > .75])
    area = (values.max() - base) * 0.8 * np.sqrt(2 * np.pi) / np.diff(bins)[0]

    def expected(params):
        point, sigma, amplitude, background, tilt = params
        return amplitude * peak_fraction(bins, point, sigma) + background * (1 + tilt * offset)

    def residual(params):
        mean = expected(params)
        return np.sign(values - mean) * np.sqrt(deviance_terms(values, mean))

    result = least_squares(
        residual, [guess, .8, area, base, 0],
        bounds=([guess - 1.2, .22, 0, 1, -.98], [guess + 1.2, 3, np.inf, np.inf, .98]),
        x_scale="jac", max_nfev=400,
    )
    if not result.success:
        raise RuntimeError(f"peak fit failed at channel {guess}")
    point, sigma, amplitude, _, _ = result.x
    return {"centroid_ch": float(point), "sigma_ch": float(sigma), "gaussian_area": float(amplitude),
            "deviance": float(2 * result.cost), "dof": int(len(values) - len(result.x))}


def course():
    import ROOT as pyroot

    checked_bytes(SPECTRUM, "325abf060662377c41ad610699b7786d171c13aa9979cbb95dac9e3220d68fa9")
    checked_bytes(COURSE, "8a47c3559e05b57804dd89c7332e31bba74381e733e8f69fd426b3a541cf68a5")
    with pyroot.TFile.Open(str(SPECTRUM)) as stream:
        assert [(key.GetName(), key.GetClassName()) for key in stream.GetListOfKeys()] == [("h0", "TH1F")]
        hist = stream.Get("h0")
        n_bins = hist.GetNbinsX()
        edges = np.array([hist.GetBinLowEdge(number) for number in range(1, n_bins + 2)])
        counts = np.array([hist.GetBinContent(number) for number in range(1, n_bins + 1)])
        total = hist.Integral(0, n_bins + 1)
    fits = [fit_saved_peak(edges, counts, guess, window) for guess, window in zip(GUESSES, WINDOWS, strict=True)]
    x = np.array([fit["centroid_ch"] for fit in fits])
    choices = {"bracket_both": ANCHORS, "below_800_keV_only": ANCHORS[:3], "two_low_lines_only": ANCHORS[:2]}
    validation = {}
    for name, chosen in choices.items():
        slope, intercept = np.polyfit(x[chosen], ENERGIES[chosen], 1)
        predicted = slope * x[TARGETS] + intercept
        validation[name] = {"anchor_energies_keV": ENERGIES[chosen].tolist(),
                            "slope_keV_per_ch": float(slope), "intercept_keV": float(intercept),
                            "held_out_residual_keV": (predicted - ENERGIES[TARGETS]).tolist()}
    return {
        "histogram": "gamma.root:h0", "regular_bins": int(n_bins), "counts_with_flow": int(total),
        "peak_fits": {str(energy): fit for energy, fit in zip(ENERGIES, fits, strict=True)},
        "target_energies_keV": ENERGIES[TARGETS].tolist(), "holdout": validation,
    }


def calibration_design(energy):
    return np.column_stack([np.ones(len(energy)), (energy - PIVOT) / SPAN])


def gaussian_centers_fit(observed, support):
    def objective(params):
        centroid, sigma, area, left, right = params
        mean = area * peak_fraction(FIT_EDGES, centroid, sigma)
        phase = np.linspace(0, 1, len(mean))
        mean += left * (1 - phase) + right * phase
        return np.sum(mean - xlogy(observed, mean))

    edge_mean = max(0.01, np.mean(np.r_[observed[:8], observed[-8:]]))
    area = max(1, observed.sum() - len(observed) * edge_mean)
    scale = np.array([1., 1., area, edge_mean, edge_mean])
    bounds = [(-6, 6), (.4, 6), (.01, 3.), (.0001, 50), (.0001, 50)]
    result = minimize(lambda params: objective(params * scale), [0, support, 1, 1, 1],
                      method="L-BFGS-B", bounds=bounds, options={"ftol": 1e-11})
    if not result.success:
        raise RuntimeError("merged peak fit failed")
    return (result.x * scale).tolist()


def expected_fit(rates, intercept, gain, sigma):
    observed = (rates[:, None] * peak_fraction(FIT_EDGES, intercept, sigma * gain)).sum(axis=0)
    observed += 6 * len(rates) * BIN_WIDTH
    return gaussian_centers_fit(observed, sigma)


def roi_weights(energy, sigma):
    roi = np.abs(energy) < 1.5 * sigma
    side = (np.abs(energy) >= 3 * sigma) & (np.abs(energy) < 5 * sigma)
    return roi.sum() - .75 * side.sum()


def roi_calibration_only(energy, sigma, yields, local_covariance):
    rng = np.random.default_rng(SEED + 1)
    draws = 10_000
    common = rng.normal(size=(draws, 1, 2)) * SHARED_SD
    local = rng.multivariate_normal(np.zeros(2), local_covariance, size=(draws, BLOCKS))
    errors = local + common
    offsets = errors @ calibration_design(energy).T
    gain = 1 + errors[..., 1, None] / SPAN
    delta = -offsets / gain
    width = sigma / gain
    edges = np.array([-5., -3., -1.5, 1.5, 3., 5.])
    z = ndtr((edges * sigma[:, None] - delta[..., None]) / width[..., None])
    acceptance = z[..., 3] - z[..., 2] - .75 * (z[..., 1] - z[..., 0] + z[..., 5] - z[..., 4])
    nominal = 2 * ndtr(1.5) - 1 - .75 * 2 * (ndtr(5) - ndtr(3))
    relative = np.sum(acceptance * yields.T, axis=1) / (nominal * yields.sum(axis=1))
    quantities = np.column_stack([relative, relative[:, 1] / relative[:, 0]]) - 1
    return {"draws": draws, "q16_q50_q84": np.quantile(quantities, [.16, .5, .84], axis=0).tolist(),
            "covariance_of_relative_low_high_ratio": np.cov(quantities.T).tolist()}


def replay(empirical):
    rng = np.random.default_rng(SEED)
    energy = ENERGIES[TARGETS]
    sigma = np.array([empirical["peak_fits"][str(line)]["sigma_ch"] for line in energy])
    sigma *= empirical["holdout"]["bracket_both"]["slope_keV_per_ch"]
    design = calibration_design(ENERGIES[ANCHORS])
    target_design = calibration_design(energy)
    inverse_variance = np.diag(1 / ANCHOR_SD**2)
    covariance = np.linalg.inv(design.T @ inverse_variance @ design)
    coefficients = covariance @ design.T @ inverse_variance
    common_covariance = np.diag(SHARED_SD**2)
    drift = np.linspace(-1, 1, BLOCKS)
    true_offset = .65 * drift + .12 * np.sin(2 * np.pi * drift)
    true_gain_shift = 5.2 * drift + .36 * np.cos(np.pi * drift)
    true_params = np.column_stack([true_offset, true_gain_shift])
    true_shift = target_design @ true_params.T
    true_gain = 1 + true_gain_shift / SPAN
    event_sizes = np.rint([190 * (1 + .60 * drift), 105 * (1 - .48 * drift)]).astype(int)
    window_acceptance = 2 * ndtr(1.5) - 1 - .75 * 2 * (ndtr(5) - ndtr(3))
    errors = {name: [] for name in ("frozen", "block_aligned")}
    centroid_errors = []
    standard_errors = []
    representative = None
    native = None
    native_truth = None
    for trial in range(TRIALS):
        common = rng.normal(size=2) * SHARED_SD
        cal_measured = (true_params + common) @ design.T + rng.normal(size=(BLOCKS, len(ANCHORS))) * ANCHOR_SD
        fitted = cal_measured @ coefficients.T
        fitted_gain = 1 + fitted[:, 1] / SPAN
        correction = target_design @ fitted.T
        block_sizes = rng.poisson(event_sizes)
        centroids = []
        uncertainties = []
        roi = {key: [] for key in errors}
        first_trial_bins = []
        for target in range(len(energy)):
            count = block_sizes[target]
            indices = np.repeat(np.arange(BLOCKS), count)
            signal = rng.normal(0, sigma[target], len(indices))
            pulse = true_shift[target, indices] + true_gain[indices] * signal
            background_sizes = rng.poisson(6 * 32, BLOCKS)
            back_ids = np.repeat(np.arange(BLOCKS), background_sizes)
            smooth = rng.uniform(-16, 16, len(back_ids))
            background = true_shift[target, back_ids] + true_gain[back_ids] * smooth
            signal_aligned = (pulse - correction[target, indices]) / fitted_gain[indices]
            background_aligned = (background - correction[target, back_ids]) / fitted_gain[back_ids]
            roi["frozen"].append(roi_weights(np.r_[pulse, background], sigma[target]) / window_acceptance)
            roi["block_aligned"].append(
                roi_weights(np.r_[signal_aligned, background_aligned], sigma[target]) / window_acceptance)
            assert signal_aligned.size == pulse.size and background_aligned.size == background.size
            centroids.append(float(signal_aligned.mean()))
            fractions = count / count.sum() / fitted_gain
            variance_stat = np.sum(count * (sigma[target] * true_gain / fitted_gain) ** 2) / count.sum()**2
            variance_local = np.sum(fractions**2) * (target_design[target] @ covariance @ target_design[target])
            jacobian_common = target_design[target] * fractions.sum()
            uncertainties.append((variance_stat, variance_local, jacobian_common))
            if trial == 0:
                raw_hist = np.stack([
                    np.histogram(np.r_[pulse[indices == block], background[back_ids == block]], bins=FIT_EDGES)[0]
                    for block in range(BLOCKS)
                ])
                first_trial_bins.append(raw_hist)
        if trial == 0:
            representative = fitted
            native = np.array(first_trial_bins)
            native_truth = block_sizes.sum(axis=1)
        for name, values in roi.items():
            measured = np.array(values)
            true_counts = block_sizes.sum(axis=1)
            errors[name].append(np.r_[measured / true_counts - 1, (measured[1] / measured[0]) / (true_counts[1] / true_counts[0]) - 1])
        centroid_errors.append(centroids)
        contributions = np.array([item[:2] for item in uncertainties])
        common_jac = np.array([item[2] for item in uncertainties])
        common_block = common_jac @ common_covariance @ common_jac.T
        standard_errors.append(np.stack((np.sqrt(contributions[:, 0]), np.sqrt(contributions.sum(axis=1)),
                                         np.sqrt(contributions.sum(axis=1) + np.diag(common_block)))))
    fitted_gain = 1 + representative[:, 1] / SPAN
    fitted_shift = target_design @ representative.T
    merge = []
    for target, intrinsic in enumerate(sigma):
        per_block = event_sizes[target]
        raw_fit = expected_fit(per_block, true_shift[target], true_gain, intrinsic)
        corrected_shift = (true_shift[target] - fitted_shift[target]) / fitted_gain
        aligned_fit = expected_fit(per_block, corrected_shift, true_gain / fitted_gain, intrinsic)
        native_fit = joint_native_fit(native[target], fitted_shift[target], fitted_gain, intrinsic, per_block)
        merge.append({"energy_keV": float(energy[target]), "intrinsic_fwhm_keV": float(FWHM * intrinsic),
                      "frozen_merged_center_sigma_area_background": raw_fit,
                      "aligned_merged_center_sigma_area_background": aligned_fit,
                      "native_joint_center_sigma_area_background": native_fit,
                      "native_generated_area": int(native_truth[target])})
    centroids = np.asarray(centroid_errors)
    sd = np.asarray(standard_errors)
    coverage = np.mean(np.abs(centroids[:, None, :]) <= 1.96 * sd, axis=0)
    return {
        "repeat_count": TRIALS, "blocks_per_repeat": BLOCKS, "target_energy_keV": energy.tolist(),
        "merged_example_and_native_bin_fit": merge,
        "roi_relative_bias_low_high_ratio_each_method": {key: np.mean(rows, axis=0).tolist() for key, rows in errors.items()},
        "centroid_rmse_keV": np.sqrt(np.mean(centroids**2, axis=0)).tolist(),
        "centroid_empirical_covariance_keV2": np.cov(centroids.T).tolist(),
        "centroid_95_percent_coverage_stat_local_shared": coverage.tolist(),
        "shared_calibration_covariance_keV2": (target_design @ common_covariance @ target_design.T).tolist(),
        "roi_calibration_only_low_high_ratio": roi_calibration_only(energy, sigma, event_sizes, covariance),
    }


def joint_native_fit(observed, shift, gain, sigma, per_block):
    fractions = per_block / per_block.sum()
    area_scale = per_block.sum()

    def objective(params):
        centroid, width, strength, background = params
        probabilities = peak_fraction(FIT_EDGES, shift + gain * centroid, gain * width)
        mean = area_scale * strength * fractions[:, None] * probabilities + background
        return np.sum(mean - xlogy(observed, mean))

    result = minimize(objective, [0, sigma, 1, 1.5], method="L-BFGS-B",
                      bounds=[(-5, 5), (.4, 5), (.01, 3), (.001, 10)], options={"ftol": 1e-12})
    if not result.success:
        raise RuntimeError("native bin fit failed")
    center, width, scale, background = result.x
    return [float(center), float(width), float(scale * area_scale), float(background)]


def main():
    parser = argparse.ArgumentParser(description="Replay calibration holdouts, gain alignment and shared peak errors.")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    empirical = course()
    result = {"course": empirical, "simulation": replay(empirical), "seed": SEED}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(args.output)


if __name__ == "__main__":
    main()

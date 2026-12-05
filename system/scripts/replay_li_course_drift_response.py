import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.special import xlogy

from replay_li_course_changepoint import (
    ARCHIVE, BASELINE, BLOCKS, HALF_LIFE, SECONDS, YIELD, make_runs, physics_mean, predict_rates, scan,
)
from replay_li_course_decay_block_holdout import centers, checked_bytes, read_histogram
from replay_li_course_event_resampling import ROOT


OUTPUT = ROOT / "tmp/20261206-li-course-drift-response/results.json"
SEED = 2026120607
TRAIN = 144
CALIBRATION = 384
HOLDOUT = 384
REFERENCE_EXPOSURE = 3.0
SCENARIOS = ("stable", "sustained_step", "slow_ramp", "physical_pulse", "monitor_only_pulse")
STUDY_WINDOWS = {"near_onset": (0, 4), "early_recovery": (2, 8), "late": (10, 16)}


def empirical():
    source = ARCHIVE / "4.0_check_corrected_timewalk.html"
    lines = checked_bytes(source, "94dfe4c2419df8fbd918df68f079e8334639cd3b36240bb39c645d090de39ddd").decode().splitlines()
    hist, counts = read_histogram(lines[8892], "hcross")
    delay = centers(hist, "fYaxis")
    cluster = centers(hist, "fXaxis")
    matrix = counts.reshape(len(delay) + 2, len(cluster) + 2)
    assert not matrix[:, [0, -1]].any()
    delay_counts = matrix.sum(axis=1)
    bounds = [(0, 180), (180, 400), (400, 800)]
    signed = [
        [
            int(delay_counts[1:-1][(low <= delay) & (delay < high)].sum()),
            int(delay_counts[1:-1][(-high <= delay) & (delay < -low)].sum()),
        ]
        for low, high in bounds
    ]
    assert counts.sum() == 3921
    assert sum(signed[0]) == 996 and delay_counts[0] + delay_counts[-1] == 2214
    return {
        "absolute_delay_shell_edges_ns": bounds, "positive_negative_counts": signed,
        "underflow_overflow": delay_counts[[0, -1]].tolist(), "all_pairs": int(counts.sum()),
    }


def generate(rng, name):
    runs = make_runs(rng, HOLDOUT, 1)
    relative = np.arange(BLOCKS) - runs.boundary[:, None]
    step = 1 + 0.9 * (relative >= 0)
    ramp = 1 + 0.9 * np.clip((relative + 1) / 14, 0, 1)
    pulse = 1 + 1.5 * ((relative >= 0) & (relative < 2))
    multiplier = {"stable": 1, "sustained_step": step, "slow_ramp": ramp,
                  "physical_pulse": pulse, "monitor_only_pulse": 1}[name]
    runs.rate *= multiplier
    monitor_rate = runs.rate * pulse if name == "monitor_only_pulse" else runs.rate
    runs.monitor = rng.poisson(monitor_rate * runs.monitor_exposure)
    runs.controls = rng.poisson(runs.rate * runs.control_exposure)
    runs.audit_counts = rng.poisson(runs.rate * runs.audit_exposure)
    signal_mean = physics_mean(runs.live, np.zeros_like(runs.rate), HALF_LIFE, YIELD)
    background_mean = physics_mean(runs.live, runs.rate, HALF_LIFE, 0)
    true_signal = rng.poisson(signal_mean)
    background = rng.poisson(background_mean)
    runs.physics = true_signal + background
    return runs, relative, true_signal, background, signal_mean


def estimate_rates(counts, exposure, reference, width, cadence=1, offline=False):
    count_prefix = np.pad(np.cumsum(counts, axis=1), ((0, 0), (1, 0)))
    exposure_prefix = np.pad(np.cumsum(exposure, axis=1), ((0, 0), (1, 0)))
    current = np.arange(counts.shape[1])
    if offline:
        low = np.maximum(0, current - (width - 1) // 2)
        high = np.minimum(counts.shape[1], current + width // 2 + 1)
    else:
        high = current - current % cadence
        low = np.maximum(0, high - width)
    return ((count_prefix[:, high] - count_prefix[:, low] + reference * REFERENCE_EXPOSURE)
            / (exposure_prefix[:, high] - exposure_prefix[:, low] + REFERENCE_EXPOSURE))


def check_estimator():
    controls = np.array([[0., 2., 0., 20., 0., 0.]])
    exposure = np.array([[0., 2., 0., 2., 2., 2.]])
    causal = estimate_rates(controls, exposure, 1, width=4)
    assert np.allclose(causal[0, :4], 1)
    assert np.isclose(causal[0, 4], 25 / 7)
    coarse = estimate_rates(controls, exposure, 1, width=4, cadence=3)
    assert np.allclose(coarse, 1)
    centered = estimate_rates(controls, exposure, 1, width=4, offline=True)
    assert centered[0, 1] > 1


def physics_fit(observed, signal_support, background):
    def objective(params):
        mean = physics_mean(np.asarray(signal_support), np.asarray(0.), *params) + background
        return float(np.sum(mean - xlogy(observed, mean)))

    result = minimize(objective, [4., 17.], method="L-BFGS-B", bounds=((0.4, 18), (0.01, 60)))
    if not result.success:
        raise RuntimeError("lifetime optimization failed")
    return result.x.tolist()


def audit(runs, relative, signal, true_background, signal_mean, rate):
    results = {}
    estimated_background = physics_mean(runs.live, rate, HALF_LIFE, 0)
    for name, (start, end) in STUDY_WINDOWS.items():
        mask = (relative >= start) & (relative < end)
        exposure = runs.audit_exposure[mask]
        physics = runs.physics[mask].sum(axis=0)
        background = estimated_background[mask].sum(axis=0)
        truth_net = int(signal[mask].sum())
        residual = runs.audit_counts[mask] - exposure * rate[mask]
        results[name] = {
            "audit_count_residual_per_exposure": float(residual.sum() / exposure.sum()),
            "rate_rmse": float(np.sqrt(np.average((rate[mask] - runs.rate[mask]) ** 2, weights=exposure))),
            "fitted_half_life_and_yield": physics_fit(physics, runs.live[mask].sum(), background),
            "count_subtraction_bias_against_same_true_signal": float(physics.sum() - background.sum() - truth_net),
            "injected_true_signal": truth_net,
            "injected_expected_signal": float(signal_mean[mask].sum()),
            "observed_background": int(true_background[mask].sum()),
        }
    return results


def independent_confirmation(runs, alarm, beginning, reference):
    current = np.arange(BLOCKS)[None, :]
    selected = (current >= beginning[:, None]) & (current <= alarm[:, None])
    expected = reference * (runs.control_exposure * selected).sum(axis=1)
    difference = (runs.controls * selected).sum(axis=1) - expected
    good = (alarm < BLOCKS) & (expected > 0)
    standardized = np.divide(difference, np.sqrt(expected), out=np.zeros_like(difference), where=expected > 0)
    return good & (standardized >= 2)


def compare(rng, acquisition_rng, name, threshold, reference):
    runs, relative, signal, background, signal_mean = generate(rng, name)
    _, alarm, beginning = scan(runs.monitor, runs.monitor_exposure, reference, threshold)
    confirmed = independent_confirmation(runs, alarm, beginning, reference)
    updates = {
        "frozen": np.full_like(runs.rate, reference),
        "one_reset_next_block": predict_rates(runs, reference, alarm + 1),
        "confirmed_upward_reset": predict_rates(runs, reference, np.where(confirmed, alarm + 1, BLOCKS)),
        "rolling_four_every_block": estimate_rates(runs.controls, runs.control_exposure, reference, 4),
        "rolling_twelve_every_block": estimate_rates(runs.controls, runs.control_exposure, reference, 12),
        "rolling_four_every_four_blocks": estimate_rates(runs.controls, runs.control_exposure, reference, 4, cadence=4),
        "centered_four_offline": estimate_rates(runs.controls, runs.control_exposure, reference, 4, offline=True),
        "known_rate": runs.rate,
    }
    post_alarm = (alarm >= runs.boundary) & (alarm < BLOCKS)
    delay = alarm[post_alarm] - runs.boundary[post_alarm] + 1
    periodic = np.arange(BLOCKS) % 4 == 0
    thinned = acquisition_rng.binomial(runs.controls, .25)
    limited_controls = {
        "quarter_exposure_each_block": (thinned, .25 * runs.control_exposure),
        "full_exposure_every_four_blocks": (runs.controls * periodic, runs.control_exposure * periodic),
    }
    acquisition = {}
    for schedule, (counts, exposure) in limited_controls.items():
        rates = estimate_rates(counts, exposure, reference, 12)
        acquisition[schedule] = {
            "average_control_exposure_per_run": float(exposure.sum(axis=1).mean()),
            "methods_by_window": audit(runs, relative, signal, background, signal_mean, rates),
        }
    return {
        "alarm_before_onset": int((alarm < runs.boundary).sum()),
        "alarm_after_onset": int(post_alarm.sum()),
        "alarm_in_first_two_blocks": int((delay <= 2).sum()),
        "alarm_in_first_six_blocks": int((delay <= 6).sum()),
        "no_alarm_by_run_end": int((alarm == BLOCKS).sum()),
        "median_post_onset_delay_blocks_conditioned_on_alarm": float(np.median(delay)) if delay.size else None,
        "alarms_with_upward_local_control_diagnostic_at_least_2": int(confirmed.sum()),
        "post_onset_alarms_with_upward_local_control_diagnostic_at_least_2": int((confirmed & post_alarm).sum()),
        "all_methods_control_exposure_per_run_average": float(runs.control_exposure.sum(axis=1).mean()),
        "methods": {key: audit(runs, relative, signal, background, signal_mean, rate) for key, rate in updates.items()},
        "reduced_control_acquisition": acquisition,
    }


def main():
    parser = argparse.ArgumentParser(description="Replay calibration cadence for sustained rate changes and short pulses.")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    check_estimator()
    rng = np.random.default_rng(SEED)
    acquisition_rng = np.random.default_rng(SEED + 1)
    history = make_runs(rng, TRAIN, 1)
    reference = history.monitor.sum() / history.monitor_exposure.sum()
    assert abs(reference - BASELINE) < 0.1
    calibration = make_runs(rng, CALIBRATION, 1)
    maxima, _, _ = scan(calibration.monitor, calibration.monitor_exposure, reference)
    cutoff_index = int(np.ceil(0.95 * (CALIBRATION + 1))) - 1
    cutoff = float(np.sort(maxima)[cutoff_index])
    result = {
        "course_signed_residual": empirical(), "seed": SEED, "truth_half_life_s": HALF_LIFE,
        "truth_yield_per_full_block": YIELD, "blocks_per_run": BLOCKS, "block_seconds": SECONDS,
        "training_runs": TRAIN, "alarm_calibration_runs": CALIBRATION, "holdout_runs_per_condition": HOLDOUT,
        "reference_rate": float(reference), "threshold": cutoff, "reference_exposure": REFERENCE_EXPOSURE,
        "metrics_windows_relative_to_onset_blocks": STUDY_WINDOWS,
        "conditions": {name: compare(rng, acquisition_rng, name, cutoff, reference) for name in SCENARIOS},
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(args.output)


if __name__ == "__main__":
    main()

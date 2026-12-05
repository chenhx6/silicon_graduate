import argparse
import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.special import xlogy

from replay_li_course_decay_block_holdout import checked_bytes
from replay_li_course_event_resampling import ROOT


ARCHIVE = ROOT / "raw/papers/gpt/query/20261202-li-course-timing"
OUTPUT = ROOT / "tmp/20261205-li-course-changepoint/results.json"
SEED = 2026120553
TRAIN = 144
CALIBRATION = 384
HOLDOUT = 384
BLOCKS = 40
SECONDS = 30
BASELINE = 0.68
HALF_LIFE = 3.9
YIELD = 17.0
TARGET_RATIOS = np.array([0.55, 1.9])
STARTUP_EXPOSURE = 16.0
EDGES = np.array([0, 0.8, 1.8, 3.3, 5.5, 8.8, 13., 18.])
ACCEPTANCE = np.array([1, 1, .95, .90, .8, .7, .6])
BACKGROUND_SHAPE = 0.85 * np.diff(EDGES) * ACCEPTANCE


@dataclass
class Runs:
    boundary: np.ndarray
    live: np.ndarray
    rate: np.ndarray
    monitor: np.ndarray
    monitor_exposure: np.ndarray
    nominal_exposure: np.ndarray
    controls: np.ndarray
    control_exposure: np.ndarray
    audit_counts: np.ndarray
    audit_exposure: np.ndarray
    physics: np.ndarray


def physics_mean(live, rate, half_life, signal_yield):
    decay = -np.diff(np.exp(-np.log(2) * EDGES / half_life)) * ACCEPTANCE
    return live[..., None] * (signal_yield * decay + rate[..., None] * BACKGROUND_SHAPE)


def make_runs(rng, count, ratio):
    shape = (count, BLOCKS)
    boundary = rng.integers(17, 25, size=count)
    shutdown = rng.integers(7, 11, size=count)
    live = rng.uniform(0.78, 1, size=shape)
    rows = np.arange(count)
    for offset, fraction in enumerate((0, .13, .20, .38)):
        live[rows, shutdown + offset] = fraction
    nominal = rng.uniform(5.0, 8.0, size=shape)
    monitor_exposure = nominal * live
    control_exposure = rng.uniform(1.7, 4.0, size=shape) * live
    audit_exposure = rng.uniform(5.0, 8.0, size=shape) * live
    base = BASELINE * rng.lognormal(-0.5 * .09**2, .09, size=(count, 1))
    rate = base * np.where(np.arange(BLOCKS) >= boundary[:, None], ratio, 1)
    return Runs(
        boundary, live, rate, rng.poisson(rate * monitor_exposure), monitor_exposure, nominal,
        rng.poisson(rate * control_exposure), control_exposure,
        rng.poisson(rate * audit_exposure), audit_exposure,
        rng.poisson(physics_mean(live, rate, HALF_LIFE, YIELD)),
    )


def scan(counts, exposure, reference, cutoff=np.inf):
    if np.any((exposure == 0) & (counts > 0)):
        raise ValueError("positive monitor count at zero exposure")
    n_runs, n_blocks = counts.shape
    score = np.zeros((n_runs, len(TARGET_RATIOS)))
    maximum = np.zeros(n_runs)
    start = np.zeros(score.shape, dtype=int)
    first = np.full(n_runs, n_blocks, dtype=int)
    estimated_start = first.copy()
    steps = counts[..., None] * np.log(TARGET_RATIOS) - (reference * exposure[..., None]) * (TARGET_RATIOS - 1)
    for index, per_block in enumerate(steps.swapaxes(0, 1)):
        score += per_block
        reset = score <= 0
        start[reset] = index + 1
        np.maximum(score, 0, out=score)
        strongest = score.argmax(axis=1)
        strongest_value = score[np.arange(n_runs), strongest]
        maximum = np.maximum(maximum, strongest_value)
        fresh = (first == n_blocks) & (strongest_value > cutoff)
        first[fresh] = index
        estimated_start[fresh] = start[fresh, strongest[fresh]]
    return maximum, first, estimated_start


def predict_rates(runs, reference, boundaries, startup_counts=None):
    predictions = np.empty_like(runs.rate)
    pseudo_exposure = np.full(len(runs.rate), 45.)
    pseudo_counts = reference * pseudo_exposure
    for index in range(BLOCKS):
        reset = boundaries == index
        pseudo_exposure[reset] = 2.5
        pseudo_counts[reset] = 2.5 * reference
        if startup_counts is not None:
            pseudo_exposure[reset] += STARTUP_EXPOSURE
            pseudo_counts[reset] += startup_counts[reset]
        predictions[:, index] = pseudo_counts / pseudo_exposure
        pseudo_exposure += runs.control_exposure[:, index]
        pseudo_counts += runs.controls[:, index]
    return predictions


def fit_physics(runs, rates, mask):
    observed = runs.physics[mask]

    def objective(params):
        expected = physics_mean(runs.live, rates, *params)[mask] + 1e-12
        return np.sum(expected - xlogy(observed, expected))

    fits = [
        minimize(objective, guess, method="L-BFGS-B", bounds=((.35, 16), (0, 50)))
        for guess in ([2.5, 15.], [7., 22.])
    ]
    valid = [fit for fit in fits if fit.success]
    if not valid:
        raise RuntimeError("lifetime and yield optimization failed")
    return min(valid, key=lambda fit: fit.fun).x.tolist()


def audit(runs, rates, mask):
    residual = runs.audit_counts - runs.audit_exposure * rates
    true_error = rates - runs.rate
    weights = runs.audit_exposure[mask]
    return {
        "audit_residual_per_exposure": float(residual[mask].sum() / weights.sum()),
        "truth_rate_rmse_exposure_weighted": float(np.sqrt(np.average(true_error[mask]**2, weights=weights))),
        "half_life_and_yield": fit_physics(runs, rates, mask),
    }


def analyze(runs, reference, cutoff, shifted, nominal_cutoff, startup_rng):
    _, alarm, start = scan(runs.monitor, runs.monitor_exposure, reference, cutoff)
    _, nominal, _ = scan(runs.monitor, runs.nominal_exposure, reference, cutoff)
    _, nominal_recalibrated, _ = scan(runs.monitor, runs.nominal_exposure, reference, nominal_cutoff)
    current = np.arange(BLOCKS)
    relative = current - runs.boundary[:, None]
    all_blocks = relative >= 0
    first_six = all_blocks & (relative < 6)
    first_two = all_blocks & (relative < 2)
    methods = {
        "no_split": np.full(len(runs.rate), BLOCKS),
        "record_split": runs.boundary,
        "after_alarm_split": alarm + 1,
        "backdated_split": start,
    }
    results = {
        "runs_with_alarm": int((alarm < BLOCKS).sum()),
        "runs_with_alarm_using_nominal_exposure": int((nominal < BLOCKS).sum()),
        "runs_with_alarm_using_nominal_exposure_recalibrated": int((nominal_recalibrated < BLOCKS).sum()),
        "median_alarm_block_zero_based_if_any": float(np.median(alarm[alarm < BLOCKS])),
        "methods": {},
    }
    if shifted:
        premature = alarm < runs.boundary
        detected = ~premature & (alarm < BLOCKS)
        lag = alarm[detected] - runs.boundary[detected] + 1
        scored_exposure = runs.monitor_exposure * (all_blocks & (current <= alarm[:, None]))
        estimate_error = start[detected] - runs.boundary[detected]
        results.update({
            "premature_alarms": int(premature.sum()),
            "detected_after_change": int(detected.sum()),
            "no_alarm_by_run_end": int((alarm == BLOCKS).sum()),
            "detected_within_first_four_blocks": int((lag <= 4).sum()),
            "after_change_alarms_with_nominal_exposure_recalibrated": int(
                ((nominal_recalibrated >= runs.boundary) & (nominal_recalibrated < BLOCKS)).sum()),
            "median_delay_blocks_conditional_on_detection": float(np.median(lag)),
            "median_monitor_exposure_before_delay_conditional_on_detection": float(
                np.median(scored_exposure[detected].sum(axis=1))),
            "median_backdated_boundary_error_blocks_conditional_on_detection": float(np.median(estimate_error)),
            "median_absolute_backdated_error_blocks_conditional_on_detection": float(np.median(np.abs(estimate_error))),
        })
    startup_counts = startup_rng.poisson(STARTUP_EXPOSURE * runs.rate[np.arange(len(runs.rate)), runs.boundary])
    methods["record_split_with_startup"] = runs.boundary
    for name, boundary in methods.items():
        rates = predict_rates(runs, reference, boundary, startup_counts if name == "record_split_with_startup" else None)
        results["methods"][name] = {
            "whole_post_boundary": audit(runs, rates, all_blocks),
            "first_six_blocks": audit(runs, rates, first_six),
            "first_two_blocks": audit(runs, rates, first_two),
        }
    results["true_rate_reference"] = {
        "first_six_blocks": audit(runs, runs.rate, first_six),
        "first_two_blocks": audit(runs, runs.rate, first_two),
    }
    return results


def verify_scan():
    counts = np.zeros((1, 8))
    exposure = np.zeros_like(counts)
    maximum, first, beginning = scan(counts, exposure, 0.7, 1)
    assert maximum[0] == 0 and first[0] == beginning[0] == 8
    counts[0, 4:] = 11
    exposure[0, 4:] = 6
    _, first, beginning = scan(counts, exposure, 0.7, 2)
    assert first[0] == 4 and beginning[0] == 4


def main():
    parser = argparse.ArgumentParser(description="Replay exposure-aware sequential alarms and decay-fit segmentation.")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    checked_bytes(ARCHIVE / "gerst-2017-95Kr-thesis.pdf", "4088a96752da4c72bcfd05cdc20902175fde335ca2d109fa245381aca56c434c")
    checked_bytes(ARCHIVE / "baba-2015-ribf-timestamp-apr.pdf", "fd425018eb1a609659aebe4094e766dfaefa507cda2ce8ac276f59fa4c959686")
    verify_scan()
    rng = np.random.default_rng(SEED)
    startup_rng = np.random.default_rng(SEED + 1)
    training = make_runs(rng, TRAIN, 1)
    calibration = make_runs(rng, CALIBRATION, 1)
    reference = training.monitor.sum() / training.monitor_exposure.sum()
    maximum, _, _ = scan(calibration.monitor, calibration.monitor_exposure, reference)
    maximum_nominal, _, _ = scan(calibration.monitor, calibration.nominal_exposure, reference)
    rank = int(np.ceil(.95 * (CALIBRATION + 1)))
    cutoff = float(np.sort(maximum)[rank - 1])
    nominal_cutoff = float(np.sort(maximum_nominal)[rank - 1])
    result = {
        "seed": SEED, "block_seconds": SECONDS, "blocks_per_run": BLOCKS, "training_runs": TRAIN,
        "threshold_calibration_runs": CALIBRATION, "holdout_per_condition": HOLDOUT,
        "truth_half_life_s": HALF_LIFE, "truth_yield_per_full_block": YIELD,
        "additional_startup_exposure": STARTUP_EXPOSURE,
        "reference_rate": float(reference), "threshold": cutoff, "nominal_exposure_threshold": nominal_cutoff,
        "calibration_rank": rank, "target_ratios": TARGET_RATIOS.tolist(),
        "stable": analyze(make_runs(rng, HOLDOUT, 1), reference, cutoff, False, nominal_cutoff, startup_rng),
        "upward": analyze(make_runs(rng, HOLDOUT, TARGET_RATIOS[1]), reference, cutoff, True, nominal_cutoff, startup_rng),
        "downward": analyze(make_runs(rng, HOLDOUT, TARGET_RATIOS[0]), reference, cutoff, True, nominal_cutoff, startup_rng),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(args.output)


if __name__ == "__main__":
    main()

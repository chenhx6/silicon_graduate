import argparse
import hashlib
import json
import re
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.special import xlogy

from replay_li_course_background_transfer import pick_histogram
from replay_li_course_event_resampling import ROOT, unpack_array, unpack_root


COURSE = ROOT / "raw/papers/gpt/query/20261202-experimental-data-analysis-course/chapt5/5.2_Decay_analysis_II.html"
COURSE_HASH = "b83ca38bc45cce8cbe0a4b9f86137194898e2cd26868ca3c484ef9fe0f2efff4"
PAPER = ROOT / "raw/papers/gpt/query/20261203-li-course-decay-exposure/kurtukian-nieto-2008-complex-background.pdf"
PAPER_HASH = "413b742ffdbcd66ae462a3f0ff66471fb145f9b25a6cd3e11fe09217f90686b0"
OUTPUT = ROOT / "tmp/20261205-li-course-decay-block-holdout/results.json"
SEED = 2026120507
TICK = 0.1
DELAY_BINS = 32
DELAY_TICKS = np.arange(DELAY_BINS)
DELAY_EDGES = TICK * np.arange(DELAY_BINS + 1)
IMPLANTS = 640
PIXELS = 48
HALF_LIFE = 0.65
SIGNAL_PROBABILITY = 0.66
TRIALS = 80
TRAIN_RATES = np.array([2.8, 1.3, 0.33, 0.56])


def checked_bytes(path, expected):
    content = path.read_bytes()
    if hashlib.sha256(content).hexdigest() != expected:
        raise ValueError(f"unexpected source version: {path}")
    return content


def read_histogram(line, name):
    for match in re.finditer(r"Core\.unzipJSON\((\d+),'([^']+)'\)", line):
        decoded = unpack_root(match[2])
        assert len(decoded) == int(match[1])
        histogram = pick_histogram(json.loads(decoded), name)
        if histogram is not None:
            return histogram, unpack_array(histogram["fArray"])
    raise ValueError(f"missing saved histogram: {name}")


def centers(histogram, key):
    axis = histogram[key]
    edges = np.linspace(axis["fXmin"], axis["fXmax"], axis["fNbins"] + 1)
    return (edges[1:] + edges[:-1]) / 2


def course_controls():
    checked_bytes(PAPER, PAPER_HASH)
    lines = checked_bytes(COURSE, COURSE_HASH).decode("utf-8").splitlines()
    far_hist, far = read_histogram(lines[9165], "hbebkg")
    neg_hist, negative = read_histogram(lines[9637], "hbebkgn")
    time_hist, contents = read_histogram(lines[9245], "hEvsTall")
    energy = centers(far_hist, "fXaxis")
    delays = centers(time_hist, "fXaxis")
    assert np.array_equal(energy, centers(neg_hist, "fXaxis"))
    assert np.array_equal(energy, centers(time_hist, "fYaxis"))
    matrix = contents.reshape(len(energy) + 2, len(delays) + 2)[1:-1, 1:-1]
    bands = {
        "wide": (energy >= 5000) & (energy < 8000),
        "6500_7100": (energy >= 6500) & (energy < 7100),
        "7400_7510": (energy >= 7400) & (energy < 7510),
    }
    bands["wide_excluding_6500_7100"] = bands["wide"] & ~bands["6500_7100"]
    slices = [(5000, 6200), (10000, 11200), (15000, 16200), (-6200, -5000)]
    result = {}
    for label, mask in bands.items():
        positive = int(far[1:-1][mask].sum())
        minus = int(negative[1:-1][mask].sum())
        result[label] = {
            "far_positive": positive,
            "negative": minus,
            "difference": positive - minus,
            "matrix_slices": [
                int(matrix[np.ix_(mask, (low <= delays) & (delays < high))].sum())
                for low, high in slices
            ],
        }
    assert result["wide"]["difference"] == 649
    assert result["wide_excluding_6500_7100"]["difference"] == 29
    return {"matrix_delay_slices_ms": slices, "counts": result}


def phase(ticks):
    return ticks // 4 % 4


def mask_for_block(stop, gaps):
    ticks = np.arange(stop)
    live = np.ones(stop, dtype=bool)
    for start, end in gaps:
        live &= (ticks < start) | (ticks >= end)
    return live


def block_geometry(rng, stop, live):
    choices = np.flatnonzero(live)
    weights = np.take([5, 3, 1, 1], phase(choices)) * np.where(choices >= stop - 14, 2, 1)
    start = rng.choice(choices, size=IMPLANTS, p=weights / weights.sum())
    pixel = rng.integers(PIXELS, size=IMPLANTS)
    slots = start[:, None] + DELAY_TICKS
    eligible = (slots < stop) & live[np.minimum(slots, stop - 1)]
    _, indices, multiplicities = np.unique(start, return_index=True, return_counts=True)
    return pixel, slots, eligible, indices, multiplicities


def predicted_counts(rates, live, weights, half_life, probability, first):
    masses = -np.diff(np.exp(-np.log(2) * DELAY_EDGES / half_life))
    signal = live * (probability * masses)
    if first:
        background_survival = np.exp(-np.cumsum(rates, axis=1))
        survival = background_survival * (1 - np.cumsum(signal, axis=1))
        with_initial = np.column_stack((np.ones(len(weights)), survival))
        return np.r_[weights @ -np.diff(with_initial, axis=1), weights @ survival[:, -1]]
    return weights @ (rates + signal)


def spectra(background, signal):
    events = background + signal
    any_event = events > 0
    first_index = np.where(any_event.any(axis=1), any_event.argmax(axis=1), DELAY_BINS)
    first_counts = np.bincount(first_index, minlength=DELAY_BINS + 1)
    return events.sum(axis=0), first_counts


def fit(counts, rates, live, weights, first):
    def objective(params):
        mean = predicted_counts(rates, live, weights, *params, first)
        mean = np.maximum(mean, 1e-12)
        return float(np.sum(mean - xlogy(counts, mean)))

    bounds = [(0.12, 2.5), (0.01, 0.99)]
    fits = [
        minimize(objective, [start, 0.55], bounds=bounds, method="L-BFGS-B")
        for start in (0.42, 1.1)
    ]
    valid = [candidate for candidate in fits if candidate.success]
    if not valid:
        raise RuntimeError("both optimization starts failed")
    return min(valid, key=lambda candidate: candidate.fun).x


def exposure_support(slots, live):
    unsupported = (phase(slots) == 2) & live
    first_prefix = (np.cumsum(unsupported, axis=1) == 0) & live
    return {
        "nominal_s": float(live.size * TICK),
        "actual_s": float(live.sum() * TICK),
        "missing_phase_s": float(unsupported.sum() * TICK),
        "all_after_excluding_missing_phase_s": float((live & ~unsupported).sum() * TICK),
        "first_prefix_s": float(first_prefix.sum() * TICK),
        "implants_encountering_missing_phase": int(unsupported.any(axis=1).sum()),
    }


def run_block(rng, stop, gaps, truth, trained, global_rate):
    live = mask_for_block(stop, gaps)
    pixel, slots, eligible, groups, weights = block_geometry(rng, stop, live)
    true_counts_per_tick = TICK * truth[phase(np.arange(stop))]
    monitor_seconds = 120
    monitor = rng.poisson(truth * monitor_seconds) / monitor_seconds
    frame = slots[groups]
    actual = eligible[groups]
    wall = np.ones_like(actual)
    options = {
        "global_negative_nominal": (TICK * np.full_like(frame, global_rate, dtype=float), wall),
        "global_negative_live": (TICK * global_rate * actual, actual),
        "frozen_phase_live": (TICK * trained[phase(frame)] * actual, actual),
        "local_monitor_live": (TICK * monitor[phase(frame)] * actual, actual),
        "local_monitor_nominal": (TICK * monitor[phase(frame)], wall),
        "known_truth_live": (TICK * truth[phase(frame)] * actual, actual),
    }
    for rates, mask in options.values():
        assert np.isclose(predicted_counts(rates, mask, weights, HALF_LIFE, SIGNAL_PROBABILITY, True).sum(), IMPLANTS)
    true_rates, true_mask = options["known_truth_live"]
    for first in (False, True):
        exact = predicted_counts(true_rates, true_mask, weights, HALF_LIFE, SIGNAL_PROBABILITY, first)
        assert np.allclose(fit(exact, true_rates, true_mask, weights, first),
                           [HALF_LIFE, SIGNAL_PROBABILITY], atol=2e-4)
    records = {name: {"all": [], "first": []} for name in options}
    true_signal_counts = []
    ambiguous_first = []
    for _ in range(TRIALS):
        shared_hits = rng.poisson(true_counts_per_tick, size=(PIXELS, stop))
        background = shared_hits[pixel[:, None], np.minimum(slots, stop - 1)] * eligible
        times = rng.exponential(HALF_LIFE / np.log(2), IMPLANTS)
        signal = eligible & (np.floor(times[:, None] / TICK) == DELAY_TICKS)
        signal &= (rng.random(IMPLANTS) < SIGNAL_PROBABILITY)[:, None]
        null, injected = spectra(background, np.zeros_like(signal)), spectra(background, signal)
        true_signal_counts.append(int(signal.sum()))
        first_slot = np.argmax((background + signal) > 0, axis=1)
        first_slots = np.arange(IMPLANTS), first_slot
        ambiguous_first.append(np.count_nonzero(signal[first_slots] & (background[first_slots] > 0)))
        for name, (rates, mask) in options.items():
            for position, kind in enumerate(("all", "first")):
                first = kind == "first"
                model_null = predicted_counts(rates, mask, weights, HALF_LIFE, 0, first)
                residual = null[position][:DELAY_BINS] - model_null[:DELAY_BINS]
                half_life, probability = fit(injected[position], rates, mask, weights, first)
                fitted_signal = predicted_counts(rates, mask, weights, half_life, probability, False)
                recovered = (fitted_signal - rates.T @ weights).sum()
                records[name][kind].append([
                    residual[:8].sum(), residual.sum(), half_life, recovered,
                ])
    summary = {}
    for name, decisions in records.items():
        summary[name] = {}
        for kind, rows in decisions.items():
            data = np.asarray(rows)
            summary[name][kind] = {
                "null_early_mean_sd": [float(data[:, 0].mean()), float(data[:, 0].std(ddof=1))],
                "null_total_mean_sd": [float(data[:, 1].mean()), float(data[:, 1].std(ddof=1))],
                "half_life_q16_q50_q84_s": np.quantile(data[:, 2], [0.16, 0.50, 0.84]).tolist(),
                "median_fitted_pre_ranking_signal": float(np.median(data[:, 3])),
                "half_life_bounds_reached": int(np.isclose(data[:, 2], 0.12).sum() + np.isclose(data[:, 2], 2.5).sum()),
            }
    return {
        "stop_s": stop * TICK,
        "gaps_s": [[start * TICK, end * TICK] for start, end in gaps],
        "true_rates_per_s": truth.tolist(),
        "independent_monitor_rates_per_s": monitor.tolist(),
        "exposure": exposure_support(slots, eligible),
        "median_injected_visible_signal": float(np.median(true_signal_counts)),
        "mean_first_signal_and_background_in_same_bin": float(np.mean(ambiguous_first)),
        "methods": summary,
    }


def replay():
    rng = np.random.default_rng(SEED)
    phase_seconds = 2 * 180
    trained = rng.poisson(TRAIN_RATES * phase_seconds) / phase_seconds
    global_rate = rng.poisson(phase_seconds * TRAIN_RATES.sum()) / (4 * phase_seconds)
    return {
        "seed": SEED, "trials_per_block": TRIALS, "implants_per_block": IMPLANTS,
        "pixels": PIXELS, "bin_width_s": TICK, "delay_bins": DELAY_BINS,
        "phase_width_s": 4 * TICK, "true_half_life_s": HALF_LIFE,
        "true_signal_probability": SIGNAL_PROBABILITY,
        "true_training_rates_per_s": TRAIN_RATES.tolist(),
        "trained_phase_rates_per_s": trained.tolist(), "global_negative_rate_per_s": global_rate,
        "blocks": {
            "stable": run_block(rng, 81, [(39, 44)], TRAIN_RATES, trained, global_rate),
            "profile_drift": run_block(rng, 83, [(39, 44)], np.array([4.6, 0.58, 1.02, 0.24]), trained, global_rate),
            "profile_drift_and_outage": run_block(rng, 75, [(24, 40), (67, 70)], np.array([4.2, 0.50, 0.98, 0.28]), trained, global_rate),
        },
    }


def main():
    parser = argparse.ArgumentParser(description="Replay Li course decay controls and held-out pulsed runs.")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    results = {"course": course_controls(), "synthetic": replay()}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(results, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(args.output)


if __name__ == "__main__":
    main()

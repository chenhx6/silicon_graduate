import argparse
import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar

from replay_li_course_decay_block_holdout import COURSE, COURSE_HASH, centers, checked_bytes, read_histogram
from replay_li_course_event_resampling import ROOT
from replay_li_course_reimplant_competition import decay_integral, partition


OUTPUT = ROOT / "tmp/20261205-li-course-spatial-ownership/results.json"
SEED = 2026120529
GROUPS = 640
CALIBRATION_EVENTS = 14_000
SIDE = 4
GAP = (3.7, 6.7)
HALF_LIFE = np.array([3.9, 0.95])
EFFICIENCY = np.array([0.78, 0.74])
ENERGY_HIGH = np.array([0.68, 0.47])
SHARED_PROBABILITY = 0.32
BACKGROUND_SHARED = 0.22
OFFSETS = np.stack(np.unravel_index(np.arange(9), (3, 3)), axis=1) - 1
CLEAN = np.array([[0.005, 0.02, 0.005], [0.02, 0.90, 0.02], [0.005, 0.02, 0.005]])
SHARED = np.array([[0.03, 0.06, 0.03], [0.12, 0.28, 0.12], [0.03, 0.30, 0.03]])


def course():
    lines = checked_bytes(COURSE, COURSE_HASH).decode("utf-8").splitlines()
    time_windows = [(0, 500), (500, 1500), (5000, 10000), (10000, 20000)]
    ac = {}
    for label, locator, name in (
        ("same", 8660, "hdtAc211a"), ("diagonal", 8741, "hdtAc211b"), ("edge", 8815, "hdtAc211c"),
    ):
        hist, stored = read_histogram(lines[locator - 1], name)
        delay = centers(hist, "fXaxis")
        ac[label] = [int(stored[1:-1][(delay >= low) & (delay < high)].sum()) for low, high in time_windows]
    hist, contents = read_histogram(lines[9245], "hEvsTall")
    delay = centers(hist, "fXaxis")
    energy = centers(hist, "fYaxis")
    matrix = contents.reshape(len(energy) + 2, len(delay) + 2)[1:-1, 1:-1]
    ra_windows = [(-8000, -3000), (0, 2500), (2500, 5000), (5000, 10000), (10000, 15000)]
    ra = {}
    for low, high in ((6960, 6990), (7000, 7030), (7050, 7080)):
        energy_mask = (energy >= low) & (energy < high)
        ra[f"{low}_{high}"] = [
            int(matrix[np.ix_(energy_mask, (delay >= left) & (delay < right))].sum())
            for left, right in ra_windows
        ]
    assert [ac[label][0] for label in ("same", "edge", "diagonal")] == [1665, 70, 26]
    assert sum(ra["7000_7030"][1:3]) == 1195
    return {"ac211_delay_ms": time_windows, "ac211": ac, "ra210_delay_ms": ra_windows, "ra210_same_pixel": ra}


def true_kernel(drift):
    shared = SHARED[::-1] if drift else SHARED
    kernel = np.stack(((1 - SHARED_PROBABILITY) * CLEAN, SHARED_PROBABILITY * shared)).reshape(2, 9)
    assert np.isclose(kernel.sum(), 1)
    return kernel


def calibrate(rng, truth):
    labelled = rng.multinomial(CALIBRATION_EVENTS, truth.ravel()).reshape(2, 9)
    return (labelled + 0.5) / (labelled.sum() + 0.5 * labelled.size)


@dataclass
class Group:
    implants: np.ndarray
    source_pixels: np.ndarray
    species: np.ndarray
    times: np.ndarray
    pixels: np.ndarray
    topology: np.ndarray
    energy_high: np.ndarray
    owners: np.ndarray
    stop: float
    gap_column: int


def active_pixels(pixels):
    return ((pixels >= 0) & (pixels < SIDE)).all(axis=-1) & ~((pixels[..., 0] == 3) & (pixels[..., 1] == 0))


def observed(pixels, times, stop, gap_column):
    return active_pixels(pixels) & (times < stop) & ~(
        (pixels[:, 0] == gap_column) & (times >= GAP[0]) & (times < GAP[1])
    )


def background_rate(times, pixels):
    base = 0.007 + 0.003 * pixels[:, 0]
    return base * np.where(times % 2.5 < 0.65, 2.0, 1.0)


def make_group(rng, kernel):
    n_parents = int(rng.integers(4, 6))
    implants = rng.uniform(0.5, 2.0) + np.r_[0, np.cumsum(rng.uniform(0.45, 1.65, n_parents - 1))]
    origin = rng.integers(SIDE - 1, size=2)
    source_pixels = origin + rng.integers(2, size=(n_parents, 2))
    species = rng.integers(2, size=n_parents)
    stop = float(rng.uniform(11.6, 16))
    gap_column = int(origin[0] + 1)
    tags = rng.choice(18, p=kernel.ravel(), size=n_parents)
    signal_pixel = source_pixels + OFFSETS[tags % 9]
    delayed = implants + rng.exponential(HALF_LIFE[species] / np.log(2))
    accepted = (rng.random(n_parents) < EFFICIENCY[species]) & observed(signal_pixel, delayed, stop, gap_column)
    highest_rate = 2 * (0.007 + 0.003 * (SIDE - 1))
    draws = rng.poisson(highest_rate * SIDE**2 * stop)
    times = rng.uniform(0, stop, draws)
    pixels = rng.integers(SIDE, size=(draws, 2))
    kept = (rng.random(draws) < background_rate(times, pixels) / highest_rate) & observed(pixels, times, stop, gap_column)
    n_noise = int(kept.sum())
    all_times = np.r_[delayed[accepted], times[kept]]
    order = all_times.argsort()
    return Group(
        implants, source_pixels, species, all_times[order], np.concatenate((signal_pixel[accepted], pixels[kept]))[order],
        np.r_[tags[accepted] // 9, rng.random(n_noise) < BACKGROUND_SHARED][order],
        np.r_[(rng.random(n_parents) < ENERGY_HIGH[species])[accepted], rng.random(n_noise) < 0.5][order],
        np.r_[np.flatnonzero(accepted), np.full(n_noise, -1)][order], stop, gap_column,
    )


def spatial_support(group, inverse_mean, use_gap):
    output_pixels = group.source_pixels[:, None, :] + OFFSETS
    duration_mass = decay_integral(0, group.stop, group.implants, inverse_mean)[:, None]
    if use_gap:
        gap_mass = decay_integral(*GAP, group.implants, inverse_mean)[:, None]
        duration_mass = duration_mass - (output_pixels[..., 0] == group.gap_column) * gap_mass
    return duration_mass * active_pixels(output_pixels)


def edge_weights(group, kernel, half_life, use_gap=True):
    inverse_mean = np.log(2) / np.array([half_life, HALF_LIFE[1]])[group.species]
    eff = EFFICIENCY[group.species]
    support = spatial_support(group, inverse_mean, use_gap)
    misses = 1 - eff * (support @ kernel.sum(axis=0))
    diff = group.pixels[:, None, :] - group.source_pixels
    neighbor = (np.abs(diff) <= 1).all(axis=-1)
    index = np.clip(diff[..., 0] + 1, 0, 2) * 3 + np.clip(diff[..., 1] + 1, 0, 2)
    spatial = kernel[group.topology[:, None], index] * neighbor
    delays = group.times[:, None] - group.implants
    energy = np.where(group.energy_high[:, None], ENERGY_HIGH[group.species], 1 - ENERGY_HIGH[group.species])
    density = spatial * energy * eff * inverse_mean * np.exp(-inverse_mean * np.maximum(delays, 0)) * (delays > 0)
    ambient = 0.5 * background_rate(group.times, group.pixels) * np.where(
        group.topology, BACKGROUND_SHARED, 1 - BACKGROUND_SHARED
    )
    return density / (ambient[:, None] * misses), np.log(misses).sum()


def fit(groups, kernel, use_gap=True):
    def objective(half_life):
        result = 0.0
        for group in groups:
            weights, misses = edge_weights(group, kernel, half_life, use_gap)
            result -= np.log(partition(weights)) + misses
        return result

    result = minimize_scalar(objective, bounds=(0.6, 12), method="bounded")
    if not result.success:
        raise RuntimeError("spatial lifetime optimization failed")
    return float(result.x)


def nearest(group, radius):
    distance = np.max(np.abs(group.pixels[:, None, :] - group.source_pixels), axis=-1)
    delays = group.times[:, None] - group.implants
    eligible = (distance <= radius) & (delays > 0)
    chosen = np.argmax(np.where(eligible, -delays, -np.inf), axis=1)
    result = np.zeros(eligible.shape)
    rows = np.flatnonzero(eligible.any(axis=1))
    result[rows, chosen[rows]] = 1
    return result


def summarize(groups, kernels):
    methods = ["same_nearest", "neighbors_nearest", *kernels]
    totals = {name: np.zeros(4) for name in methods}
    n_true = n_migrated = lost_to_later_adjacent = 0
    for group in groups:
        truth = group.owners[:, None] == np.arange(len(group.implants))
        distance = np.max(np.abs(group.pixels[:, None, :] - group.source_pixels), axis=-1)
        migrated = truth & (distance > 0)
        n_true += int(truth.sum())
        n_migrated += int(migrated.sum())
        hard = {"same_nearest": nearest(group, 0), "neighbors_nearest": nearest(group, 1)}
        lost_to_later_adjacent += int((truth & (hard["same_nearest"] > hard["neighbors_nearest"])).sum())
        for name in methods:
            if name in hard:
                assigned = hard[name]
                probabilities = None
            else:
                weights, _ = edge_weights(group, kernels[name], HALF_LIFE[0])
                _, probabilities = partition(weights, marginals=True)
                assigned = probabilities > 0.5
            totals[name] += [
                assigned.sum(), assigned[truth].sum(), assigned[migrated].sum(),
                probabilities[truth].sum() if probabilities is not None else 0,
            ]
    return {
        "visible_true_links": n_true, "visible_migrated_true_links": n_migrated,
        "true_same_pixel_assignments_displaced_by_widening": lost_to_later_adjacent,
        "methods": {
            name: {
                "selected": int(total), "true_selected": int(correct), "migrated_true_selected": int(migrated),
                "precision": float(correct / total), "recall": float(correct / n_true),
                "sum_marginal_on_true_edges": float(marginal) if name in kernels else None,
                "fitted_target_half_life_s": fit(groups, kernels[name]) if name in kernels else None,
            }
            for name, (total, correct, migrated, marginal) in totals.items()
        },
        "local_calibration_half_life_omitting_gap_s": fit(groups, kernels["signed_local"], use_gap=False),
    }


def main():
    parser = argparse.ArgumentParser(description="Replay signed spatial migration and competition for decay-hit ownership.")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    rng = np.random.default_rng(SEED)
    empirical = course()
    stable, drift = true_kernel(False), true_kernel(True)
    frozen = calibrate(rng, stable)
    local_drift = calibrate(rng, drift)
    flat = np.broadcast_to(frozen.sum(axis=1)[:, None] / 9, (2, 9))
    signed = frozen.reshape(2, 3, 3)
    unsigned = ((signed + signed[:, ::-1, :]) / 2).reshape(2, 9)
    corner_acceptance = stable.sum(axis=0)[(OFFSETS >= 0).all(axis=1)].sum()
    assert 0 < corner_acceptance < 1
    replays = {}
    for name, truth, local in (("stable", stable, frozen), ("direction_drift", drift, local_drift)):
        kernels = {"uniform_neighbors": flat, "unsigned_x": unsigned, "signed_frozen": frozen, "signed_local": local}
        replays[name] = summarize([make_group(rng, truth) for _ in range(GROUPS)], kernels)
    result = {
        "seed": SEED, "groups_per_configuration": GROUPS, "calibration_events_per_sample": CALIBRATION_EVENTS,
        "true_half_life_s": HALF_LIFE.tolist(), "course": empirical, "replay": replays,
        "signed_offsets_dxdy": OFFSETS.tolist(), "frozen_spatial_kernel": frozen.tolist(),
        "local_drift_spatial_kernel": local_drift.tolist(), "geometric_corner_acceptance_stable": float(corner_acceptance),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(args.output)


if __name__ == "__main__":
    main()

import argparse
import json
import re
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, minimize_scalar

from replay_li_course_decay_block_holdout import COURSE, COURSE_HASH, PAPER, PAPER_HASH, centers, checked_bytes, read_histogram
from replay_li_course_event_resampling import ROOT


OUTPUT = ROOT / "tmp/20261205-li-course-reimplant-competition/results.json"
SEED = 2026120521
GROUPS = 640
TRAINING_GROUPS_PER_CONFIGURATION = 320
HALF_LIVES = np.array([2.7, 0.95])
EFFICIENCY = np.array([0.76, 0.71])
HIGH_MARK = np.array([0.22, 0.66])
GAP = (4.5, 6.6)
BACKGROUND_HIGH = 0.42
BACKGROUND_LOW = 0.14


def course():
    checked_bytes(PAPER, PAPER_HASH)
    lines = checked_bytes(COURSE, COURSE_HASH).decode("utf-8").splitlines()
    histogram, contents = read_histogram(lines[9737], "htemp")
    axis = histogram["fXaxis"]
    multiplicity = centers(histogram, "fXaxis")
    assert (axis["fXmin"], axis["fXmax"], axis["fNbins"]) == (0, 5, 5)
    assert contents[0] == contents[-1] == 0
    multiplicity = np.floor(multiplicity).astype(int)
    counts = contents[1:-1].copy()
    total = re.search(r"implantation / decay-candidate events = (\d+) / (\d+)", lines[8218])
    implants = int(total[1])
    nonempty = int(counts[multiplicity > 0].sum())
    counts[0] = implants - nonempty
    references = int(multiplicity @ counts)
    assert implants == 77_672
    occupancy = np.array([0.25, 0.5, 1, 2])
    return {
        "implant_rows": implants,
        "multiplicity_counts": counts.tolist(),
        "candidate_references": references,
        "nonempty_implants": nonempty,
        "extra_references_beyond_one_per_nonempty_implant": references - nonempty,
        "poisson_mean_by_exercise": occupancy.tolist(),
        "fixed_interval_p_at_least_two": (1 - np.exp(-occupancy) * (1 + occupancy)).tolist(),
        "known_anchor_p_at_least_one_new": (-np.expm1(-occupancy)).tolist(),
    }


def phase_background(time):
    return np.where(time % 2.5 < 0.60, BACKGROUND_HIGH, BACKGROUND_LOW)


@dataclass
class Group:
    implants: np.ndarray
    species: np.ndarray
    candidates: np.ndarray
    marks: np.ndarray
    owners: np.ndarray
    stop: float
    gap: tuple | None


def observable(time, stop, gap):
    accepted = (time >= 0) & (time < stop)
    if gap is not None:
        accepted &= (time < gap[0]) | (time >= gap[1])
    return accepted


def make_group(rng, dense):
    n_parents = int(rng.integers(4, 6)) if dense else 2
    separations = rng.uniform(0.45, 1.4, n_parents - 1) if dense else rng.uniform(4.8, 6.0, n_parents - 1)
    implants = rng.uniform(0.75, 3.9) + np.r_[0, np.cumsum(separations)]
    species = rng.integers(0, 2, n_parents)
    stop = float(rng.uniform(11.6, 15.0))
    gap = GAP if rng.random() < (0.80 if dense else 0.35) else None
    signal = implants + rng.exponential(HALF_LIVES[species] / np.log(2))
    seen = (rng.random(n_parents) < EFFICIENCY[species]) & observable(signal, stop, gap)
    signal_marks = rng.random(n_parents) < HIGH_MARK[species]
    ambient = rng.uniform(0, stop, rng.poisson(BACKGROUND_HIGH * stop))
    ambient = ambient[
        (rng.random(ambient.size) < phase_background(ambient) / BACKGROUND_HIGH)
        & observable(ambient, stop, gap)
    ]
    times = np.r_[signal[seen], ambient]
    owners = np.r_[np.flatnonzero(seen), np.full(ambient.size, -1)]
    marks = np.r_[signal_marks[seen], rng.random(ambient.size) < 0.5]
    order = times.argsort()
    return Group(implants, species, times[order], marks[order], owners[order], stop, gap)


def decay_integral(start, stop, implants, inverse_mean):
    low = np.maximum(start - implants, 0)
    high = np.maximum(stop - implants, 0)
    return np.exp(-inverse_mean * low) * -np.expm1(-inverse_mean * (high - low))


def link_weights(group, half_life, use_gap=True, use_energy=True):
    inverse_mean = np.log(2) / np.array([half_life, HALF_LIVES[1]])[group.species]
    efficiency = EFFICIENCY[group.species]
    visibility = decay_integral(0, group.stop, group.implants, inverse_mean)
    if use_gap and group.gap is not None:
        visibility -= decay_integral(*group.gap, group.implants, inverse_mean)
    misses = 1 - efficiency * visibility
    times = group.candidates
    delays = times[:, None] - group.implants
    prior_high = HIGH_MARK[group.species] if use_energy else np.full(len(group.species), 0.5)
    mark_probability = np.where(group.marks[:, None], prior_high, 1 - prior_high)
    signal_density = (efficiency * inverse_mean * np.exp(-inverse_mean * np.maximum(delays, 0))
                      * mark_probability * (delays > 0))
    background_density = 0.5 * phase_background(times)
    return signal_density / (background_density[:, None] * misses), np.log(misses).sum()


@lru_cache
def state_moves(n_parents):
    states = np.arange(1 << n_parents)
    empty = [(states & (1 << parent)) == 0 for parent in range(n_parents)]
    return [(states[free], states[free] | (1 << parent)) for parent, free in enumerate(empty)]


def partition(weights, marginals=False):
    n_hits, n_parents = weights.shape
    states = 1 << n_parents
    moves = state_moves(n_parents)
    forward = np.zeros((n_hits + 1, states))
    forward[0, 0] = 1
    for hit, row in enumerate(weights):
        forward[hit + 1] = forward[hit]
        for parent, (before, after) in enumerate(moves):
            forward[hit + 1, after] += row[parent] * forward[hit, before]
    total = forward[-1].sum()
    if not marginals:
        return total
    probabilities = np.zeros_like(weights)
    backward = np.ones(states)
    for hit in reversed(range(n_hits)):
        updated = backward.copy()
        for parent, (before, after) in enumerate(moves):
            term = weights[hit, parent] * backward[after]
            probabilities[hit, parent] = forward[hit, before] @ term / total
            updated[before] += term
        backward = updated
    assert np.isclose(backward[0], total)
    assert np.all(probabilities.sum(axis=0) <= 1 + 1e-10)
    assert np.all(probabilities.sum(axis=1) <= 1 + 1e-10)
    return total, probabilities


def verify_partition():
    weights = np.array([[2., 3.], [5., 7.]])
    total, probabilities = partition(weights, marginals=True)
    assert total == 47
    assert np.allclose(probabilities, np.array([[16., 18.], [20., 21.]]) / 47)
    assert partition(np.zeros((0, 3))) == 1


def fit(groups, use_gap, profile=False):
    def objective(half_life):
        value = 0.0
        for group in groups:
            weights, log_misses = link_weights(group, half_life, use_gap)
            value -= np.log(partition(weights)) + log_misses
        return value

    low, high = 0.45, 9.0
    result = minimize_scalar(objective, method="bounded", bounds=(low, high))
    if not result.success:
        raise RuntimeError("lifetime optimization failed")
    if not profile:
        return float(result.x)

    def cross(half_life):
        return objective(half_life) - result.fun - 0.5

    left = float(brentq(cross, low, result.x)) if cross(low) > 0 else None
    right = float(brentq(cross, result.x, high)) if cross(high) > 0 else None
    return float(result.x), [left, right]


def hard_assignments(group):
    eligible = np.searchsorted(group.implants, group.candidates, side="left") - 1
    hits = np.flatnonzero(eligible >= 0)
    nearest_parents = eligible[hits]
    _, first = np.unique(nearest_parents, return_index=True)
    return (hits, nearest_parents), (hits[first], nearest_parents[first])


def summarize(groups, calibrated_half_life):
    assigned = {name: np.zeros(2) for name in ("nearest", "censor_first", "marginals", "posterior_over_half", "marginals_no_mark")}
    truth_size = cross_reimplant = multiple_parents = multiple_children = 0
    calibration = np.zeros((5, 3))
    estimate, profile = fit(groups, use_gap=True, profile=True)
    for group in groups:
        truth = group.owners[:, None] == np.arange(len(group.implants))
        eligible = group.candidates[:, None] > group.implants
        truth_size += int(truth.sum())
        multiple_parents += int((eligible.sum(axis=1) > 1).sum())
        latest = np.searchsorted(group.implants, group.candidates, side="left") - 1
        cross_reimplant += int(((group.owners >= 0) & (group.owners != latest)).sum())
        for name, (hit, parent) in zip(("nearest", "censor_first"), hard_assignments(group), strict=True):
            assigned[name] += [len(hit), truth[hit, parent].sum()]
            if name == "nearest":
                multiple_children += len(parent) - len(np.unique(parent))
        for name, use_energy in (("marginals", True), ("marginals_no_mark", False)):
            weights, _ = link_weights(group, calibrated_half_life, use_energy=use_energy)
            _, probs = partition(weights, marginals=True)
            assigned[name] += [probs.sum(), probs[truth].sum()]
            if use_energy:
                selected = probs > 0.5
                assigned["posterior_over_half"] += [selected.sum(), selected[truth].sum()]
                bins = np.minimum(np.floor(probs[eligible] * len(calibration)).astype(int), len(calibration) - 1)
                np.add.at(calibration, bins, np.c_[np.ones(len(bins)), probs[eligible], truth[eligible]])
    return {
        "visible_true_links": truth_size,
        "true_links_crossing_a_reimplant": cross_reimplant,
        "hits_with_multiple_earlier_parents": multiple_parents,
        "nearest_extra_assignments_to_already_used_parent": multiple_children,
        "target_half_life_s_with_live_mask": estimate,
        "target_half_life_profile_crossings_s": profile,
        "target_half_life_s_ignoring_gap": fit(groups, use_gap=False),
        "methods": {
            name: {
                "assigned": float(total), "true_assigned": float(correct),
                "precision": float(correct / total), "true_links_retained": float(correct / truth_size),
            }
            for name, (total, correct) in assigned.items()
        },
        "edge_reliability_count_sum_probability_sum_true": calibration.tolist(),
    }


def main():
    parser = argparse.ArgumentParser(description="Replay shared-candidate reimplantation and partial matching.")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    verify_partition()
    rng = np.random.default_rng(SEED)
    training = [
        make_group(rng, dense)
        for dense in (False, True)
        for _ in range(TRAINING_GROUPS_PER_CONFIGURATION)
    ]
    calibrated_half_life = fit(training, use_gap=True)
    result = {
        "course": course(), "seed": SEED, "independent_groups_per_configuration": GROUPS,
        "training_groups_per_configuration": TRAINING_GROUPS_PER_CONFIGURATION,
        "training_half_life_s_for_assignment": calibrated_half_life,
        "true_half_lives_s": HALF_LIVES.tolist(),
        "replay": {
            name: summarize([make_group(rng, dense) for _ in range(GROUPS)], calibrated_half_life)
            for name, dense in (("sparse", False), ("crowded", True))
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(args.output)


if __name__ == "__main__":
    main()

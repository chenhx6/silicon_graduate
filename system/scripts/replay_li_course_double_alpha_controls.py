import argparse
import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from replay_li_course_decay_block_holdout import COURSE, COURSE_HASH, centers, checked_bytes, read_histogram
from replay_li_course_event_resampling import ROOT


OUTPUT = ROOT / "tmp/20261205-li-course-double-alpha-controls/results.json"
SHIP = ROOT / "raw/papers/gpt/query/20261203-li-course-double-alpha/devaraja-2015-ship.pdf"
SHIP_HASH = "5940bbfe73f4c05457ac09e574b95f593608037319833d18f532a6ff03598187"
SEED = 2026120514
PIXELS = 12
RUNS = 32
RUN_LENGTH = 180
TAG_EFFICIENCY = 0.45
PULSE_PERIOD = 2.5
CATEGORIES = ("own_chain", "other_complete_chain", "contaminant", "other_pair")
DELAY_EDGES = np.array([0, 1, 3, 6, 10, 19])


def course():
    checked_bytes(SHIP, SHIP_HASH)
    lines = checked_bytes(COURSE, COURSE_HASH).decode("utf-8").splitlines()
    spectrum, counts = read_histogram(lines[9813], "hbe12")
    _, delays = read_histogram(lines[9889], "hdt12")
    parent = centers(spectrum, "fXaxis")
    daughter = centers(spectrum, "fYaxis")
    matrix = counts.reshape(len(daughter) + 2, len(parent) + 2)
    mother_windows = [(7330, 7420), (7430, 7520), (7530, 7620)]
    daughter_windows = [(6620, 6710), (6720, 6810), (6820, 6910)]

    def mask(axis, interval):
        low, high = interval
        return (low <= axis) & (axis < high)

    grid = []
    for child_range in daughter_windows:
        grid.append([
            int(matrix[1:-1, 1:-1][np.ix_(mask(daughter, child_range), mask(parent, mother_range))].sum())
            for mother_range in mother_windows
        ])
    assert (matrix.sum(), delays.sum()) == (877, 475)
    assert grid[1][1] == 472
    assert daughter.max() < mother_windows[1][0]
    return {
        "mother_windows_keV": mother_windows,
        "daughter_windows_keV": daughter_windows,
        "daughter_rows_mother_columns": grid,
        "exact_course_time_and_energy_pairs": int(delays.sum()),
        "total_matrix_pairs_including_flow": int(matrix.sum()),
        "second_energy_overflow_all_first_energy": int(matrix[-1].sum()),
        "swapped_core_upper_bound_from_second_energy_overflow": int(
            matrix[-1, 1:-1][mask(parent, daughter_windows[1])].sum()
        ),
    }


@dataclass
class Hits:
    time: np.ndarray
    owner: np.ndarray
    contaminant: np.ndarray
    companion: np.ndarray

    @classmethod
    def combine(cls, times, owners, contaminants, companions):
        joined = [np.concatenate(parts) for parts in (times, owners, contaminants, companions)]
        order = np.argsort(joined[0])
        return cls(*(column[order] for column in joined))

    def live(self, gaps):
        accepted = live_mask(self.time, gaps)
        return Hits(*(column[accepted] for column in (self.time, self.owner, self.contaminant, self.companion)))

    def reversed(self):
        return Hits(-self.time[::-1], self.owner[::-1], self.contaminant[::-1], self.companion[::-1])


def live_mask(times, gaps):
    kept = (times >= 0) & (times < RUN_LENGTH)
    for low, high in gaps:
        kept &= (times < low) | (times >= high)
    return kept


def pulse_points(rng, baseline_rate, spill_multiplier):
    times = rng.uniform(0, RUN_LENGTH, rng.poisson(baseline_rate * spill_multiplier * RUN_LENGTH))
    spill = times % PULSE_PERIOD < 0.5
    return times[spill | (rng.random(times.size) < 1 / spill_multiplier)]


def decay_times(rng, origins, half_life):
    return origins + rng.exponential(half_life / np.log(2), origins.size)


def make_pixel(rng, pixel, chains, contaminants, gaps):
    tier = (pixel // 2) % 2
    activity = (0.60, 1.65)[tier]
    implants = pulse_points(rng, 0.084 * activity, 14)
    implants = np.sort(implants[live_mask(implants, gaps)])
    owner_ids = pixel * 100_000 + np.arange(len(implants))
    parents = decay_times(rng, implants, 0.256)
    daughters = decay_times(rng, parents, 14.8)
    parent_seen = (rng.random(implants.size) < 0.72) & chains
    daughter_seen = (rng.random(implants.size) < 0.60) & chains
    noise_parent = pulse_points(rng, 0.080 * activity, 9)
    noise_daughter = pulse_points(rng, 0.105 * activity, 5)
    foreign_origins = pulse_points(rng, 0.055 * activity, 20)
    foreign = decay_times(rng, foreign_origins, 8.0) if contaminants else foreign_origins[:0]
    tagged = rng.random(foreign.size) < TAG_EFFICIENCY
    parent = Hits.combine(
        (parents[parent_seen], noise_parent),
        (owner_ids[parent_seen], np.full(noise_parent.size, -1)),
        (np.zeros(parent_seen.sum(), bool), np.zeros(noise_parent.size, bool)),
        (np.zeros(parent_seen.sum(), bool), np.zeros(noise_parent.size, bool)),
    ).live(gaps)
    daughter = Hits.combine(
        (daughters[daughter_seen], noise_daughter, foreign),
        (owner_ids[daughter_seen], np.full(noise_daughter.size + foreign.size, -1)),
        (np.zeros(daughter_seen.sum() + noise_daughter.size, bool), np.ones(foreign.size, bool)),
        (np.zeros(daughter_seen.sum() + noise_daughter.size, bool), tagged),
    ).live(gaps)
    central = (implants >= 20) & (implants < RUN_LENGTH - 20)
    return implants[central], owner_ids[central], parent, daughter


def count_pairs(anchors, owners, first_hits, second_hits):
    first_lows = np.searchsorted(first_hits.time, anchors, side="right")
    first_highs = np.searchsorted(first_hits.time, anchors + 0.7, side="left")
    second_lows = np.searchsorted(second_hits.time, first_hits.time, side="right")
    second_highs = np.searchsorted(second_hits.time, first_hits.time + 19, side="left")
    counts = np.zeros((len(CATEGORIES), len(DELAY_EDGES) - 1), dtype=np.int64)
    tagged = np.zeros(len(DELAY_EDGES) - 1, dtype=np.int64)
    anchors_per_second = np.zeros(second_hits.time.size, dtype=np.int64)
    last_anchor = np.full(second_hits.time.size, -1)
    for owner, low, high in zip(owners, first_lows, first_highs, strict=True):
        for index in range(low, high):
            selected = slice(second_lows[index], second_highs[index])
            child_owners = second_hits.owner[selected]
            is_chain = (first_hits.owner[index] >= 0) & (child_owners == first_hits.owner[index])
            is_contaminant = first_hits.contaminant[index] | second_hits.contaminant[selected]
            classes = np.select(
                (is_chain & (child_owners == owner), is_chain, is_contaminant), (0, 1, 2), default=3
            )
            delay = second_hits.time[selected] - first_hits.time[index]
            bins = np.searchsorted(DELAY_EDGES, delay, side="right") - 1
            np.add.at(counts, (classes, bins), 1)
            np.add.at(tagged, bins, first_hits.companion[index] | second_hits.companion[selected])
            anchors_per_second[selected] += last_anchor[selected] != owner
            last_anchor[selected] = owner
    return counts, tagged, int(np.count_nonzero(anchors_per_second > 1))


def run_block(rng, chains, contaminants):
    gaps = [(65.1, 72.9), (119.0, 120.4)]
    streams = [make_pixel(rng, pixel, chains, contaminants, gaps) for pixel in range(PIXELS)]
    choices = (
        "forward", "wrong_pixel_matched_tier", "wrong_pixel_unmatched_tier",
        "wrong_pixel_after_parent", "reverse_time", "reverse_energy",
    )
    block = {name: [np.zeros((len(CATEGORIES), len(DELAY_EDGES) - 1), dtype=int),
                    np.zeros(len(DELAY_EDGES) - 1, dtype=int), 0] for name in choices}
    for pixel, (anchors, owners, mother, child) in enumerate(streams):
        control_matches = (
            (anchors, mother, child),
            (anchors, *streams[pixel ^ 1][2:]),
            (anchors, *streams[pixel ^ 2][2:]),
            (anchors, mother, streams[pixel ^ 1][3]),
            (-anchors, mother.reversed(), child.reversed()),
            (anchors, child, mother),
        )
        for name, (reference, first, second) in zip(choices, control_matches, strict=True):
            counts, tagged, reused = count_pairs(reference, owners, first, second)
            block[name][0] += counts
            block[name][1] += tagged
            block[name][2] += reused
    assert all(block[name][0][0].sum() == 0 for name in choices[1:])
    assert block["reverse_time"][0][1].sum() == 0
    assert block["reverse_energy"][0][1].sum() == 0
    return block


def summarize(blocks):
    report = {}
    target = np.asarray([block["forward"][0][0].sum() for block in blocks])
    forward = np.asarray([block["forward"][0].sum() for block in blocks])
    forward_tagged = np.asarray([block["forward"][1].sum() for block in blocks])
    for name in blocks[0]:
        counts = np.asarray([block[name][0] for block in blocks])
        tags = np.asarray([block[name][1] for block in blocks])
        total = counts.sum(axis=(1, 2))
        reuses = [block[name][2] for block in blocks]
        errors = (forward - total - target)
        adjusted = errors - (forward_tagged - tags.sum(axis=1)) / TAG_EFFICIENCY
        report[name] = {
            "total": int(total.sum()),
            "by_category_and_delay": dict(zip(CATEGORIES, counts.sum(axis=0).tolist(), strict=True)),
            "tagged_contaminant_pairs": int(tags.sum()),
            "tag_inferred_contaminant_pairs": float(tags.sum() / TAG_EFFICIENCY),
            "sum_of_pixel_views_second_hits_used_by_multiple_anchors": sum(reuses),
            "unscaled_estimate_minus_own_before_tag": float(errors.sum()) if name != "forward" else None,
            "unscaled_estimate_minus_own_after_tag": float(adjusted.sum()) if name != "forward" else None,
            "paired_error_before_tag_mean_sd_per_run": [float(errors.mean()), float(errors.std(ddof=1))]
            if name != "forward" else None,
        }
    return report


def main():
    parser = argparse.ArgumentParser(description="Replay double-alpha sidebands and shared candidate controls.")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    empirical = course()
    rng = np.random.default_rng(SEED)
    simulations = {
        "accidentals_only": summarize([run_block(rng, False, False) for _ in range(RUNS)]),
        "chains_and_contaminant": summarize([run_block(rng, True, True) for _ in range(RUNS)]),
    }
    result = {
        "course": empirical, "replay": simulations, "seed": SEED, "runs_per_configuration": RUNS,
        "pixels": PIXELS, "tag_efficiency": TAG_EFFICIENCY, "delay_edges_s": DELAY_EDGES.tolist(),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(args.output)


if __name__ == "__main__":
    main()

import argparse
import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, minimize
from scipy.special import ndtr, xlogy

from replay_li_course_gain_alignment import peak_fraction
from replay_li_course_tail_transfer import (
    AUXILIARY_EXPOSURE, BACKGROUND, CONTROL_EDGES, CONTROL_SCALE, CUTOFF, EDGES, ROOT, SHIFTS,
    SIGMAS, STRONG_AREA, STRONG_FRACTIONS, TAIL_AREA, course, isolated_fit, isolated_mean,
    isolated_shape, target_design,
)


OUTPUT = ROOT / "tmp/20261208-li-course-joint-tail/results.json"
SEED = 2026120821
REPEATS = 192
LIMIT_REPEATS = 48
SCALES = np.r_[60., STRONG_AREA, TAIL_AREA, BACKGROUND, CONTROL_SCALE]
LOSS_BOUNDS = (.35, 4.5)
MAX_TRANSFER = .6


def bin_tail(edges, width, loss):
    normalized = edges / width
    exponent = edges / loss + width**2 / (2 * loss**2)
    complement = -normalized - width / loss
    exp_factor = np.exp(exponent)
    cdf = ndtr(normalized) + exp_factor * ndtr(complement)
    derivative = exp_factor * (
        (-edges / loss**2 - width**2 / loss**3) * ndtr(complement)
        + np.exp(-.5 * complement**2) / np.sqrt(2 * np.pi) * width / loss**2
    )
    return np.maximum(np.diff(cdf), 0), np.diff(derivative)


def poisson_cost(observed, mean, reference):
    mean = mean + 1e-10
    return float(np.sum(mean - observed + xlogy(observed, reference / mean))), 1 - observed / mean


@dataclass
class Sample:
    counts: np.ndarray
    isolated: np.ndarray
    auxiliary: int
    exposure: float
    search_base: np.ndarray
    search_edges: np.ndarray
    control_base: np.ndarray


def samples(rng, control_tau, truth, exposure):
    expected = target_design(SHIFTS, 1.10) @ [truth, STRONG_AREA, TAIL_AREA, BACKGROUND]
    isolated_expected = isolated_mean(control_tau, exposure)
    control_base = isolated_shape(1.10)
    for _ in range(REPEATS):
        measured_shift = SHIFTS + rng.normal(0., .075, len(SHIFTS))
        yield Sample(
            rng.poisson(expected), rng.poisson(isolated_expected), int(rng.poisson(AUXILIARY_EXPOSURE * TAIL_AREA)),
            exposure, target_design(measured_shift, 1.10), EDGES - measured_shift[:, None], control_base,
        )


def fit(sample, donor, mode, fixed=None, seed=None):
    joint = mode != "plugin"
    tolerance = mode == "bounded"
    slots = list(range(4 + 4 * joint + tolerance))
    if fixed is not None:
        slots.remove(0)
    base = np.r_[np.ones(7), donor, donor]
    if seed is not None:
        base[:] = seed
    if fixed is not None:
        base[0] = fixed / SCALES[0]
    if not joint:
        base[7] = donor
    bounds = [(0., 20.) if slot < 7 else LOSS_BOUNDS for slot in slots]
    search_reference = np.maximum(sample.counts, 1)
    control_reference = np.maximum(sample.isolated, 1)

    def objective(values):
        parameters = base.copy()
        parameters[slots] = values
        amplitudes = parameters[:7] * SCALES
        target_loss = parameters[8 if tolerance else 7]
        search_shape = sample.search_base.copy()
        shape, derivative = bin_tail(sample.search_edges, SIGMAS[:, None], target_loss)
        search_shape[:, 2] = (STRONG_FRACTIONS[:, None] * shape).ravel()
        search_gradient = (STRONG_FRACTIONS[:, None] * derivative).ravel()
        cost, residual = poisson_cost(sample.counts, search_shape @ amplitudes[:4], search_reference)
        gradient = np.zeros(9)
        gradient[:4] = (residual @ search_shape) * SCALES[:4]
        gradient[8 if tolerance else 7] = amplitudes[2] * (residual @ search_gradient)
        aux_mean = AUXILIARY_EXPOSURE * amplitudes[2]
        aux_cost, aux_grad = poisson_cost(sample.auxiliary, aux_mean, max(1, sample.auxiliary))
        cost += aux_cost
        gradient[2] += aux_grad * AUXILIARY_EXPOSURE * SCALES[2]
        if joint:
            control = sample.control_base.copy()
            control[:, 1], derivative = bin_tail(CONTROL_EDGES, .8, parameters[7])
            control *= sample.exposure
            control_cost, control_residual = poisson_cost(sample.isolated, control @ amplitudes[4:], control_reference)
            cost += control_cost
            gradient[4:7] = (control_residual @ control) * SCALES[4:]
            gradient[7] += sample.exposure * amplitudes[5] * (control_residual @ derivative)
        return cost, gradient[slots]

    if tolerance:
        difference = np.zeros(9)
        difference[7], difference[8] = -1, 1
        difference = difference[slots]
        constraints = {
            "type": "ineq", "fun": lambda values: MAX_TRANSFER + np.array([1, -1]) * (difference @ values),
            "jac": lambda values: np.outer([1, -1], difference),
        }
    else:
        constraints = ()
    starts = [base[slots]]
    if joint:
        for tau in (1.1, 2.6) if seed is None else (1.1,):
            alternate = base.copy()
            alternate[7:] = tau
            starts.append(alternate[slots])
    if tolerance and seed is None:
        for sign in (-1, 1):
            alternate = base.copy()
            alternate[8] = np.clip(donor + sign * MAX_TRANSFER, *LOSS_BOUNDS)
            starts.append(alternate[slots])
    solutions = [
        minimize(objective, start, jac=True, bounds=bounds, constraints=constraints,
                 method="SLSQP" if tolerance else "L-BFGS-B",
                 options={"ftol": 1e-9, "maxiter": 160})
        for start in starts
    ]
    best = min((solution for solution in solutions if solution.success), key=lambda solution: solution.fun, default=None)
    if best is None:
        raise RuntimeError(f"all fits failed for {mode} at {fixed}")
    base[slots] = best.x
    if not tolerance:
        base[8] = base[7]
    return base, float(best.fun)


def evaluate(sample, truth, mode, donor, invert):
    best, minimum = fit(sample, donor, mode)
    tested = (0., truth) if truth else (0.,)
    for value in tested:
        constrained, cost = fit(sample, donor, mode, fixed=value, seed=best)
        if cost < minimum - 1e-6:
            best, minimum = fit(sample, donor, mode, seed=constrained)

    def ratio(value):
        _, profile = fit(sample, donor, mode, fixed=value, seed=best)
        change = 2 * (profile - minimum)
        if change < -.003:
            raise RuntimeError(f"better constrained minimum found for {mode}: {change}")
        return max(0., change)

    estimate = best[0] * SCALES[0]
    discovery = ratio(0.) if estimate > 1e-5 else 0.
    at_truth = ratio(truth) if estimate < truth else 0.
    upper = np.nan
    if invert:
        high = max(80., estimate + 60)
        while ratio(high) < CUTOFF:
            high *= 1.5
        upper = brentq(lambda value: ratio(value) - CUTOFF, estimate, high, xtol=.01)
        assert (upper >= truth) == (at_truth <= CUTOFF)
    return estimate, discovery, at_truth, upper, best[7], best[8]


def replay():
    rng = np.random.default_rng(SEED)
    results = {}
    for label, exposure, control_truth in (("matched_sparse", .25, 1.1), ("shifted_rich", 6., 1.7)):
        results[label] = {}
        for truth in (0., 24., 65.):
            records = {mode: [] for mode in ("plugin", "shared", "bounded")}
            for index, sample in enumerate(samples(rng, control_truth, truth, exposure)):
                donor, _ = isolated_fit(sample.isolated, exposure)
                for mode, rows in records.items():
                    rows.append(evaluate(sample, truth, mode, donor, invert=index < LIMIT_REPEATS))
            results[label][str(truth)] = {}
            for mode, rows in records.items():
                values = np.asarray(rows)
                results[label][str(truth)][mode] = {
                    "mean_weak_yield": float(values[:, 0].mean()),
                    "q0_above_nominal_cutoff": int((values[:, 1] > CUTOFF).sum()),
                    "nominal_upper_contains_truth": int((values[:, 2] <= CUTOFF).sum()),
                    "median_upper_first_48": float(np.nanmedian(values[:, 3])),
                    "median_control_and_target_loss_keV": np.median(values[:, 4:], axis=0).tolist(),
                }
    return results


def verify():
    for loss in (.35, 1.1, 2.6, 4.5):
        mass, derivative = bin_tail(CONTROL_EDGES, .8, loss)
        assert np.allclose(mass, isolated_shape(loss)[:, 1], atol=2e-13)
        plus = bin_tail(CONTROL_EDGES, .8, loss + 1e-5)[0]
        minus = bin_tail(CONTROL_EDGES, .8, loss - 1e-5)[0]
        assert np.allclose(derivative, (plus - minus) / 2e-5, atol=2e-10)


def empirical_controls():
    import ROOT as pyroot

    from replay_li_course_gain_alignment import SPECTRUM

    inputs = course()["line_fits"]
    with pyroot.TFile.Open(str(SPECTRUM)) as stream:
        histogram = stream.Get("h0")
        outputs = {}
        for energy, low, high, expected in (
            ("244.6974", 1179, 1213, 2908896), ("778.9045", 3420, 3464, 1857785),
        ):
            counts = int(histogram.Integral(low, high))
            assert counts == expected
            outputs[energy] = {"root_bin_first_last": [low, high], "gross_counts": counts, **inputs[energy]}
    return outputs


def main():
    parser = argparse.ArgumentParser(description="Profile an isolated HPGe control and weak-peak search jointly.")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    verify()
    result = {"empirical_control_fits": empirical_controls(), "seed": SEED, "trials_per_point": REPEATS,
              "max_transfer_difference_keV": MAX_TRANSFER, "simulation": replay()}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(args.output)


if __name__ == "__main__":
    main()

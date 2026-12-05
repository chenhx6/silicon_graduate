import argparse
import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.special import xlogy
from scipy.stats import chi2

from replay_li_course_decay_block_holdout import centers, checked_bytes, read_histogram
from replay_li_course_event_resampling import ROOT


COURSE = ROOT / "raw/papers/gpt/query/20261202-experimental-data-analysis-course/chapt5/fitting_LS_LH.html"
COURSE_HASH = "8148c570438c5a315b826f72e63b0b088f18447891a584fd1156b1e44fc826e1"
OUTPUT = ROOT / "tmp/20261205-li-course-sparse-auxiliaries/results.json"
SEED = 2026120537
TRAIN = 320
VALIDATE = 480
TIME = np.array([0, 0.5, 1, 1.8, 3, 5, 8, 12, 18])
LIVE = np.array([[1, 1, 0.88, 1, 0.9, 0.68, 0.48, 0.35], [1, 0.75, 0.8, 0.6, 0.65, 0.58, 0.28, 0.18]])
TAG = np.array([0.035, 0.50, 0.08])
TAG_COLUMNS = np.column_stack((1 - TAG, TAG))
TRUE = np.array([3.9, 38., 25., 8., 16., 0.24])
CONTAM_T = 0.95
CONTAM_SPACE = np.array([0.45, 0.55])
BG_SHAPE = LIVE * (np.diff(TIME) / TIME[-1])
TAU_WEAK = np.array([0.13, 0.10])
TAU_STRONG = np.array([1.3, 1.0])
N_WEAK, N_STRONG = 5, 50
CAP = 18
SCALE = np.array([4., 40., 25., 10., 15., 1.])
BOUNDS = ((0.4, CAP), (0, 300), (0, 300), (1e-10, 300), (1e-10, 300), (1e-9, 1 - 1e-9))
MODES = ("fixed_auxiliaries", "joint_weak", "joint_weak_untagged", "joint_strong")


def course():
    lines = checked_bytes(COURSE, COURSE_HASH).decode("utf-8").splitlines()
    original, first = read_histogram(lines[7956], "f")
    _, second = read_histogram(lines[8045], "f")
    assert np.array_equal(first, second)
    counts = first[1:-1]
    axis = centers(original, "fXaxis")
    assert np.array_equal(axis, np.arange(10) + 0.5)
    edges = np.array([0, 1, 4, 5, 10])
    rebinned = np.array([counts[low:high].sum() for low, high in zip(edges[:-1], edges[1:], strict=True)])
    exposure = np.diff(edges)
    assert np.array_equal(rebinned, [0, 2, 2, 2])

    def measure(observed, duration):
        rate = observed.sum() / duration.sum()
        mean = rate * duration
        return {
            "counts": observed.tolist(), "exposure": duration.tolist(),
            "rate": float(rate), "deviance": float(2 * np.sum(mean - observed + xlogy(observed, observed / mean))),
        }

    return {
        "original": measure(counts, np.ones_like(counts)),
        "rebinned": measure(rebinned, exposure),
        "rebinned_edges": edges.tolist(),
        "rate_if_all_rebinned_exposures_misreported_as_unit": float(rebinned.mean()),
    }


def shape(half_life):
    inverse_mean = np.log(2) / half_life
    survival = np.exp(-inverse_mean * TIME)
    return -np.diff(survival), -np.diff(TIME * survival) * inverse_mean / half_life


CONTAM_SHAPE = CONTAM_SPACE[:, None] * LIVE * shape(CONTAM_T)[0]


def predict(params):
    half_life, signal, contaminant, b_same, b_edge, fraction = params
    time, derivative = shape(half_life)
    migration = np.array([1 - fraction, fraction])[:, None]
    signal_shape = LIVE * time * migration
    target = signal_shape[..., None] * TAG_COLUMNS[0]
    near = CONTAM_SHAPE[..., None] * TAG_COLUMNS[1]
    background = BG_SHAPE[..., None] * TAG_COLUMNS[2]
    mean = signal * target + contaminant * near + np.array([b_same, b_edge])[:, None, None] * background
    jacobian = np.array([
        signal * (LIVE * derivative * migration)[..., None] * TAG_COLUMNS[0],
        target, near,
        background * np.array([1, 0])[:, None, None],
        background * np.array([0, 1])[:, None, None],
        signal * (LIVE * time * np.array([-1, 1])[:, None])[..., None] * TAG_COLUMNS[0],
    ])
    return mean, jacobian


@dataclass
class Data:
    search: np.ndarray
    off: np.ndarray
    tau: np.ndarray
    edge_count: int
    calibration_size: int


def objective(params, data, include_auxiliaries, use_tag):
    mean, jacobian = predict(params)
    counts = data.search
    if not use_tag:
        mean, jacobian, counts = mean.sum(axis=-1), jacobian.sum(axis=-1), counts.sum(axis=-1)
    mean = mean + 1e-12
    nll = np.sum(mean - xlogy(counts, mean))
    gradient = jacobian.reshape(len(params), -1) @ (1 - counts / mean).ravel()
    if include_auxiliaries:
        background = params[3:5]
        p_edge = params[5]
        auxiliary_mean = data.tau * background
        successes = data.edge_count
        failures = data.calibration_size - successes
        nll += np.sum(auxiliary_mean - xlogy(data.off, auxiliary_mean))
        nll -= xlogy(successes, p_edge) + xlogy(failures, 1 - p_edge)
        gradient[3:5] += data.tau - data.off / background
        gradient[5] += failures / (1 - p_edge) - successes / p_edge
    return float(nll), gradient


def verify_gradient():
    model, _ = predict(TRUE)
    sample = Data(np.floor(model) + 1, np.array([1, 3]), TAU_WEAK, 1, 5)
    steps = np.eye(len(TRUE)) * 1e-5
    for use_tag in (True, False):
        actual = objective(TRUE, sample, True, use_tag)[1]
        expected = np.array([
            (objective(TRUE + step, sample, True, use_tag)[0] - objective(TRUE - step, sample, True, use_tag)[0]) / 2e-5
            for step in steps
        ])
        assert np.allclose(actual, expected, atol=1e-6)


def estimate(data, mode, at_half_life=None, optimum=None):
    joint = mode != "fixed_auxiliaries"
    use_tag = mode != "joint_weak_untagged"
    fixed = {} if joint else {3: data.off[0] / data.tau[0], 4: data.off[1] / data.tau[1],
                              5: data.edge_count / data.calibration_size}
    if at_half_life is not None:
        fixed[0] = at_half_life
    free = np.array([index for index in range(len(TRUE)) if index not in fixed])
    bounds = [(BOUNDS[index][0] / SCALE[index], BOUNDS[index][1] / SCALE[index]) for index in free]
    initial = np.array([3.5, 30., 18., *np.maximum(data.off / data.tau, 0.7),
                        np.clip(data.edge_count / data.calibration_size, 0.05, 0.95)])
    if optimum is not None:
        initial = optimum.copy()
    for index, value in fixed.items():
        initial[index] = value

    def scaled(value):
        parameters = initial.copy()
        parameters[free] = value * SCALE[free]
        nll, grad = objective(parameters, data, joint, use_tag)
        return nll, grad[free] * SCALE[free]

    starts = [initial[free] / SCALE[free]]
    second = initial.copy()
    if at_half_life is None:
        second[0], second[1], second[2] = 9.0, 45.0, 8.0
    else:
        second[1], second[2] = 20.0, 25.0
    if joint:
        second[5] = 0.35
    starts.append(second[free] / SCALE[free])
    fits = [minimize(scaled, guess, jac=True, method="L-BFGS-B", bounds=bounds,
                     options={"ftol": 2e-11, "gtol": 1e-7}) for guess in starts]
    valid = [fit for fit in fits if fit.success]
    if not valid:
        raise RuntimeError(f"likelihood optimization failed for {mode}")
    best = min(valid, key=lambda fit: fit.fun)
    parameters = initial.copy()
    parameters[free] = best.x * SCALE[free]
    return parameters, float(best.fun)


def observations(rng):
    expected, _ = predict(TRUE)
    prompt = rng.poisson(expected)
    off = rng.poisson(TAU_WEAK * TRUE[3:5])
    extra = rng.poisson((TAU_STRONG - TAU_WEAK) * TRUE[3:5])
    migrated = int(rng.binomial(N_WEAK, TRUE[5]))
    extra_migrated = int(rng.binomial(N_STRONG - N_WEAK, TRUE[5]))
    return (Data(prompt, off, TAU_WEAK, migrated, N_WEAK),
            Data(prompt, off + extra, TAU_STRONG, migrated + extra_migrated, N_STRONG))


def trials(rng, total):
    rows = {mode: [] for mode in MODES}
    flags = []
    example = None
    for _ in range(total):
        weak, strong = observations(rng)
        flags.append([weak.edge_count == 0, bool((weak.off == 0).any())])
        if all(flags[-1]) and example is None:
            example = weak
        for mode in MODES:
            data = strong if mode == "joint_strong" else weak
            best, unconstrained = estimate(data, mode)
            at_truth, constrained = estimate(data, mode, at_half_life=TRUE[0], optimum=best)
            if constrained < unconstrained - 1e-5:
                best, unconstrained = estimate(data, mode, optimum=at_truth)
            statistic = 2 * (constrained - unconstrained)
            assert statistic > -1e-5, (mode, statistic, best, at_truth)
            rows[mode].append([*best, max(statistic, 0)])
    return {mode: np.asarray(entries) for mode, entries in rows.items()}, np.asarray(flags), example


def report(training, validation, flags):
    nominal = chi2.ppf(0.90, 1)
    result = {}
    for mode in MODES:
        cutoff = np.quantile(training[mode][:, -1], 0.90, method="higher")
        array = validation[mode]
        lr = array[:, -1]
        result[mode] = {
            "median_fitted_half_life_signal_contaminant_bg_same_bg_edge_migration": np.median(array[:, :-1], axis=0).tolist(),
            "half_life_q16_q50_q84_s": np.quantile(array[:, 0], [0.16, 0.50, 0.84]).tolist(),
            "half_life_at_search_cap": int(np.isclose(array[:, 0], CAP).sum()),
            "training_90_percent_pointwise_lr_cutoff": float(cutoff),
            "validation_nominal_coverage_at_injection": float(np.mean(lr <= nominal)),
            "validation_calibrated_coverage_at_injection": float(np.mean(lr <= cutoff)),
            "nominal_coverage_when_zero_migrations": float(np.mean(lr[flags[:, 0]] <= nominal)),
            "nominal_coverage_when_any_weak_off_zero": float(np.mean(lr[flags[:, 1]] <= nominal)),
        }
    return result


def example_profile(data):
    grid = np.unique(np.r_[np.linspace(0.4, CAP, 89), TRUE[0]])
    result = {}
    for mode in MODES[:3]:
        best, baseline = estimate(data, mode)
        fits = []
        for value in grid:
            fits.append(estimate(data, mode, at_half_life=value, optimum=best))
        grid_best, grid_nll = min(fits, key=lambda item: item[1])
        if grid_nll < baseline - 1e-5:
            best, baseline = estimate(data, mode, optimum=grid_best)
        profile = [max(2 * (nll - baseline), 0) for _, nll in fits]
        result[mode] = {"fit": best.tolist(), "twice_log_likelihood_loss": profile}
    return {"data": {"search": data.search.tolist(), "off": data.off.tolist(), "edge": data.edge_count},
            "half_life_grid_s": grid.tolist(), "profiles": result}


def main():
    parser = argparse.ArgumentParser(description="Replay sparse side and spatial calibration in a joint lifetime likelihood.")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    verify_gradient()
    empirical = course()
    rng = np.random.default_rng(SEED)
    training, _, _ = trials(rng, TRAIN)
    validation, flags, example = trials(rng, VALIDATE)
    result = {
        "course": empirical, "seed": SEED, "training_replicates": TRAIN, "validation_replicates": VALIDATE,
        "input_half_life_signal_contaminant_bg_same_bg_edge_migration": TRUE.tolist(),
        "nominal_cutoff": float(chi2.ppf(0.90, 1)),
        "validation_count_with_zero_migrations_and_any_weak_off_zero_separately": flags.sum(axis=0).tolist(),
        "validation_count_with_both": int(flags.all(axis=1).sum()),
        "replay": report(training, validation, flags),
        "example": example_profile(example),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(args.output)


if __name__ == "__main__":
    main()

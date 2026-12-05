import argparse
import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.special import expit, logit, xlogy
from scipy.stats import betabinom, nbinom

from replay_li_course_decay_block_holdout import COURSE, COURSE_HASH, centers, checked_bytes, read_histogram
from replay_li_course_event_resampling import ROOT


OUTPUT = ROOT / "tmp/20261205-li-course-partial-pooling/results.json"
SEED = 2026120541
TRAIN_RUNS = 144
CALIBRATION_RUNS = 144
HOLDOUT_RUNS = 256
TIER = np.array([0, 0, 0, 1, 1, 1])
DRIFT_PIXELS = np.array([False, True, False, False, True, False])
RATE_MEANS = np.array([0.56, 1.35])[TIER]
MIGRATION_MEANS = np.array([0.13, 0.25])[TIER]
TIME = np.array([0, 0.8, 1.7, 3.1, 5.5, 8.5, 12.5, 18.])
LIVE = np.array([[1, 1, 0.9, 0.9, 0.78, 0.70, 0.55], [1, .8, .7, .74, .62, .49, .35]])
BACKGROUND = np.array([0.38, 0.78])[:, None] * LIVE * np.diff(TIME)
RELATIVE_YIELD = np.array([1.0, 0.95, 0.9, 0.92, 1.1, 1.0])
HALF_LIFE = 3.9
YIELD = 17.0
MONITOR_EXPOSURE = 12.0
MONITOR_TRIALS = 28
AUDIT_EXPOSURE = 8.0
AUDIT_TRIALS = 24


def course():
    lines = checked_bytes(COURSE, COURSE_HASH).decode("utf-8").splitlines()
    snapshot, values = read_histogram(lines[9245], "hEvsTall")
    time = centers(snapshot, "fXaxis")
    energy = centers(snapshot, "fYaxis")
    values = values.reshape(len(energy) + 2, len(time) + 2)[1:-1, 1:-1]
    time_windows = [(-9000, -6000), (-6000, -3000), (10000, 13000), (15000, 18000)]
    energy_windows = [(6910, 6980), (7000, 7030), (7050, 7090)]
    counts = []
    for e_low, e_high in energy_windows:
        e_mask = (e_low <= energy) & (energy < e_high)
        counts.append([
            int(values[np.ix_(e_mask, (low <= time) & (time < high))].sum()) for low, high in time_windows
        ])
    return {"time_windows_ms": time_windows, "energy_windows_keV": energy_windows, "counts": counts}


@dataclass
class Runs:
    rate: np.ndarray
    migration: np.ndarray
    local_count: np.ndarray
    local_exposure: np.ndarray
    local_moves: np.ndarray
    local_trials: np.ndarray
    monitor_count: np.ndarray
    monitor_moves: np.ndarray
    audit_count: np.ndarray
    audit_moves: np.ndarray
    physics: np.ndarray


def physics_mean(rate, migration, half_life, signal_yield):
    spatial = np.stack((1 - migration, migration), axis=-1)
    delay_bins = -np.diff(np.exp(-np.log(2) * TIME / half_life))
    yields = signal_yield * RELATIVE_YIELD
    return (spatial[..., None] * yields[None, :, None, None] * LIVE * delay_bins
            + rate[..., None, None] * BACKGROUND)


def make_runs(rng, total, drift=False):
    shape = (total, len(TIER))
    shared_rate = rng.lognormal(-0.5 * 0.18**2, 0.18, size=(total, 1))
    shared_log_odds = rng.normal(0, 0.19, size=(total, 1))
    rate = rng.gamma(12.0, RATE_MEANS / 12.0, size=shape) * shared_rate
    migration = expit(logit(rng.beta(46 * MIGRATION_MEANS, 46 * (1 - MIGRATION_MEANS), size=shape)) + shared_log_odds)
    if drift:
        rate[:, DRIFT_PIXELS] *= np.array([3.2, 0.35])
        migration[:, DRIFT_PIXELS] = expit(logit(migration[:, DRIFT_PIXELS]) + np.log([4, 0.18]))
    exposure = rng.uniform(1.1, 3.1, size=shape)
    trials = rng.integers(3, 8, size=shape)
    return Runs(
        rate, migration, rng.poisson(exposure * rate), exposure, rng.binomial(trials, migration), trials,
        rng.poisson(MONITOR_EXPOSURE * rate), rng.binomial(MONITOR_TRIALS, migration),
        rng.poisson(AUDIT_EXPOSURE * rate), rng.binomial(AUDIT_TRIALS, migration),
        rng.poisson(physics_mean(rate, migration, HALF_LIFE, YIELD)),
    )


@dataclass
class Posterior:
    shape: np.ndarray
    rate: np.ndarray
    alpha: np.ndarray
    beta: np.ndarray

    def update(self, count, exposure, moves, trials):
        return Posterior(self.shape + count, self.rate + exposure, self.alpha + moves, self.beta + trials - moves)


def fit_population(training):
    gamma = []
    beta = []
    for group in np.unique(TIER):
        choice = TIER == group
        count, exposure = training.local_count[:, choice], training.local_exposure[:, choice]
        moves, trials = training.local_moves[:, choice], training.local_trials[:, choice]

        def rate_nll(params):
            shape, mean = np.exp(params)
            return -nbinom.logpmf(count, shape, shape / (shape + exposure * mean)).sum()

        def migration_nll(params):
            concentration, mean = np.exp(params[0]), expit(params[1])
            return -betabinom.logpmf(moves, trials, concentration * mean, concentration * (1 - mean)).sum()

        rate_fit = minimize(rate_nll, np.log([8, count.sum() / exposure.sum()]), method="L-BFGS-B",
                            bounds=[(-2, 7), (-5, 3)])
        migration_fit = minimize(migration_nll, [np.log(24), logit(moves.sum() / trials.sum())], method="L-BFGS-B",
                                 bounds=[(-2, 7), (-7, 7)])
        if not rate_fit.success or not migration_fit.success:
            raise RuntimeError("population fit failed")
        shape, mean = np.exp(rate_fit.x)
        concentration, probability = np.exp(migration_fit.x[0]), expit(migration_fit.x[1])
        gamma.append([shape, shape / mean])
        beta.append([concentration * probability, concentration * (1 - probability)])
    gamma, beta = np.asarray(gamma)[TIER], np.asarray(beta)[TIER]
    return Posterior(gamma[:, 0], gamma[:, 1], beta[:, 0], beta[:, 1])


def update_local(prior, data):
    return prior.update(data.local_count, data.local_exposure, data.local_moves, data.local_trials)


def update_monitor(post, data):
    return post.update(data.monitor_count, MONITOR_EXPOSURE, data.monitor_moves, MONITOR_TRIALS)


def monitor_scores(post, data):
    probability = post.rate / (post.rate + MONITOR_EXPOSURE)
    rate_low = nbinom.cdf(data.monitor_count, post.shape, probability)
    rate_high = nbinom.sf(data.monitor_count - 1, post.shape, probability)
    migration_low = betabinom.cdf(data.monitor_moves, MONITOR_TRIALS, post.alpha, post.beta)
    migration_high = betabinom.sf(data.monitor_moves - 1, MONITOR_TRIALS, post.alpha, post.beta)
    return np.minimum(1, 2 * np.minimum.reduce([rate_low, rate_high, migration_low, migration_high]))


def choose_posterior(flags, partial, fallback):
    return Posterior(
        np.where(flags, fallback.shape, partial.shape),
        np.where(flags, fallback.rate, partial.rate),
        np.where(flags, fallback.alpha, partial.alpha),
        np.where(flags, fallback.beta, partial.beta),
    )


def fit_physics(data, rate, migration, pixels):
    observed = data.physics[:, pixels]

    def objective(params):
        half_life, signal_yield = params
        expect = physics_mean(rate, migration, half_life, signal_yield)[:, pixels] + 1e-12
        return float(np.sum(expect - xlogy(observed, expect)))

    fits = [
        minimize(objective, start, method="L-BFGS-B", bounds=((0.4, 20), (0, 80)))
        for start in ([2.5, 15], [7, 21])
    ]
    valid = [fit for fit in fits if fit.success]
    if not valid:
        raise RuntimeError("physics fit failed")
    return min(valid, key=lambda fit: fit.fun).x.tolist()


def audit(data, post, pixels):
    rate = post.shape / post.rate
    migration = post.alpha / (post.alpha + post.beta)
    probability = post.rate / (post.rate + AUDIT_EXPOSURE)
    assert np.allclose(nbinom.mean(post.shape, probability), AUDIT_EXPOSURE * rate)
    assert np.allclose(betabinom.mean(AUDIT_TRIALS, post.alpha, post.beta), AUDIT_TRIALS * migration)
    audit_count_log = nbinom.logpmf(data.audit_count, post.shape, probability)
    audit_moves_log = betabinom.logpmf(data.audit_moves, AUDIT_TRIALS, post.alpha, post.beta)
    rate_bounds = [nbinom.ppf(q, post.shape, probability) for q in (0.05, 0.95)]
    migration_bounds = [betabinom.ppf(q, AUDIT_TRIALS, post.alpha, post.beta) for q in (0.05, 0.95)]
    count_covered = (rate_bounds[0] <= data.audit_count) & (data.audit_count <= rate_bounds[1])
    moves_covered = (migration_bounds[0] <= data.audit_moves) & (data.audit_moves <= migration_bounds[1])
    residual_count = data.audit_count - AUDIT_EXPOSURE * rate
    residual_moves = data.audit_moves - AUDIT_TRIALS * migration
    return {
        "mean_audit_count_log_score": float(audit_count_log[:, pixels].mean()),
        "mean_audit_migration_log_score": float(audit_moves_log[:, pixels].mean()),
        "count_interval_fraction": float(count_covered[:, pixels].mean()),
        "migration_interval_fraction": float(moves_covered[:, pixels].mean()),
        "signed_audit_count_residual_by_pixel": residual_count.mean(axis=0).tolist(),
        "signed_audit_migration_residual_by_pixel": residual_moves.mean(axis=0).tolist(),
        "sum_absolute_pixel_mean_count_residual": float(np.abs(residual_count.mean(axis=0)).sum()),
        "half_life_and_yield_all_pixels": fit_physics(data, rate, migration, slice(None)),
        "half_life_and_yield_selected_pixels": fit_physics(data, rate, migration, pixels),
    }


def holdout(runs, complete, prior, cutoff, drift):
    zeros = np.zeros_like(runs.rate)
    local = update_local(Posterior(zeros + 0.5, zeros, zeros + 0.5, zeros + 0.5), runs)
    partial = update_local(prior, runs)
    flags = monitor_scores(partial, runs) < cutoff
    partial_monitor = update_monitor(partial, runs)
    local_monitor = update_monitor(local, runs)
    models = {
        "complete": complete,
        "local": local,
        "partial": partial,
        "local_with_monitor": local_monitor,
        "partial_with_monitor": partial_monitor,
        "gated_with_monitor": choose_posterior(flags, partial_monitor, local_monitor),
    }
    pixels = DRIFT_PIXELS if drift else slice(None)
    return {
        "run_alarm_fraction": float(flags.any(axis=1).mean()),
        "alarm_fraction_by_pixel": flags.mean(axis=0).tolist(),
        "oracular_half_life_and_yield_selected_pixels": fit_physics(runs, runs.rate, runs.migration, pixels),
        "methods": {name: audit(runs, post, pixels) for name, post in models.items()},
    }


def main():
    parser = argparse.ArgumentParser(description="Replay partial pooling of run/pixel auxiliary rates and migration.")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    empirical = course()
    rng = np.random.default_rng(SEED)
    training = make_runs(rng, TRAIN_RUNS)
    calibration = make_runs(rng, CALIBRATION_RUNS)
    prior = fit_population(training)
    stable = make_runs(rng, HOLDOUT_RUNS)
    shift = make_runs(rng, HOLDOUT_RUNS, True)

    def counts_by_tier(array):
        return np.asarray([array[:, TIER == group].sum() for group in np.unique(TIER)])[TIER]

    complete = Posterior(
        0.5 + counts_by_tier(training.local_count), counts_by_tier(training.local_exposure),
        0.5 + counts_by_tier(training.local_moves), 0.5 + counts_by_tier(training.local_trials - training.local_moves),
    )
    scores = monitor_scores(update_local(prior, calibration), calibration).min(axis=1)
    rank = int(np.floor(0.05 * (CALIBRATION_RUNS + 1)))
    cutoff = float(np.sort(scores)[rank - 1])
    assert 0 < cutoff < 1
    result = {
        "course": empirical, "seed": SEED, "training_runs": TRAIN_RUNS, "monitor_calibration_runs": CALIBRATION_RUNS,
        "holdout_runs_per_condition": HOLDOUT_RUNS, "tier": TIER.tolist(),
        "monitor_exposure": MONITOR_EXPOSURE, "monitor_trials": MONITOR_TRIALS,
        "audit_exposure": AUDIT_EXPOSURE, "audit_trials": AUDIT_TRIALS,
        "shifted_pixels_zero_based": np.flatnonzero(DRIFT_PIXELS).tolist(), "true_half_life_s": HALF_LIFE, "true_yield": YIELD,
        "population_shape_rate_alpha_beta_by_pixel": [values.tolist() for values in (prior.shape, prior.rate, prior.alpha, prior.beta)],
        "frozen_monitor_threshold": cutoff, "monitor_calibration_run_alarm_fraction": float((scores < cutoff).mean()),
        "stable": holdout(stable, complete, prior, cutoff, False),
        "localized_drift": holdout(shift, complete, prior, cutoff, True),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(args.output)


if __name__ == "__main__":
    main()

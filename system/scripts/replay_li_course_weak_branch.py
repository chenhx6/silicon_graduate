import argparse
import hashlib
import json
from math import comb
from pathlib import Path

import numpy as np
import pymupdf
from scipy.stats import chi2, norm, poisson


ROOT = Path(__file__).resolve().parents[2]
ARCHIVE = ROOT / "raw/papers/gpt/query/20261107-a100-octupole-lifetimes"
THIN = ARCHIVE / "arxiv-2306.07670v1.pdf"
THICK = ARCHIVE / "arxiv-2411.10976v1.pdf"
JENSEN = ROOT / "raw/papers/gpt/query/20261121-lu163-lifetime-inputs/jensen-2002-lu163-extended-spectroscopy.pdf"
GORGEN = ROOT / "raw/papers/gpt/query/20261107-continuation-G23/gorgen-2004-163lu-quadrupole-moments-prc.pdf"
HASHES = {
    THIN: "100429e395e521e28039fb46170aabc5d481c623c43537f7ced7642f1e14a60c",
    THICK: "3370f77e28fa053f1ab2829588602a4fe9d6cb1ea5ccdf6350d82bd52624e8d5",
    JENSEN: "1e10b698f63dbcd3d437ccb6fcef5c516049fcc0075c02cd61a3f6396df32fb9",
    GORGEN: "5dbf88f286183ac22cd762e4f22a69e778d64f59e78f4cbc7533c85589ed992e",
}
DEFAULT_OUTPUT = ROOT / "tmp/20261204-li-course-weak-branch/results.json"
E2_RATE = 1.2252e9
E1_OVER_E2_FACTOR = 1.3e6


def plotted_spectra(page):
    paths = {path["seqno"]: path for path in page.get_drawings()}
    panels = [
        (244.8, 1035.7, 200, (12, 16), (28, 32, 500, 1500), [3, 4, 5]),
        (244.8, 1003.5, 200, (165, 169), (178, 180, 500, 1000), [156, 157, 158]),
        (550.5, 1111.5, 525, (79, 83), (93, 97, 500, 1500), [69, 70, 71, 72]),
        (550.5, 1000.5, 525, (136, 140), (149, 151, 1000, 2000), [128, 129]),
    ]
    results = []
    for energy, gate, anchor, x_ticks, y_ticks, spectra in panels:
        left, right = (paths[index]["rect"].x0 for index in x_ticks)
        lower_tick, upper_tick, lower_count, upper_count = y_ticks
        lower_y, upper_y = (paths[index]["rect"].y0 for index in [lower_tick, upper_tick])
        x_scale = 50 / (right - left)
        y_scale = (upper_count - lower_count) / (lower_y - upper_y)
        bins = []
        for index in spectra:
            for segment in paths[index]["items"]:
                assert segment[0] == "l"
                _, start, end = segment
                width = (end.x - start.x) * x_scale
                if start.y != end.y or width < 0.4:
                    continue
                copies = round(width / 0.5)
                assert abs(width / copies - 0.5) < 0.04
                centers = start.x + (np.arange(copies) + 0.5) / copies * (end.x - start.x)
                points = anchor + (centers - left) * x_scale
                height = lower_count + (lower_y - start.y) * y_scale
                bins.extend(zip(points, np.full(copies, height)))
        grid = np.array(sorted(bins))
        bins_near_peak = grid[abs(grid[:, 0] - energy) <= 2.0]
        assert np.allclose(np.diff(bins_near_peak[:, 0]), 0.5, atol=0.04)
        windows = {}
        for half_width in [1.0, 2.0]:
            selected = grid[abs(grid[:, 0] - energy) <= half_width]
            assert len(selected) == 4 * half_width
            windows[str(half_width)] = {
                "bins": len(selected),
                "plotted_counts": float(selected[:, 1].sum()),
                "raw_count_weighted_centroid_keV": float(np.average(selected[:, 0], weights=selected[:, 1])),
            }
        results.append({
            "transition_keV": energy,
            "gate_keV": gate,
            "centers_keV_and_plotted_counts": grid.tolist(),
            "windows": windows,
        })
    return results


def cg_e2_squared(spin, projection):
    return (
        3 * (spin + projection) * (spin + projection - 1) * (spin - projection) * (spin - projection - 1)
        / (2 * spin * (spin - 1) * (2 * spin - 1) * (2 * spin + 1))
    )


def quad_moment(spin, be2):
    return np.sqrt(16 * np.pi / 5 * be2 / cg_e2_squared(spin, 0)) / 100


def table_bridge():
    rows = [
        ("14+", 550.5, 795.3, 3.93, 1.04, 1.02, 0.09, 2418, 1.4),
        ("16+", 515.3, 1000.5, 1.72, 0.41, 0.32, 0.03, 2465, 2.4),
        ("18+", 623.3, 1111.4, 5.17, 1.56, 0.17, 0.01, 2672, 7.7),
        ("13-", 244.8, 931.9, 0.27, 0.05, 0.40, 0.03, 1967, 2.0),
        ("15-", 485.2, 1035.7, 1.04, 0.23, 0.31, 0.02, 2139, 2.7),
        ("17-", 488.2, 1003.5, 3.03, 0.98, 0.29, 0.02, 2672, 4.4),
    ]
    results = []
    for state, e1_kev, e2_kev, ratio_pct, ratio_sd_pct, tau, tau_sd, be2_print, be1_print in rows:
        spin = int(state[:-1])
        e1_factor = E2_RATE * E1_OVER_E2_FACTOR * (e1_kev / 1000) ** 3
        e2_factor = E2_RATE * (e2_kev / 1000) ** 5
        ratio, ratio_sd = ratio_pct / 100, ratio_sd_pct / 100
        rate = 1e12 / tau
        reference_rate = rate / (1 + ratio)
        be2 = reference_rate / e2_factor
        be1 = ratio * reference_rate / e1_factor
        qt = quad_moment(spin, be2)
        assert np.isclose(be2 * e2_factor + be1 * e1_factor, rate)
        assert np.isclose(be1 / be2, ratio * e2_factor / e1_factor)
        printed_e2_partial = be2_print * e2_factor / rate
        printed_e1_partial = be1_print * 1e-4 * e1_factor / rate
        results.append({
            "state": state,
            "E1_keV": e1_kev,
            "E2_keV": e2_kev,
            "mean_lifetime_ps": tau,
            "thin_photon_ratio_percent": ratio_pct,
            "thick_table_implied_photon_ratio_percent": 100 * printed_e1_partial / printed_e2_partial,
            "conditional_two_branch_BE1_times_1e4": be1 * 1e4,
            "conditional_two_branch_BE1_sd_times_1e4": be1 * 1e4 * np.hypot(tau_sd / tau, ratio_sd / (ratio * (1 + ratio))),
            "conditional_two_branch_BE2": be2,
            "conditional_two_branch_BE2_sd": be2 * np.hypot(tau_sd / tau, ratio_sd / (1 + ratio)),
            "conditional_two_branch_Qt_K0_eb": qt,
            "conditional_two_branch_Qt_sd_eb": qt / 2 * np.hypot(tau_sd / tau, ratio_sd / (1 + ratio)),
            "thick_printed_BE1_times_1e4": be1_print,
            "thick_printed_BE2": be2_print,
            "thick_printed_two_channel_radiative_closure": printed_e1_partial + printed_e2_partial,
        })
    return results


def lu163_crosscheck():
    intensity_ratio = 34 / 140
    e2_fraction = 3.10**2 / (1 + 3.10**2)
    rate_in = 1e12 / 0.215 / (1 + intensity_ratio)
    rate_out = intensity_ratio * rate_in
    be2_in = rate_in / (E2_RATE * 0.6546**5) / 1e4
    be2_out = e2_fraction * rate_out / (E2_RATE * 0.6589**5) / 1e4
    bm1_out = (1 - e2_fraction) * rate_out / (1.7584e13 * 0.6589**3)
    assert np.isclose(be2_out / be2_in, intensity_ratio * e2_fraction * (654.6 / 658.9)**5)
    spin, twice_aligned_spin = 47 / 2, 13
    effective_cg = sum(
        comb(twice_aligned_spin, index) / 2**twice_aligned_spin
        * cg_e2_squared(spin, index - twice_aligned_spin / 2)
        for index in range(twice_aligned_spin + 1)
    )
    return {
        "tsd2_47over2_in_BE2_e2b2": be2_in,
        "tsd2_47over2_out_BE2_e2b2": be2_out,
        "tsd2_47over2_out_BM1_muN2": bm1_out,
        "tsd2_47over2_out_over_in_BE2": be2_out / be2_in,
        "tsd2_47over2_effective_CG_squared": effective_cg,
        "tsd2_47over2_Qt_using_aligned_wavefunction_eb": np.sqrt(16 * np.pi / 5 * be2_in / effective_cg),
        "tsd3_45over2_pure_E2_conversion_of_rounded_photon_limit": 0.16 * (626.8 / 476)**5,
        "tsd3_45over2_published_relative_BE2_limit": 0.67,
    }


def exact_ratio_bound(on, off, reference, off_exposure, response, error_rate=0.10):
    tail = error_rate / 3
    upper_on = chi2.isf(tail, 2 * (on + 1)) / 2
    lower_off = chi2.ppf(tail, 2 * np.maximum(off, 1)) / 2
    lower_ref = chi2.ppf(tail, 2 * np.maximum(reference, 1)) / 2
    signal_upper = np.maximum(0, upper_on - np.where(off > 0, lower_off, 0) / off_exposure)
    return np.where(reference > 0, signal_upper / (response * lower_ref), np.inf)


def shortcut_bound(on, off, reference, off_exposure, response):
    signal_upper = np.maximum(0, on - off / off_exposure) + norm.isf(0.1) * np.sqrt(
        on + off / off_exposure**2
    )
    return np.where(reference > 0, signal_upper / (response * np.maximum(reference, 1)), np.inf)


def poisson_support(mean, tail=1e-11):
    low, high = int(poisson.ppf(tail, mean)), int(poisson.isf(tail, mean))
    support = np.arange(low, high + 1)
    return support, poisson.pmf(support, mean)


def upper_limit_control():
    off_exposure, response, reference_mean, background = 4, 1.20 * 1.58, 3000, 6
    observed = (7, 24, 3000)
    example = float(exact_ratio_bound(*observed, off_exposure, response))
    assert float(exact_ratio_bound(7, 24, 0, off_exposure, response)) == np.inf
    assert float(exact_ratio_bound(7, 0, 3000, off_exposure, response)) > example
    off, off_p = poisson_support(off_exposure * background)
    ref, ref_p = poisson_support(reference_mean)
    coverage = []
    for signal in [0, 0.5, 1, 2, 3, 4, 6, 10, 14, 20]:
        on, on_p = poisson_support(signal + background)
        probabilities = on_p[:, None, None] * off_p[None, :, None] * ref_p[None, None, :]
        true_ratio = signal / (reference_mean * response)
        inputs = (on[:, None, None], off[None, :, None], ref[None, None, :], off_exposure, response)
        covered = {
            func.__name__: float(np.sum(probabilities[func(*inputs) >= true_ratio]))
            for func in [exact_ratio_bound, shortcut_bound]
        }
        assert covered["exact_ratio_bound"] >= 0.90 - 1e-9
        coverage.append({"signal_mean": signal, **covered})
    return {
        "synthetic_on_off_reference": observed,
        "sideband_to_signal_exposure": off_exposure,
        "weak_to_reference_response": response,
        "exact_90_percent_ratio_bound": example,
        "shortcut_nominal_90_percent_ratio_bound": float(shortcut_bound(*observed, off_exposure, response)),
        "no_sideband_information_ratio_bound": float(exact_ratio_bound(7, 0, 3000, off_exposure, response)),
        "coverage_grid": coverage,
    }


def main():
    parser = argparse.ArgumentParser(description="Replay 100Ru weak-branch evidence and an exact ratio-bound control.")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    arguments = parser.parse_args()
    for path, expected in HASHES.items():
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"unexpected PDF edition or hash: {path}")
    with pymupdf.open(THIN) as paper:
        result = {
            "pdf_sha256": {path.name: sha for path, sha in HASHES.items()},
            "thin_fig2": plotted_spectra(paper[4]),
            "thin_thick_table_bridge": table_bridge(),
            "printed_BE2_lower_bounds_K0_Qt_eb": {"20+": quad_moment(20, 2074), "19-": quad_moment(19, 2194)},
            "lu163_crosscheck": lu163_crosscheck(),
            "synthetic_upper_limit": upper_limit_control(),
        }
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

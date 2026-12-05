import argparse
import hashlib
import io
import json
from pathlib import Path

import numpy as np
import pymupdf
from PIL import Image
from scipy.special import xlogy
from scipy.stats import binom


ROOT = Path(__file__).resolve().parents[2]
PRL = ROOT / "raw/papers/2002_Jensen et al_Evidence for Second-Phonon Nuclear Wobbling.pdf"
NPA = ROOT / "raw/papers/gpt/query/20261121-lu163-lifetime-inputs/jensen-2002-lu163-extended-spectroscopy.pdf"
EPJA = ROOT / "raw/papers/gpt/query/20261205-lu163-angular-gates/jensen-2004-lu163-wobbling.pdf"
HASHES = {
    PRL: "c6fd99c17c09763f742cbe36443f7039f21b3e28a5caa548748bdf0718630a8a",
    NPA: "1e10b698f63dbcd3d437ccb6fcef5c516049fcc0075c02cd61a3f6396df32fb9",
    EPJA: "d3378915f300b78bd6e4bc1d42dc4b3753027afa571576162e40cec89d03052e",
}
OUTPUT = ROOT / "tmp/20261205-li-course-angular-branches/results.json"


def spectrum_readback(page):
    paths = {path["seqno"]: path for path in page.get_drawings()}
    horizontal_ticks = paths[228]["items"]
    vertical_ticks = paths[230]["items"]
    left_x, right_x = horizontal_ticks[0][1].x, horizontal_ticks[6][1].x
    zero, five_hundred = (vertical_ticks[index][1].y for index in [0, 2])
    bins = []
    for kind, *points in paths[232]["items"]:
        if kind != "l":
            continue
        start, end = points
        if start.y != end.y or not 0.54 < end.x - start.x < 0.64:
            continue
        energy = 300 + (0.5 * (start.x + end.x) - left_x) * 300 / (right_x - left_x)
        if not 463 < energy < 490:
            continue
        counts = (zero - start.y) * 500 / (zero - five_hundred)
        bins.append((energy, counts))
    grid = np.array(sorted(bins))
    energy, counts = grid.T
    assert np.allclose(np.diff(energy), 1, atol=0.02)
    windows = {}
    for half_width in [1.5, 2.5]:
        peak = abs(energy - 476.0) <= half_width + 0.05
        right = (energy >= 479) & (energy < 482)
        right &= ~peak
        left = (energy >= 473) & (energy < 475)
        left &= ~peak
        result = {"bins": int(peak.sum()), "sum_displayed": float(counts[peak].sum())}
        if right.any():
            result["right_sideband_net"] = float(counts[peak].sum() - peak.sum() * counts[right].mean())
        if left.any() and right.any():
            coefficients = np.polynomial.polynomial.polyfit(energy[left | right], counts[left | right], 1)
            baseline = np.polynomial.polynomial.polyval(energy[peak], coefficients)
            result["two_sidebands_linear_net"] = float((counts[peak] - baseline).sum())
        windows[str(half_width)] = result
    return {"energy_and_display_counts": grid.tolist(), "windows_keV": windows}


def measure_reference_dco(paper):
    image = paper.extract_image(43)
    pixels = np.asarray(Image.open(io.BytesIO(image["image"])).convert("L"))
    assert pixels.shape == (1923, 2445)
    bright = pixels > 180
    search_rows = [(18, 40), (1750, 1770), (1356, 1379)]
    top, zero, measured_y = [
        start + np.mean(np.flatnonzero(counts == max(counts)))
        for start, stop in search_rows
        for counts in [bright[start:stop, 280:1338].sum(axis=1)]
    ]
    search_cols = [(266, 282), (2405, 2424), (488, 510), (1182, 1209)]
    x_left, x_right, *root_pixels = [
        start + np.mean(np.flatnonzero(counts == max(counts)))
        for start, stop in search_cols
        for counts in [bright[1420:1720, start:stop].sum(axis=0)]
    ]
    angles = 180 * (np.array(root_pixels) - x_left) / (x_right - x_left) - 90
    return {
        "curve_identity": "TSD2 to TSD1, 43/2 to 41/2 example response, NPA figure 10",
        "displayed_dco_central": 1.5 * (zero - measured_y) / (zero - top),
        "vertical_root_marker_deg": angles.tolist(),
        "vertical_root_marker_delta": np.tan(np.deg2rad(angles)).tolist(),
        "delta_readback_plus_minus_two_pixels": np.tan(np.deg2rad(
            angles[:, None] + 180 * np.array([-2, 2]) / (x_right - x_left)
        )).tolist(),
    }


def relative_strength(delta, ratio):
    fraction = delta**2 / (1 + delta**2)
    return fraction, ratio * fraction * (626.8 / 476.0)**5


def published_response_diagnostic(page):
    paths = {path["seqno"]: path for path in page.get_drawings()}
    plot = paths[10]["rect"]
    angles = np.linspace(-90, 90, 7201)

    def curve(path_number):
        items = paths[path_number]["items"]
        points = np.array([tuple(items[0][1]), *(tuple(item[2]) for item in items)])
        xs = 180 * (points[:, 0] - plot.x0) / plot.width - 90
        values = 2.5 * (plot.y1 - points[:, 1]) / plot.height
        assert np.min(np.diff(xs)) >= 0
        return np.interp(angles, xs, values)

    angular_distribution, dco_proxy = curve(7), curve(9)
    standalone_roots = []
    for index in np.flatnonzero(np.diff(np.signbit(angular_distribution - 0.49))):
        offsets = angular_distribution[index:index + 2] - 0.49
        fraction = -offsets[0] / (offsets[1] - offsets[0])
        standalone_roots.append(angles[index] + fraction * (angles[index + 1] - angles[index]))
    assert len(standalone_roots) == 2
    residuals = (np.vstack([angular_distribution, dco_proxy]) - np.array([[0.49], [0.38]])) / np.array([[0.10], [0.11]])
    conditional = []
    for rho in [-0.6, 0, 0.6]:
        ad, dco = residuals
        objective = (ad**2 + dco**2 - 2 * rho * ad * dco) / (1 - rho**2)
        masks = [(angles < -45) & (angles > -89), (angles > -45) & (angles < 30)]
        minima = [np.argmin(np.where(mask, objective, np.inf)) for mask in masks]
        conditional.append({
            "assumed_rho": rho,
            "two_negative_regions_min_delta": np.tan(np.deg2rad(angles[minima])).tolist(),
            "chi_squared_at_minima": objective[minima].tolist(),
        })
    return {
        "DCO_response_is_example_cascade_not_target_calibration": True,
        "angular_only_marker_deg": standalone_roots,
        "angular_only_marker_delta": np.tan(np.deg2rad(standalone_roots)).tolist(),
        "two_curve_diagnostics": conditional,
        "theta_deg_and_angular_distribution_and_proxy_DCO": np.column_stack((angles, angular_distribution, dco_proxy)).tolist(),
    }


def compound_angle_responses(angles, roots):
    argument = 2 * angles - roots.sum()
    contrast = np.cos(argument) - np.cos(roots[0] - roots[1])
    return np.array([0.49 + 0.15 * contrast, 0.38 + 0.16 * contrast])


def poisson_ratio_deviance(counts, ratios):
    rate_factors = np.vstack((np.ones_like(ratios[0]), ratios))
    expected = counts.sum() * rate_factors / rate_factors.sum(axis=0)
    return 2 * np.sum(xlogy(counts[:, None], counts[:, None] / expected), axis=0)


def polarization_power(event_count, null_probability, alternative_probability):
    if null_probability < alternative_probability:
        boundary = int(binom.isf(0.05, event_count, null_probability))
        return float(binom.sf(boundary, event_count, alternative_probability))
    boundary = int(binom.ppf(0.05, event_count, null_probability))
    boundary -= binom.cdf(boundary, event_count, null_probability) > 0.05
    return float(binom.cdf(boundary, event_count, alternative_probability))


def synthetic_profile(branches):
    root_angles = np.arctan(branches)
    angles = np.deg2rad(np.linspace(-90, 90, 7201))
    reference_count = np.array([100, 49, 38])
    ratios = compound_angle_responses(angles, root_angles)
    angle_deviance = poisson_ratio_deviance(reference_count, ratios)
    assert np.allclose(compound_angle_responses(root_angles, root_angles), [[0.49, 0.49], [0.38, 0.38]])
    assert np.allclose(poisson_ratio_deviance(reference_count, compound_angle_responses(root_angles, root_angles)), 0)
    analyzers = 0.11 * (2 * np.sin(angles)**2 - 1)
    probabilities = (1 + analyzers) / 2
    vertical, total = 550, 1000
    observed_probability = vertical / total
    pol_deviance = 2 * (vertical * np.log(observed_probability / probabilities)
                        + (total - vertical) * np.log((1 - observed_probability) / (1 - probabilities)))
    combined = angle_deviance + pol_deviance
    minima = []
    for root in root_angles:
        mask = abs(angles - root) <= np.deg2rad(8)
        index = np.argmin(np.where(mask, combined, np.inf))
        minima.append({"theta_deg": float(np.rad2deg(angles[index])), "joint_deviance": float(combined[index])})

    angle_probability = (1 + 0.11 * (2 * np.sin(root_angles)**2 - 1)) / 2
    powers = []
    for purity in [1, 0.63, 0.35]:
        high, low = 0.5 + purity * (angle_probability - 0.5)
        enough = next(
            number for number in range(1, 10000)
            if min(polarization_power(number, low, high), polarization_power(number, high, low)) >= 0.90
        )
        powers.append({
            "purity": purity,
            "first_fixed_sample_size_both_directions_at_least_90_percent_power": enough,
            "power_when_large_branch_true": polarization_power(enough, low, high),
            "power_when_small_branch_true": polarization_power(enough, high, low),
        })
    covariance = [[0.49 * (1 + 0.49) / 100, 0.49 * 0.38 / 100],
                  [0.49 * 0.38 / 100, 0.38 * (1 + 0.38) / 100]]
    return {
        "synthetic_shared_reference_and_two_numerators": reference_count.tolist(),
        "synthetic_conditional_ratios_covariance_delta_method": covariance,
        "synthetic_polarization_vertical_and_horizontal": [vertical, total - vertical],
        "joint_minima_within_eight_degrees_of_each_injected_root": minima,
        "theta_deg_and_angle_and_joint_deviance": np.column_stack((np.rad2deg(angles), angle_deviance, combined)).tolist(),
        "polarization_purity_sensitivity": powers,
    }


def main():
    parser = argparse.ArgumentParser(description="Read published angular evidence and replay synthetic branch discrimination.")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    for path, checksum in HASHES.items():
        if hashlib.sha256(path.read_bytes()).hexdigest() != checksum:
            raise ValueError(f"PDF changed: {path}")
    with pymupdf.open(PRL) as prl, pymupdf.open(NPA) as npa, pymupdf.open(EPJA) as epja:
        branches = np.array([-3.60, -0.19])
        results = {
            "pdf_sha256": {path.name: sha for path, sha in HASHES.items()},
            "prl_fig2_double_gated_display": spectrum_readback(prl[2]),
            "npa_fig10_polarized_reference_family": measure_reference_dco(npa),
            "epja_fig1_published_response_diagnostic": published_response_diagnostic(epja[1]),
            "prl_table2_476keV": [
                {"delta": delta, "E2_photon_fraction": fraction, "relative_BE2": strength}
                for delta in branches
                for fraction, strength in [relative_strength(delta, 0.14)]
            ],
            "synthetic_likelihood_control": synthetic_profile(branches),
        }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

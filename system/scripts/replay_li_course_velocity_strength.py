import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pymupdf


ROOT = Path(__file__).resolve().parents[2]
PAPER = ROOT / (
    "raw/papers/2016_Singh et al_Lifetime measurements in the yrast band "
    "of the gamma-soft nuclei 131Ce and 133Pr.pdf"
)
PAPER_SHA256 = "95e0831b9864a58fd1a896a1b20e227d88d9b7aa5de56c738c3792441caa1a30"
DEFAULT_OUTPUT = ROOT / "tmp/20261204-li-course-velocity-strength/results.json"


def path_lookup(page):
    return {path["seqno"]: path for path in page.get_drawings()}


def horizontal_bins(paths, indices, x_origin, axis_origin, axis_per_point, bin_width, baseline):
    bins = []
    for index in indices:
        for segment in paths[index]["items"]:
            if segment[0] != "l":
                continue
            _, start, end = segment
            length = (end.x - start.x) * axis_per_point
            if start.y != end.y or length < 0.85 * bin_width:
                continue
            copies = round(length / bin_width)
            assert abs(length / copies - bin_width) < 0.04 * bin_width
            bin_offsets = (np.arange(copies) + 0.5) / copies
            centers = start.x + bin_offsets * (end.x - start.x)
            axis = axis_origin + (centers - x_origin) * axis_per_point
            bins.extend(zip(axis, centers, np.full(copies, baseline - start.y)))
    ordered = np.array(sorted(bins))
    assert np.min(np.diff(ordered[:, 0])) > 0.85 * bin_width
    return ordered


def weighted_center(axis, values, focus, half_width):
    use = abs(axis - focus) <= half_width
    assert np.count_nonzero(use) >= 3 and values[use].sum() > 0
    return float(np.average(axis[use], weights=values[use]))


def beta_percent(shifted, stopped):
    ratio = shifted / stopped
    cosine = np.cos(np.deg2rad(144))
    first_order = (ratio - 1) / cosine
    exact = (1 - ratio**2) / (
        np.sqrt(1 - ratio**2 * (1 - cosine**2)) - ratio**2 * cosine
    )
    assert abs(ratio - np.sqrt(1 - exact**2) / (1 - exact * cosine)) < 1e-13
    return {"first_order": 100 * first_order, "relativistic_collinear": 100 * exact}


def plunger(page):
    paths = path_lookup(page)
    x_origin = paths[246]["rect"].x0
    scale = 180 / (paths[402]["rect"].x0 - x_origin)
    markers = sorted(
        480 + (item[1].x - x_origin) * scale for item in paths[509]["items"]
    )
    late = horizontal_bins(paths, range(148, 207), x_origin, 480, scale, 0.5, 661.601)
    early = horizontal_bins(paths, range(418, 466), x_origin, 480, scale, 0.5, 536.923)
    lines = []
    for energy, (shifted, stopped) in zip([510, 642], np.reshape(markers, (2, 2))):
        centroid_checks = {}
        for half_width in [1.25, 1.75]:
            shifted_center = weighted_center(late[:, 0], late[:, 2], shifted, half_width)
            stopped_center = weighted_center(early[:, 0], early[:, 2], stopped, half_width)
            centroid_checks[str(half_width)] = {
                "shifted_keV": shifted_center,
                "stopped_keV": stopped_center,
                "separation_keV": stopped_center - shifted_center,
                "beta_percent": beta_percent(shifted_center, stopped_center),
            }
        lines.append({
            "line_keV": energy,
            "marker_energies_keV": [shifted, stopped],
            "marker_separation_keV": stopped - shifted,
            "marker_beta_percent": beta_percent(shifted, stopped),
            "observed_local_centers_by_half_width_keV": centroid_checks,
        })
    return {
        "published_velocity_percent": [1.20, 0.04],
        "lines": lines,
        "bins_12um": early[:, [0, 2]].tolist(),
        "bins_102um": late[:, [0, 2]].tolist(),
    }


def thick_target(page):
    paths = path_lookup(page)
    panels = [
        (827, 144, [23], 19, (58, 62, 1640, 20), 534.760),
        (827, 50, [246], 247, (283, 289, 1640, 30), 533.935),
        (922, 144, [91, 92], 90, (133, 139, 1830, 30), 619.352),
        (922, 50, [167], 171, (206, 210, 1840, 20), 619.357),
    ]
    result = {}
    for energy, angle, spectra, continuum, axis, baseline in panels:
        left_tick, right_tick, origin, span = axis
        origin_x = paths[left_tick]["rect"].x0
        scale = span / (paths[right_tick]["rect"].x0 - origin_x)
        bins = horizontal_bins(paths, spectra, origin_x, origin, scale, 1, baseline)
        chan, points, heights = bins.T
        _, first, last = paths[continuum]["items"][0]
        base = baseline - np.interp(points, [first.x, last.x], [first.y, last.y])
        covered = (points >= first.x) & (points <= last.x)
        focus = 2 * energy
        selected = covered & (abs(chan - focus) <= 8)
        net = heights - base
        peak = selected & (net == net[selected].max())
        assert np.count_nonzero(peak) == 1
        result[f"{energy}_{angle}"] = {
            "peak_channel": float(chan[peak][0]),
            "centroids_by_half_width_channels": {
                str(width): weighted_center(chan[covered], net[covered], focus, width)
                for width in [6, 8, 10]
            },
            "bin_channel_and_net_plot_height": np.column_stack((chan[covered], net[covered])).tolist(),
        }
    for energy in [827, 922]:
        backward = result[f"{energy}_144"]
        forward = result[f"{energy}_50"]
        backward_centers = backward["centroids_by_half_width_channels"]
        forward_centers = forward["centroids_by_half_width_channels"]
        result[str(energy)] = {
            "forward_minus_backward_peak_keV": 0.5 * (forward["peak_channel"] - backward["peak_channel"]),
            "forward_minus_backward_centroid_keV": {
                window: 0.5 * (forward_centers[window] - backward_centers[window])
                for window in backward_centers
            },
        }
    return result


def slowing_control():
    beta, lifetime, stopping, feeding = 0.012, 1.25, 0.60, 0.25
    mean_beta = beta / ((1 + lifetime / stopping) * (1 + feeding / stopping))

    def invert(initial_beta, stopping_time, feeding_time):
        return stopping_time * (initial_beta / mean_beta / (1 + feeding_time / stopping_time) - 1)

    assert np.isclose(invert(beta, stopping, feeding), lifetime)
    assert np.isclose(invert(beta, 2 * stopping, 2 * feeding), 2 * lifetime)
    return {
        "input": {"initial_beta": beta, "tau_ps": lifetime, "stopping_ps": stopping, "feed_ps": feeding},
        "mean_emission_beta": mean_beta,
        "tau_if_no_feeding_ps": invert(beta, stopping, 0),
        "tau_if_beta_plus_0.0004_ps": invert(beta + 0.0004, stopping, feeding),
        "tau_if_beta_minus_0.0004_ps": invert(beta - 0.0004, stopping, feeding),
        "tau_if_stop_and_feed_doubled_ps": invert(beta, 2 * stopping, 2 * feeding),
    }


def strength_control():
    energy = np.array([0.0796142, 0.1606121])
    half_life, photons, alpha, mixing = 172.0, [2.63, 0.638], [1.77, 0.294], [0.124, 0.96]
    values = np.array([half_life, *photons, *alpha, *mixing])
    errors = np.array([4, 0.19, 0.006, 0.03, 0.006, 0.015, 0.05])
    m1_factor = 1.7584e13 * energy**3
    e2_factor = 1.2252e9 * energy**5

    def observables(inputs):
        photon = inputs[1:3]
        total = photon * (1 + inputs[3:5])
        fraction = inputs[5:7] ** 2 / (1 + inputs[5:7] ** 2)
        rates = np.log(2) * 1e12 / inputs[0] * photon / total.sum()
        m1 = (1 - fraction) * rates / m1_factor
        e2 = fraction * rates / e2_factor
        ratios = [m1[0] / m1[1], e2[0] / e2[1]]
        return np.concatenate((total / total.sum(), rates, m1, e2, ratios))

    nominal = observables(values)
    jacobian = np.column_stack([
        np.imag(observables(values + 1j * perturbation)) / 1e-22
        for perturbation in np.eye(len(values)) * 1e-22
    ])
    covariance_input = np.diag(errors**2)
    covariance = jacobian @ covariance_input @ jacobian.T
    covariance_lifetime = np.outer(jacobian[:, 0], jacobian[:, 0]) * errors[0] ** 2
    assert np.allclose(jacobian[[0, 1, 8, 9], 0], 0, atol=1e-14)
    assert np.allclose(jacobian[-2:, 3:5], 0, atol=1e-12)
    assert np.isclose(nominal[:2].sum(), 1)
    assert np.allclose(jacobian[:2].sum(axis=0), 0, atol=1e-14)
    assert np.isclose(nominal[2:4] @ (1 + values[3:5]), np.log(2) * 1e12 / half_life)
    assert np.allclose(nominal[4:6] * m1_factor + nominal[6:8] * e2_factor, nominal[2:4])
    assert np.isclose(covariance_lifetime[6, 7], np.prod(nominal[6:8]) * (4 / half_life) ** 2)
    alternative = covariance_input.copy()
    for alpha_index, mixing_index in [(3, 5), (4, 6)]:
        shared = 0.8 * errors[alpha_index] * errors[mixing_index]
        alternative[alpha_index, mixing_index] = alternative[mixing_index, alpha_index] = shared
    e2_weisskopf = 0.0594 * 133 ** (4 / 3)
    weisskopf_units = np.array([1.79049, 1.79049, e2_weisskopf, e2_weisskopf])
    ensdf_inputs = values.copy()
    ensdf_inputs[1:3] = [100, 24.07]
    ensdf_photon_scale = observables(ensdf_inputs)
    return {
        "input_order": ["half_life_ps", "I79", "I160", "alpha79", "alpha160", "delta79", "delta160"],
        "input": values.tolist(),
        "input_marginal_sd": errors.tolist(),
        "order": ["b79", "b160", "rate79", "rate160", "M1_79", "M1_160", "E2_79", "E2_160", "ratio_M1", "ratio_E2"],
        "nominal": nominal.tolist(),
        "covariance_diagonal_inputs": covariance.tolist(),
        "covariance_from_lifetime_only": covariance_lifetime.tolist(),
        "covariance_if_alpha_delta_correlated_0.8": (jacobian @ alternative @ jacobian.T).tolist(),
        "FATIMA_alt_strength_scale_vs_DDEP": half_life / (np.log(2) * 229),
        "DDEP_photons_strengths_in_Wu": (nominal[4:8] / weisskopf_units).tolist(),
        "ENSDF_photons_strengths_in_Wu": (ensdf_photon_scale[4:8] / weisskopf_units).tolist(),
        "ENSDF_photons_M1_and_E2_ratios": ensdf_photon_scale[8:10].tolist(),
    }


def main():
    parser = argparse.ArgumentParser(description="Replay published Doppler spectra and evaluated branch inputs.")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    arguments = parser.parse_args()
    assert hashlib.sha256(PAPER.read_bytes()).hexdigest() == PAPER_SHA256
    with pymupdf.open(PAPER) as paper:
        results = {
            "singh_pdf_sha256": PAPER_SHA256,
            "singh_fig2": plunger(paper[2]),
            "singh_fig4": thick_target(paper[3]),
            "synthetic_slowing_control": slowing_control(),
            "cs133_conditional_strengths": strength_control(),
        }
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

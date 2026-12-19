"""Audit Fig. 6(a) of Phys. Rev. C 109, 064308. Print a reproducible JSON receipt.

PyMuPDF drawing numbers are zero-based and specific to the hashed publisher PDF.
All graph readings are interpolations of drawn paths, not author-supplied arrays.
"""

import hashlib
import json
import math
from bisect import bisect_left
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[2]
INPUTS = {
    "Kr": {
        "path": "raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2024-82kr-antimagnetic-rotation.pdf",
        "sha256": "636b96d52f8f6df7bf03f52b7c826ab34711d22478f5f77690d61f599b104159",
        "locator": "PRC 109, 064308 (2024), pp. 3, 5-8, Table I notes b-e, Figs. 4-7, unnumbered B(E2)",
    },
    "odd_Cd": {
        "path": "raw/papers/gpt/query/20261219-kr82-amr-normalization/roy-chattopadhyay-1012.1751v1.pdf",
        "sha256": "32faf9ccaad03456a2fadf118d6821c908a8b0a8939da17cee4b66e4ae613047",
        "locator": "arXiv:1012.1751v1, pp. 2-4, angle definition and Eqs. (1)-(9), p. 9 Fig. 1",
    },
    "even_Cd": {
        "path": "raw/papers/gpt/learning-daily/20261028-DAY26-octupole-correlation-e1-e3-magnetic-rotation/roy-2011-cd110-systematics-plb.pdf",
        "sha256": "2a090a6f66d7c908419dd6c1bdc67b4f617101d8e3a4fd8d02d6da9be06d1d0a",
        "locator": "PLB 694 (2011), pp. 323-325, Eqs. (1)-(5), Fig. 3",
    },
}
# Central values and printed marginal errors. The last row is censored.
TABLE_I = {
    10: {"B": [0.14, 0.02], "tau": [1.67, 0.21]},
    12: {"B": [0.09, 0.01], "tau": [0.39, 0.05]},
    14: {"B": [0.05, 0.01], "tau": [0.34, 0.05]},
    16: {"B_min": 0.01, "tau_max": 0.52, "J2_over_B_max": 2100, "E_gamma_keV": [1662.4, 0.6]},
}
SHELL_MODEL = {10: 0.0500, 12: 0.0094, 14: 0.0018, 16: 0.0231}  # Fig. 7(b)
HEAD, J, PAIRS = 8, 4.5, 4
V_PN, V_PP, Q = 0.9, 0.7, 1.0
TICK_PAD = 0.05  # PDF points, checked against all intermediate ticks
RED, GREEN = (1, 0, 0), (0, 1, 0)


def read_axes(drawings):
    """Calibrate with two labelled ticks per axis, check all intermediate ticks."""
    axes = {}
    for name, indices, coordinate, start, stop in (
        ("spin", range(21, 32), 0, 8, 18),
        ("B", range(33, 38), 1, 0, 0.20),
        ("inset_spin", range(131, 134), 0, 8, 16),
        ("theta", range(135, 140), 1, 0, 80),
        ("R", range(148, 153), 1, 0, 0.08),  # labels 0, 4, 8 in 10^-2 hbar
    ):
        ticks = [drawings[i]["items"][0][1][coordinate] for i in indices]
        step = (ticks[-1] - ticks[0]) / (len(ticks) - 1)
        error = max(abs(tick - ticks[0] - k * step) for k, tick in enumerate(ticks))
        if error > TICK_PAD or step == 0:
            raise ValueError(f"Check PDF tick paths for {name}")
        axes[name] = {
            "paths": list(indices), "ticks_pt": ticks, "limits": [start, stop],
            "scale_per_pt": (stop - start) / (ticks[-1] - ticks[0]), "max_residual_pt": error,
        }
    return axes


def value(axis, point):
    return axis["limits"][0] + (point - axis["ticks_pt"][0]) * axis["scale_per_pt"]


def polyline(drawings, index, count, color, x_axis, y_axis):
    drawing = drawings[index]
    items = drawing["items"]
    if drawing["color"] != color or len(items) != count or any(item[0] != "l" for item in items):
        raise ValueError(f"Unexpected path {index}, check PyMuPDF version and figure identity")
    vertices = [items[0][1]]
    for _, start, end in items:
        if abs(start - vertices[-1]) > 0.001 or end.x <= start.x:
            raise ValueError(f"Non-contiguous or folded path {index}")
        vertices.append(end)
    return {
        "path": index, "segments": count, "width_pt": drawing["width"],
        "x": [value(x_axis, p.x) for p in vertices],
        "y": [value(y_axis, p.y) for p in vertices],
        "dx_per_pt": abs(x_axis["scale_per_pt"]), "dy_per_pt": abs(y_axis["scale_per_pt"]),
    }


def interpolate(curve, spin):
    x, y = curve["x"], curve["y"]
    if not x[0] <= spin <= x[-1]:
        raise ValueError("Refusing to extrapolate outside the digitized curve")
    right = bisect_left(x, spin)
    if x[right] == spin:
        return y[right]
    left = right - 1
    fraction = (spin - x[left]) / (x[right] - x[left])
    return y[left] + fraction * (y[right] - y[left])


def envelope(curve, spin, widths):
    """A deterministic x/y reading sensitivity, without a statistical interpretation."""
    pad = widths * curve["width_pt"] + TICK_PAD
    dx, dy = pad * curve["dx_per_pt"], pad * curve["dy_per_pt"]
    left = max(curve["x"][0], spin - dx)
    right = min(curve["x"][-1], spin + dx)
    values = [interpolate(curve, left), interpolate(curve, right)]
    values.extend(y for x, y in zip(curve["x"], curve["y"]) if left < x < right)
    return [min(values) - dy, max(values) + dy]


def strength(theta_deg, numerator):
    return numerator * Q**2 * math.sin(math.radians(theta_deg))**4 / (32 * math.pi)


def omega_sh(cosine):
    # Roy & Chattopadhyay Eq. (4), using only Kr couplings and pair count.
    return (1.5 * V_PN - 6 * V_PP * (2 * cosine**2 - 1) / PAIRS) * cosine / J


def geometry_angle(spin, core):
    return math.degrees(math.acos((spin - HEAD - core) / (2 * J)))


def inertia_bounds(theta, core):
    """Allowed R/omega_sh from the two inset paths, before requiring spin closure."""
    cosines = sorted(math.cos(math.radians(t)) for t in theta)
    # The cubic in cos(theta) can peak inside the angular interval.
    peak = math.sqrt((1.5 * V_PN + 6 * V_PP / PAIRS) / (36 * V_PP / PAIRS))
    if cosines[0] < peak < cosines[1]:
        cosines.append(peak)
    frequencies = [omega_sh(c) for c in cosines]
    if min(frequencies) <= 0:
        raise ValueError("R/omega_sh is not bounded on this interval")
    return [core[0] / max(frequencies), core[1] / min(frequencies)]


def sensitivity(curves, spin, widths):
    b, theta, core = [envelope(curves[name], spin, widths) for name in ("B", "theta", "R")]
    # Each map is increasing over the physical interval for these four spins.
    model = [strength(t, 15) for t in theta]
    geometric = [strength(geometry_angle(spin, r), 15) for r in core]
    joint_low = max(b[0], model[0], geometric[0])
    joint_high = min(b[1], model[1], geometric[1])
    return {
        "B_red": b, "theta_deg": theta, "R": core, "B15_theta": model, "B15_geometry_R": geometric,
        "inferred_numerator": [15 * b[0] / model[1], 15 * b[1] / model[0]],
        "inertia_from_inset_only": inertia_bounds(theta, core),
        "joint_B15": [joint_low, joint_high] if joint_low <= joint_high else None,
    }


def compare(curves, spin):
    b, theta, core = [interpolate(curves[name], spin) for name in ("B", "theta", "R")]
    cosine = math.cos(math.radians(theta))
    frequency = omega_sh(cosine)
    angle_from_b = math.degrees(math.asin((b / strength(90, 15))**0.25))
    return {
        "B_red": b, "theta_deg": theta, "R": core,
        "B5_theta": strength(theta, 5), "B15_theta": strength(theta, 15),
        "inferred_numerator": 15 * b / strength(theta, 15),
        "B15_wrong_double_angle": strength(2 * theta, 15),
        "theta_required_by_B15_deg": angle_from_b,
        "R_required_by_B15": spin - HEAD - 2 * J * math.cos(math.radians(angle_from_b)),
        "I_geometry_minus_I": HEAD + 2 * J * cosine + core - spin,
        "omega_sh": frequency, "implied_inertia_if_R_is_Jomega": core / frequency,
        "B15_zero_core": strength(geometry_angle(spin, 0), 15),
        "B15_geometry_R": strength(geometry_angle(spin, core), 15),
        "half_stroke": sensitivity(curves, spin, 0.5),
        "full_stroke": sensitivity(curves, spin, 1.0),
    }


def run():
    for name, record in INPUTS.items():
        data = (ROOT / record["path"]).read_bytes()
        if hashlib.sha256(data).hexdigest() != record["sha256"]:
            raise ValueError(f"Input version changed for {name}")
    with pymupdf.open(ROOT / INPUTS["Kr"]["path"]) as document:
        drawings = document[6].get_drawings()
    axes = read_axes(drawings)
    curves = {
        "B": polyline(drawings, 76, 279, RED, axes["spin"], axes["B"]),
        "theta": polyline(drawings, 154, 270, RED, axes["inset_spin"], axes["theta"]),
        "R": polyline(drawings, 155, 209, RED, axes["inset_spin"], axes["R"]),
    }
    green = polyline(drawings, 77, 3, GREEN, axes["spin"], axes["B"])
    controls = {}
    for i, (spin, expected) in enumerate(SHELL_MODEL.items()):
        marker = drawings[56 + 2 * i]["rect"]
        marker_x = value(axes["spin"], (marker.x0 + marker.x1) / 2)
        marker_y = value(axes["B"], (marker.y0 + marker.y1) / 2)
        if max(abs(marker_x - spin), abs(green["x"][i] - spin)) > 0.01:
            raise ValueError("Inconsistent spin registration")
        if abs(green["y"][i] - expected) > green["width_pt"] * green["dy_per_pt"] / 2:
            raise ValueError("Fig. 6(a) green path inconsistent with Fig. 7(b)")
        controls[spin] = {
            "green_spin": green["x"][i], "green_B": green["y"][i], "Fig7b_B": expected,
            "black_spin": marker_x, "black_B_or_lower_bound": marker_y,
        }

    rows = {spin: compare(curves, spin) for spin in TABLE_I}
    common = {}
    for width in ("half_stroke", "full_stroke"):
        ranges = [row[width]["inertia_from_inset_only"] for row in rows.values()]
        lower = max(pair[0] for pair in ranges)
        upper = min(pair[1] for pair in ranges)
        common[width] = {
            "spins_admitting_B15_theta_and_geometry": [
                spin for spin, row in rows.items() if row[width]["joint_B15"] is not None
            ],
            "max_lower_inertia": lower, "min_upper_inertia": upper,
            "common_inertia_allowed_by_inset": lower <= upper,
        }
    terminal = TABLE_I[16]
    energy = terminal["E_gamma_keV"][0] / 1000
    pauli_spin = HEAD + J + (J - 1)
    return {
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "pymupdf": pymupdf.VersionBind, "inputs": INPUTS,
        "units": {"B": "e^2 b^2", "tau": "ps", "I_R_j": "hbar", "theta": "deg",
                  "omega_sh": "MeV/hbar", "inertia": "hbar^2/MeV", "J2_over_B": "hbar^2/(MeV e^2 b^2)"},
        "parameters": {"j_nu": HEAD, "j_pi": J, "n": PAIRS, "V_pn_MeV": V_PN, "V_pp_MeV": V_PP,
                       "eQ_eff_eb": Q, "single_blade_angle": True},
        "table_I": TABLE_I,
        "extraction": {
            "method": "Fig. 6(a), zero-based get_drawings, linear interpolation in calibrated PDF points",
            "axes": axes, "tick_pad_pt": TICK_PAD,
            "paths": {name: {key: curve[key] for key in ("path", "segments", "width_pt")}
                      for name, curve in curves.items()},
            "green_path": green["path"], "controls": controls,
            "plot_only_at_8": {name: curve["y"][0] for name, curve in curves.items()},
            "x_ranges": {name: [curve["x"][0], curve["x"][-1]] for name, curve in curves.items()},
        },
        "B_max": {"5": strength(90, 5), "15": strength(90, 15)},
        "spin_checks": rows,
        "sensitivity_summary": common,
        "termination": {
            "Pauli_I_sh_max": pauli_spin, "classical_I_sh_at_zero_deg": HEAD + 2 * J,
            "omega_sh_at_zero_deg": omega_sh(1),
            "inertia_if_Imax_16_and_Roy_eq6": (16 - pauli_spin) / omega_sh(1),
            "B_if_zero_deg": strength(0, 15),
            "conditional_B_min_unit_branch_pure_E2_no_IC": 0.0816 / (energy**5 * terminal["tau_max"]),
            "conditional_tau_at_B14_center": 0.0816 / (energy**5 * TABLE_I[14]["B"][0]),
            "red_center_minus_printed_B_min": rows[16]["B_red"] - terminal["B_min"],
        },
        "scope": [
            "One published figure. Derived curve readings are correlated, not new experimental data.",
            "Half/full stroke boxes plus tick pad probe sensitivity only. No fit or confidence interval.",
            "joint_B15 intersects B, angle and spin with additive axial R. Null means no common value.",
            "The inertia check assumes identical R = inertia * omega_sh conventions in Kr and Roy Eq. (5).",
            "The printed limit is one-sided. Neither source arrays nor gated spectra/covariances were supplied.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, allow_nan=False))

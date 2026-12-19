"""135Nd two-parent E2 test. Run with python3 -B and redirect stdout to JSON.

Each ratio is TiP1 / D1 within one parent. Marginal excursions and response
bounds are deterministic sensitivity tests. All intensities are photon yields.
"""

import hashlib
import json
import math
from itertools import product
from pathlib import Path

import nd135_e2_projection_check as projection


ROOT = Path(__file__).resolve().parents[2]
DIGESTS = {
    "system/scripts/nd135_e2_projection_check.py":
        "ce5ca9df8bc35b603ed8a94dd5ae6fdc9f5885d1f02fa3d7cb630f82d0560345",
    "raw/papers/2021_Lv et al_Tilted precession bands in Nd 135.pdf":
        "e28bc232617af4d6ee83d95d267b2e7acd24eddb0d03cc1592124d31e9871150",
    "raw/papers/gpt/query/20261121-135nd-chirality-version/lv-2019-135nd-024314-vor.pdf":
        "450a3032d7fecfdbc16f5a848be3d63842a536b0508dda73f3de55270fbf2066",
    "raw/papers/gpt/query/20261219-nd135-erratum/lv-2021-019901.pdf":
        "ce91007f161223aa7fff6c54e93650db8ca95c6019b9d1bef4ac8e4c889edff8",
    "raw/theses/degree-dissertation/吕冰峰.pdf":
        "84e8b934fda9a97ea79527a8b1456f40e534bc67be847d61b1a1219002d85749",
    "raw/books/Nuclear Structure From A Simple Perspective Casten.pdf":
        "9028649fb9fad55d6d624b88ef8bf8487e8462c07596d9a42bd6117552fa3ea9",
}

# PRC 103, 044308 (2021), Tables I and II, Fig. 6(c,d). Each pair is
# [central value, printed uncertainty]. The 566.0 line has another parent.
P15 = {
    "I_T": (2.9, 0.3), "I_D": (3.2, 0.5),
    "E_T": (410.2, 0.2), "E_D": (566.8, 0.2),
    "delta_T": (-0.21, 0.05), "delta_D": (-0.48, 0.14),
}
# PRC 111, 054304 (2025), author manuscript p. 5, III.A.
P17_RATIO = (2.0, 0.5)
CENTRE = {name: pair[0] for name, pair in P15.items()}


def e2_fraction(delta):
    return delta**2 / (1 + delta**2)


def ratios(point):
    """Separate E2 and M1 before removing the E^5 and E^3 factors."""
    tip = e2_fraction(point["delta_T"])
    d1 = e2_fraction(point["delta_D"])
    energy = point["E_D"] / point["E_T"]
    intensity = point["I_T"] / point["I_D"]
    electric = projection.branch_ratio(
        point["I_T"] * tip, point["I_D"] * d1, point["E_T"], point["E_D"]
    )
    magnetic = intensity * energy**3 * (1 - tip) / (1 - d1)
    # Same initial and final spins on both lines. The common E2/M1 conversion
    # coefficient and spin convention cancel in this signed double ratio.
    relative = energy * point["delta_T"] / point["delta_D"]
    if not math.isclose(relative**2, electric / magnetic, rel_tol=1e-12):
        raise ValueError("Inconsistent multipole or energy powers")
    return electric, magnetic, relative


def box(scale, residual):
    """Extrema over rectangular inputs; f is monotone on each negative interval."""
    if not 0 <= scale <= 1 or not 0 <= residual < 1:
        raise ValueError("Bounds outside the tested domain")
    endpoints = [(v - scale * u, v + scale * u) for v, u in P15.values()]
    samples = [ratios(dict(zip(P15, values))) for values in product(*endpoints)]
    electric, magnetic, relative = zip(*samples)
    low15, high15 = min(electric) * (1 - residual), max(electric) * (1 + residual)
    value, error = P17_RATIO
    low17 = (value - scale * error) * (1 - residual)
    high17 = (value + scale * error) * (1 + residual)
    quotient = [low15 / high17, high15 / low17]
    combined = [low15 * low17, high15 * high17]
    # For x=R15(M1)>0, the squared E2-M1 overlap exceeds 4q/(1+q)^2
    # by (q-1)^2 (qx-1)^2 / [(q+1)^2 (1+x)(1+q^2 x)].
    if min(relative) <= 0:
        raise ValueError("Positive-sign overlap bound requires same-sign deltas")
    lower_overlap = min(4 * q / (1 + q)**2 for q in (min(relative), max(relative)))
    return {
        "printed_error_scale": scale, "extra_fractional_bound_per_E2_ratio": residual,
        "R15_E2": [low15, high15], "R17_E2": [low17, high17],
        "R15_M1_before_extra_response": [min(magnetic), max(magnetic)],
        "E2_over_M1_amplitude_cross_ratio_before_extra_response": [min(relative), max(relative)],
        "E2_M1_overlap_squared_floor_from_signed_deltas_and_energies": lower_overlap,
        "R15_over_R17": quotient, "R15_times_R17": combined,
        "same_axis_magnitude_possible": quotient[0] <= 1 <= quotient[1],
        "orthogonal_axes_magnitude_possible": combined[0] <= 1 <= combined[1],
    }


def overlap_squared(r15, r17, loop_sign):
    """Squared normalized dot product, invariant under the common rotation."""
    return (1 + loop_sign * math.sqrt(r15 * r17))**2 / ((1 + r15) * (1 + r17))


def witness(r17, delta_d, loop_sign):
    """Solve analytically for delta_T at fixed energies and photon yields."""
    wanted = r17 if loop_sign == 1 else 1 / r17
    pure = projection.branch_ratio(CENTRE["I_T"], CENTRE["I_D"], CENTRE["E_T"], CENTRE["E_D"])
    fraction = wanted * e2_fraction(delta_d) / pure
    delta_t = -math.sqrt(fraction / (1 - fraction))
    point = dict(CENTRE, delta_T=delta_t, delta_D=delta_d)
    for key, (value, error) in P15.items():
        if abs(point[key] - value) > error + 1e-12:
            raise ValueError(f"Witness exceeds printed marginal range for {key}")
    recovered = ratios(point)[0]
    overlap = overlap_squared(recovered, r17, loop_sign)
    if not math.isclose(recovered, wanted) or not math.isclose(overlap, int(loop_sign == 1), abs_tol=1e-12):
        raise ValueError("Failed to recover the selected pair of directions")
    return {"delta_T": delta_t, "delta_D": delta_d, "R15": recovered, "R17": r17,
            "loop_sign": loop_sign, "overlap_squared": overlap}


def run():
    for name, digest in DIGESTS.items():
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Unexpected source version: {name}")
    original = projection.run()
    r17 = original["B_E2_TiP1_over_D1"]
    r15, magnetic, relative = ratios(CENTRE)
    pure = projection.branch_ratio(CENTRE["I_T"], CENTRE["I_D"], CENTRE["E_T"], CENTRE["E_D"])
    fractions = [e2_fraction(CENTRE[key]) for key in ("delta_T", "delta_D")]
    if [round(100 * value, 1) for value in fractions] != [4.2, 18.7]:
        raise ValueError("Verify Table II E2 fractions")
    trials = [box(1, 0), box(0.4, 0), box(0.4, 0.03), box(0.4, 0.04)]
    opposite = dict(CENTRE, delta_T=-CENTRE["delta_T"])
    electric_control, magnetic_control, relative_control = ratios(opposite)
    if (electric_control, magnetic_control, relative_control) != (r15, magnetic, -relative):
        raise ValueError("Changing one sign must preserve strengths and reverse the signed ratio")
    return {
        "case": "ND135-E2 / second parent, 2026-12-19",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "sha256_repo_relative": DIGESTS,
        "sha256_relative_to_raw_papers_gpt_query": original["pdf_sha256_relative_to_query"],
        "quantity": "B(XL, parent -> 13/2- TiP1) / B(XL, same parent -> 13/2- D1)",
        "inputs_15": {
            "doi": "10.1103/PhysRevC.103.044308", "locator": "pp. 4-8, Figs. 3-6, Tables I-II",
            "parent_keV": 1127.1, "spin_parity": "15/2-", "E_unit": "keV",
            "I_unit": "efficiency-corrected photons relative to 198.8 keV",
            "value_printed_error": P15, "delta": "E2/M1, published solutions",
            "angular_distribution_gates_keV_T_D": [518, 709],
            "final_energies_from_subtraction_keV": [round(1127.1 - CENTRE[k], 1) for k in ("E_T", "E_D")],
        },
        "inputs_17": {
            "doi": original["doi"], "locator": "Liverpool pp. 3-5, Table I, Figs. 1,4, III.A",
            "parent_keV": 1468.4, "spin_parity": "17/2-",
            "I_T_D": [[1.2, 0.1], [1.5, 0.2]], "E_T_D_keV": [[751.8, 0.3], [907.9, 0.3]],
            "final_energies_from_subtraction_keV": [round(1468.4 - e, 1) for e in (751.8, 907.9)],
            "reported_R17_and_error_for_boxes": P17_RATIO, "assumed_both_E2": True,
        },
        "gate_audit": {
            "locator": "2021 Table I, Fig. 3; PRC 100, 024314 p. 3 Table I; PRC 103, 019901(E) Table I, D1; Lv thesis PDF 66,134",
            "ordered_cascades_keV": [[708.9, 566.8], [566.0, 709.3]],
            "gate_and_target_separations_keV": [round(709.3 - 708.9, 1), round(566.8 - 566.0, 1)],
            "alternative_common_feeder_keV": 1051.8,
            "boundary": "The erratum confirms D1 at 709.3 keV. Gate widths, peak shapes and transfer weights are missing.",
        },
        "derived": {
            "fractions_T_D": fractions, "R15_E2": r15, "R15_M1": magnetic,
            "R15_E2_from_rounded_fractions": pure * 4.2 / 18.7,
            "R15_wrong_pure_E2_control": pure, "signed_E2_over_M1_cross_ratio": relative,
            "E2_M1_overlap_squared": overlap_squared(r15, magnetic, 1),
            "one_delta_sign_flip_control": {
                "signed_cross_ratio": relative_control,
                "E2_M1_overlap_squared": overlap_squared(electric_control, magnetic_control, -1),
            },
            "R17_E2_from_printed_lines": r17, "R15_over_R17": r15 / r17,
            "R15_times_R17": r15 * r17,
            "overlap_squared_by_loop_sign": {str(s): overlap_squared(r15, r17, s) for s in (1, -1)},
        },
        "conditional_witnesses_at_recomputed_R17": {
            "same_basis_axis": witness(r17, -0.38, 1),
            "orthogonal_basis_axes": witness(r17, -0.58, -1),
        },
        "free_couplings_common_rotation": [
            {"sin_squared": weight, "loop_sign": sign,
             "parent_15": projection.inverse_example(r15, weight, sign),
             "parent_17": projection.inverse_example(r17, weight, 1)}
            for weight, sign in product((0.2, 0.3), (1, -1))
        ],
        "sensitivity": trials,
        "limits": [
            "Same JUROGAM II lineage. Distinct parents, unknown joint gate and efficiency covariance.",
            "Use comparable photon yields and selected delta branches. No relative E2 loop phase was measured.",
            "Boxes and witnesses are conditional, with no confidence level or measured residual bias.",
            "The two pure-axis restrictions are stronger than a common final-state rotation.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, ensure_ascii=False, allow_nan=False))

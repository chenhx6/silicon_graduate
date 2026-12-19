"""Conditional 82Kr TW2 DCO inversion. Write a deterministic JSON receipt to stdout.

Run with python3 -B. Published percentages are treated as photon branches.
The gate choices and angular weights below are hypotheses, not event metadata.
"""

import hashlib
import itertools
import json
import math
import sys
from pathlib import Path
from types import SimpleNamespace

import kr82_wobbling_branches as branches
import numpy as np
import scipy
import sympy

ROOT = branches.ROOT
GUI = Path("raw/code/PDM/GUI")
PDM = GUI / "src/multipolepdm"
REFERENCE = GUI / "tests/reference/angular_correlation.py"
METHODS = Path(
    "raw/papers/gpt/learning-daily/20260920-PREPLAN-high-spin-library/multipolarity/mixing ratio"
)
INPUTS = {
    Path(
        "system/scripts/kr82_wobbling_branches.py"
    ): "a76541b6aea0d9a50a89e001ea895e413cc689f6e85074f61b075a0340c40a20",
    branches.ARCHIVE
    / "rahaman-2026-82kr-article.pdf": "a6fc184d77757abb26204817ea8bde8e335051176e34e5425c29887bbbcbb906",
    METHODS
    / "1996_Droste et al_PDCO Polarizational-directional correlation from oriented nuclei.pdf": "dbfd6796aafc53693b446533c89094a14427e25624321bc16a6edae1b5d84247",
    METHODS
    / "1999_Starosta et al_Experimental test of the polarization direction correlation method (PDCO).pdf": "883fdd7b08831efefe25f5df610e84b95bb1acbcd7b8e7f684b1a1b31bf8030b",
    REFERENCE: "58c88ab7b4454861a715c66a26d1705a6473cea9b18c046ac1b78f792a90d56c",
    PDM / "__init__.py": "ad991aee6b70e472b374d3be621c279b3a1294bb0105e7d04073e14772041612",
    PDM / "contracts.py": "327898ed8d114aaf27340bc5514fe4d0139b62b2c1465d190d2a2685cfb7feea",
    PDM / "physics/amplitudes.py": "5460e3b755b3bfc4581b1596f0ec9524811b3635460d2092ed48189815ba36b6",
    PDM / "physics/populations.py": "7384fd54622c1e443481a05865bb46d6d0c4aa7c4e682eab4ff04418da87fe9e",
    PDM / "physics/propagation.py": "d596409bfec1b280945d8f6be08e3b7523bd1a1dbee3ec84c198d47b3ec66ea5",
    PDM / "physics/joint.py": "3026cf5a82aec686f3709f39657ebe482c063595de617d044a01108c0025f7ea",
    PDM / "physics/detectors.py": "79f043da1b56c9bc52c373c45501e1a75492ae2f34bda6663d549c442f49f1fd",
}

sys.path.insert(0, str(ROOT / GUI / "src"))
sys.path.insert(0, str(ROOT / REFERENCE.parent))
import angular_correlation as reference
from multipolepdm.contracts import Transition
from multipolepdm.physics.joint import joint_channels, single_channels
from multipolepdm.physics.populations import initial_population

R_OBS, DR = 0.41, 0.07
R_NEIGHBOR = 0.98
SIGMA_RATIO = 0.35
BACK = (math.radians(157), 0.0)
EQUATOR = math.pi / 2
PHIS = (0, 45, 90)
TO_TW1, TO_SP, IN_BAND = branches.BRANCHES[12]


def verify_inputs():
    hashes = {}
    for path, expected in INPUTS.items():
        if hashlib.sha256((ROOT / path).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Unexpected input: {path}")
        hashes[path.as_posix()] = expected
    baseline = branches.run()  # verifies the two 2025 PDFs and level/branch identities
    for name, digest in baseline["pdf_sha256"].items():
        hashes[(branches.ARCHIVE / name).as_posix()] = digest
    return hashes, baseline


def e2(spin):
    return Transition(spin, spin - 2, ("E2",))


def cascade(target, gate, *between, upper=False):
    # Forward channels need only the cascade, with no synthetic measured P.
    path = (gate, *between, target) if upper else (target, *between, gate)
    if any(a.spin_final != b.spin_initial for a, b in itertools.pairwise(path)):
        raise ValueError("Disconnected cascade")
    return SimpleNamespace(
        mode="P_DCO",
        target=target,
        gate=gate,
        target_first=not upper,
        intermediates=between,
        reference_spin=path[0].spin_initial,
    )


def source(job, width):
    spin = job.reference_spin
    return np.diag(initial_population(spin, spin * width))


def joint_yields(job, angle, rho, phi):
    perpendicular = (EQUATOR, math.radians(phi))
    return np.array(
        [
            joint_channels(job, angle, rho, a, b).sum()
            for a, b in ((BACK, perpendicular), (perpendicular, BACK))
        ]
    )


def polarization(job, delta, width=SIGMA_RATIO):
    parallel, transverse = single_channels(job, math.atan(delta), source(job, width), (EQUATOR, 0))
    return (parallel - transverse) / (parallel + transverse)


def responses(job, width=SIGMA_RATIO):
    # Rows N,D. Columns multiply 1,delta,delta^2 (common 1+delta^2 cancels).
    # At a 90-degree ring only cos(2 phi), cos(4 phi) and the constant survive.
    rho = source(job, width)
    basis = {}
    for phi in PHIS:
        dipole, equal, quadrupole = (
            joint_yields(job, angle, rho, phi) for angle in (0, math.pi / 4, EQUATOR)
        )
        basis[str(phi)] = np.column_stack((dipole, 2 * equal - dipole - quadrupole, quadrupole))
    basis["uniform"] = (basis["0"] + 2 * basis["45"] + basis["90"]) / 4
    return basis


def ratio(basis, delta):
    numerator, denominator = basis @ [1, delta, delta**2]
    if min(numerator, denominator) <= 0:
        raise ValueError("Nonpositive intensity")
    return numerator / denominator


def roots(basis, observed):
    coeff = basis[0] - observed * basis[1]
    if abs(coeff[2]) < 1e-14:
        raise ValueError("Check the pure E2 endpoint")
    solutions = np.roots(coeff[::-1])
    real = sorted(float(z.real) for z in solutions if abs(z.imag) < 1e-10)
    for delta in real:
        if abs(ratio(basis, delta) - observed) > 1e-10:
            raise ValueError("Root fails forward substitution")
    return real


def azimuth_bounds(values):
    """Extrema of the azimuth polynomial on x=cos(2 phi) in [-1,1]."""
    right, middle, left = values
    quadratic = (right + left) / 2 - middle
    linear = (right - left) / 2
    extrema = [left, right]
    if abs(linear) < 2 * abs(quadratic):
        extrema.append(middle - linear**2 / (4 * quadratic))
    return min(extrema), max(extrema)


def bracket_check(bases, threshold):
    """Certify two roots for any common nonnegative weighting of detector pairs."""
    samples = np.stack([bases[str(phi)] for phi in PHIS])
    constant, linear, quadratic = map(azimuth_bounds, samples[:, 1, :].T)
    margin = 4 * constant[0] * quadratic[0] - max(map(abs, linear)) ** 2
    if min(constant[0], quadratic[0], margin) <= 0:
        raise ValueError("D(delta,phi) positivity not established")
    residual = samples[:, 0, :] - R_OBS * samples[:, 1, :]
    bounds = []
    for delta, sign in ((-6, 1), (-threshold, -1), (-1, -1), (0, 1)):
        low, high = azimuth_bounds(residual @ [1, delta, delta**2])
        if min(sign * low, sign * high) <= 0:
            raise ValueError(f"Root bracket lacks a common sign at {delta}")
        bounds.append([delta, low, high])
    return bounds


def branch_test(delta_s, displacement, delta_t):
    """One closed line through the reported marginal errors, with no probability law."""
    tw = TO_TW1[0], TO_TW1[1] - 10.6 * displacement
    sp = TO_SP[0], TO_SP[1] + 5.3 * displacement
    ref = IN_BAND[0], IN_BAND[1] + 5.3 * displacement
    percentages = [tw[1], sp[1], ref[1]]
    if not math.isclose(sum(percentages), 100) or min(percentages) <= 0:
        raise ValueError("Invalid photon branches")
    ft, fs = map(branches.e2_fraction, (delta_t, delta_s))
    rt = branches.e2_ratio(tw, ref) * ft
    rs = branches.e2_ratio(sp, ref) * fs
    mt = branches.pure_m1_ratio(tw, ref) * (1 - ft)
    ms = branches.pure_m1_ratio(sp, ref) * (1 - fs)
    return {
        "k": displacement,
        "Br_percent_T_S_in": percentages,
        "delta_T": delta_t,
        "delta_S": delta_s,
        "f_S": fs,
        "D12": rt / rs,
        "R1_T": mt,
        "R2_T": rt,
        "R1_S": ms,
        "R2_S": rs,
        "S_below_printed_limits": bool(ms <= 0.54 and rs <= 0.53),
        "T_inside_printed_margins": bool(abs(mt - 0.18) <= 0.09 and abs(rt - 0.69) <= 0.35),
    }


def equal_k(delta_s, delta_t):
    # Solve A*(68.2 - 10.6*k) = f_S*(18.2 + 5.3*k).
    a = (TO_SP[0] / TO_TW1[0]) ** 5 * branches.e2_fraction(delta_t)
    fs = branches.e2_fraction(delta_s)
    return (a * TO_TW1[1] - fs * TO_SP[1]) / (10.6 * a + 5.3 * fs)


def gate_cases():
    target = Transition(12, 11)
    through_1651 = Transition(11, 10, delta=0.58)
    through_1550 = Transition(9, 8, delta=0.44)
    return {
        "1147.8_via_1651.4": cascade(target, e2(10), through_1651),
        "1249.0_direct": cascade(target, e2(11)),
        "542.1_via_1249.0_1550.1": cascade(target, e2(8), e2(11), through_1550),
        "1044.2_via_1651.4_QB1": cascade(target, e2(4), through_1651, e2(10), e2(8), e2(6)),
        "1269.0_upper_ideal_separation": cascade(target, e2(14), upper=True),
    }


def controls():
    # Only 1147.8 has its specific example gate identified here (SI Fig. 4b).
    # All mixed control deltas were inferred using overlapping R/P data.
    checks = [
        (1007.4, cascade(Transition(5, 4, ("E1",)), e2(4)), 1044.2, 0, 0.48, 0.03, 0.46),
        (1147.8, cascade(e2(10), e2(4), e2(8), e2(6)), 1044.2, 0, 0.98, 0.03, 0.46),
        (1055.9, cascade(e2(12), e2(14), upper=True), 1269.0, 0, 0.93, 0.09, None),
        (
            1522.2,
            cascade(Transition(12, 11), e2(10), Transition(11, 10, delta=-1.52)),
            1147.8,
            -2.5,
            0.34,
            0.05,
            0.14,
        ),
        (
            1579.8,
            cascade(Transition(10, 9), e2(8), Transition(9, 8, delta=-1.44)),
            542.1,
            -2.1,
            0.30,
            0.05,
            0.18,
        ),
        (1399.8, cascade(Transition(11, 10), e2(10)), 1147.8, -1.52, 0.24, 0.01, 0.15),
        (1651.4, cascade(Transition(11, 10), e2(10)), 1147.8, 0.58, 1.21, 0.06, -0.59),
        (1349.0, cascade(Transition(13, 12), e2(12)), 1383.0, -1.04, 0.32, 0.02, 0.14),
        (1678.0, cascade(Transition(13, 12), e2(12)), 1383.0, -0.56, 0.22, 0.01, 0.05),
        (445.0, cascade(Transition(11, 10), e2(10)), 1154.6, -0.12, 0.41, 0.03, -0.19),
    ]
    result = {}
    for energy, job, gate, delta, observed, error, pol in checks:
        r = {phi: ratio(b, delta) for phi, b in responses(job).items()}
        result[str(energy)] = {
            "gate_keV": gate,
            "delta": delta if len(job.target.multipoles) == 2 else None,
            "R": observed,
            "dR": error,
            "P": pol,
            "predicted_R": r,
            "predicted_P90_singles": polarization(job, delta),
        }
    if abs(result["1147.8"]["predicted_R"]["uniform"] - 1) > 1e-12:
        raise ValueError("Stretched E2 control failed")
    return result


def compare_reference(job, basis, solutions):
    """Check the main path by independent 9j recoupling at both model roots."""
    t = reference.Transition
    populations = reference.gaussian(12, 12 * SIGMA_RATIO)
    gate = t.pure(10, 8, "E", 2)
    between = (t.mixed(11, 10, 0.58),)
    largest_error = 0
    for delta in [*solutions, 2.0]:
        first = t.mixed(12, 11, delta)
        total = np.zeros(2)
        for i in range(9):
            b = (EQUATOR, 2 * math.pi * i / 9)
            for j, directions in enumerate(((BACK, b), (b, BACK))):
                total[j] += reference.joint(populations, first, gate, *directions, between=between)
        ref_pol = reference.singles(populations, first, EQUATOR).polarization
        largest_error = max(
            largest_error,
            abs(total[0] / total[1] - ratio(basis, delta)),
            abs(ref_pol - polarization(job, delta)),
        )
    if largest_error > 1e-10:
        raise ValueError("Density matrix and 9j calculations disagree")
    return largest_error


def run():
    hashes, baseline = verify_inputs()
    cases = gate_cases()
    main = cases["1147.8_via_1651.4"]
    basis = responses(main)["uniform"]
    large, small = roots(basis, R_OBS)
    center_t = branches.DELTA_TO_TW1[12]
    stress_t = center_t + 0.7
    tests = {}
    for label, delta in (("large", large), ("small", small)):
        tests[label] = {
            "P90_singles": polarization(main, delta),
            "equal_k_at_delta_T_center": equal_k(delta, center_t),
            "central": branch_test(delta, 0, center_t),
            "shift_Br_only": branch_test(delta, 1, center_t),
            "previous_stress": branch_test(delta, 1, stress_t),
        }
    witness = tests["large"]["shift_Br_only"]
    if not (
        witness["D12"] < 1
        and witness["S_below_printed_limits"]
        and witness["T_inside_printed_margins"]
        and tests["large"]["central"]["D12"] > 1
        and tests["small"]["shift_Br_only"]["D12"] > 1
    ):
        raise ValueError("Recheck the ordering and both printed ratio checks")
    f_threshold = witness["R2_T"] / (witness["R2_S"] / witness["f_S"])
    threshold = math.sqrt(f_threshold / (1 - f_threshold))
    cross = branch_test(large, tests["large"]["equal_k_at_delta_T_center"], center_t)
    if not math.isclose(cross["D12"], 1, abs_tol=1e-12):
        raise ValueError("Branch displacement threshold failed")
    sensitivity = {}
    all_phi = []
    for label, job in cases.items():
        sensitivity[label] = {}
        for width in (0.30, SIGMA_RATIO, 0.40):
            bases = responses(job, width)
            all_phi.append(bracket_check(bases, threshold))
            sensitivity[label][str(width)] = {
                phi: {"roots_R041": roots(b, R_OBS), "R_minus2": ratio(b, -2), "R_plus2": ratio(b, 2)}
                for phi, b in bases.items()
            }
    envelopes = np.array(all_phi)
    extrema = np.column_stack(
        (envelopes[0, :, 0], envelopes[:, :, 1].min(axis=0), envelopes[:, :, 2].max(axis=0))
    )
    # A common, corrected denominator weight is essential for this two-line diagnostic.
    leakage = {}
    for label, delta in (
        ("old_example", -2),
        ("equal_at_k1", -threshold),
        ("equal_at_old_stress", -baseline["spin12_stress_equal_strength_abs_delta_SP"]),
    ):
        clean = ratio(basis, delta)
        leakage[label] = {
            "delta_S": delta,
            "clean_R": clean,
            "denominator_fraction_1269": (R_OBS - clean) / (R_NEIGHBOR - clean),
            "fraction_if_R1269_low_high": [
                (R_OBS - clean) / (r - clean) for r in (R_NEIGHBOR - 0.09, R_NEIGHBOR + 0.09)
            ],
        }
    return {
        "question": "KR82-TW2: can 1271.1 keV reverse D12? Conditional existence test, not a fit.",
        "date": "2026-12-19",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "inputs_sha256": hashes,
        "versions": {
            "python": sys.version.split()[0],
            "numpy": np.__version__,
            "scipy": scipy.__version__,
            "sympy": sympy.__version__,
        },
        "sources": {
            "2025": "10.1103/PhysRevC.111.L061301 Table I, Figs. 1-2; SI pp. 3-6, 11, 13-17, 19-20",
            "2026": "10.1103/wwpf-ytv4 pp. 2, 4-5, 7: same acquisition, 1007.4 and 445.0 controls",
            "method": "Droste 1996 pp. 519-522 Eqs. 1-7, 12-19; Starosta 1999 p. 17 n. 1",
        },
        "published": {
            "energies_keV_T_S_in": [TO_TW1[0], TO_SP[0], IN_BAND[0]],
            "Br_percent": [TO_TW1[1], TO_SP[1], IN_BAND[1]],
            "dBr_points": [10.6, 5.3, 5.3],
            "delta_T": center_t,
            "delta_T_errors": [-0.9, 0.7],
            "R_T": [0.34, 0.05],
            "P_T": [0.14, 0.06],
            "R_S": [R_OBS, DR],
            "P_S": None,
            "delta_S": None,
            "R_in": [0.93, 0.09],
            "R_1269": [R_NEIGHBOR, 0.09],
            "E2_gate_keV_for_S": None,
            "R1_R2_T": [[0.18, 0.09], [0.69, 0.35]],
            "R1_R2_S_upper": [0.54, 0.53],
        },
        "assumptions": [
            "Point detectors, target 157 gate 90 over target 90 gate 157, matched pair efficiencies.",
            "Gaussian sigma/J=0.35 on first observed emitter. J=14 for upper gate; 0.30 and 0.40 are stress cases.",
            "Intermediate mixing for 1651.4, 1550.1 and 1399.8 keV fixed at +0.58, +0.44 and -1.52.",
            "Uniform azimuth averages the yields. P90 is the ungated singles proxy, not the actual polarimeter.",
            "E2/M1 Droste emission phase. No event counts, gate windows, covariance or response templates.",
            "R1 in mu_N^2/(e^2 b^2), R2 dimensionless. Ratio checks reuse branch inputs, not independent data.",
            "Br displacement k follows (-10.6,+5.3,+5.3) percentage points. No joint likelihood.",
            "Only the 1147.8 control has its gate identified here by a published example (SI Fig. 4b).",
            "The leakage check transfers R1269 to the same gate and changes only DCO, not Br.",
            "The conditional rho bounds require exact three-way closure and jointly propagated standard errors.",
        ],
        "main_gate": "1147.8_via_1651.4",
        "ND_rows_coeff_1_delta_delta2": basis.tolist(),
        "roots_at_reported_R_and_margins": {
            str(round(r, 2)): roots(basis, r) for r in (R_OBS - DR, R_OBS, R_OBS + DR)
        },
        "comparison": tests,
        "equal_abs_delta_S_at_shift_Br_only": threshold,
        "D12_if_large_root_at_R_margins_k1": [
            branch_test(roots(basis, r)[0], 1, center_t)["D12"] for r in (R_OBS - DR, R_OBS + DR)
        ],
        "phi_certificate_delta_min_max_N_minus_041D": extrema.tolist(),
        "rho_SP_in_if_closed_exact_quoted_sd": (10.6**2 - 2 * 5.3**2) / (2 * 5.3**2),
        "rho_SP_in_lower_if_closed_sd_round_to_tenth": (10.55**2 - 2 * 5.35**2) / (2 * 5.35**2),
        "previous_stress_equal_abs_delta_S": baseline["spin12_stress_equal_strength_abs_delta_SP"],
        "central_lower_bound_D12": baseline["TW2_branch_comparison"][12]["factor_times_f_TW1"],
        "central_pure_M1_R1_S": branches.pure_m1_ratio(TO_SP, IN_BAND),
        "central_pure_E2_R2_S": branches.e2_ratio(TO_SP, IN_BAND),
        "leakage_if_R1269_transfers": leakage,
        "controls": controls(),
        "gate_sigma_over_J_phi_deg": sensitivity,
        "max_abs_9j_difference_R_or_P": compare_reference(main, basis, [large, small]),
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, allow_nan=False))

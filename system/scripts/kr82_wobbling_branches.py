"""Reproduce the 82Kr branch comparison from PRC 111, L061301 and its supplement.

Run from any directory. The JSON on stdout contains derived quantities, not new
measurements. Published branching percentages are treated as photon fractions.
"""

import hashlib
import json
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ARCHIVE = Path("raw/papers/gpt/query/20261208-pado-se-response")
PDFS = {
    "rajbanshi-2025-82kr-article.pdf": "f2f4f7d0c0f4b38e7bb1f55f3e6675da4f3b581e1b2a5994bcd33f48648a7db3",
    "rajbanshi-2025-82kr-supplement.pdf": "155a31894ca99620e11734af05f00b565c255a184ae075ec30e5e3354575d25f",
}

# SI Table II, pp. 19–20. The subscripts are internal to this level scheme.
QB1 = {8: 3462.2, 10: 4610.0, 12: 5993.0, 14: 7487.3, 16: 8960.3}
TW1 = {9: 4896.5, 11: 6010.2, 13: 7342.2, 15: 8724.2}
SP = {9: 5012.3, 11: 6261.4, 13: 7671.2, 15: 9187.3}
TW2 = {10: 6476.4, 12: 7532.4, 14: 8801.3}

# From TW2 to TW1, SP and TW2 respectively. Each pair is (keV, percent).
# A missing entry denotes no tabulated branch, not a measured zero.
BRANCHES = {
    10: ((1579.8, 57.2), (1464.2, 42.8), None),
    12: ((1522.2, 68.2), (1271.1, 18.2), (1055.9, 13.6)),
    14: ((1459.0, 48.2), (1130.0, 26.2), (1269.0, 25.6)),
}
DELTA_TO_TW1 = {10: -2.1, 12: -2.5}


def e2_fraction(delta):
    return delta**2 / (1 + delta**2)


def e2_ratio(branch, reference):
    """Ratio for pure E2 photons, before applying the two mixing fractions."""
    energy, percent = branch
    ref_energy, ref_percent = reference
    return percent / ref_percent * (ref_energy / energy)**5


def pure_m1_ratio(branch, reference):
    """M1 to in-band E2 strength ratio in mu_N^2/(e^2 b^2) for a pure M1 exit."""
    energy, percent = branch
    ref_energy, ref_percent = reference
    rate_ratio = 1.2251867220e13 / 1.7583661766e13
    return rate_ratio * (percent / ref_percent) * (ref_energy / 1000)**5 / (energy / 1000)**3


def strength_times_lifetime(energy_kev, photon_fraction):
    """B(E2) in downward W.u. times mean life in fs, neglecting conversion."""
    weisskopf_fm4 = (3 / 5)**2 * (1.2 * 82**(1 / 3))**4 / (4 * math.pi)
    rate = 1.2251867220e9 * (energy_kev / 1000)**5 * weisskopf_fm4
    return photon_fraction * 1e15 / rate


def run():
    for filename, expected in PDFS.items():
        if hashlib.sha256((ROOT / ARCHIVE / filename).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Unexpected input version: {filename}")
    comparisons = {}
    for spin, (to_tw1, to_sp, intraband) in BRANCHES.items():
        paths = [(to_tw1, TW1[spin - 1]), (to_sp, SP[spin - 1])]
        if intraband:
            paths.append((intraband, TW2[spin - 2]))
        if not math.isclose(sum(branch[1] for branch, _ in paths), 100):
            raise ValueError(f"Branch normalization failed for spin {spin}")
        # Check transition identity against level energies, allowing the
        # published rounding and centroid differences. Do not refit energies.
        residuals = [round(TW2[spin] - final - branch[0], 1) for branch, final in paths]
        if max(map(abs, residuals)) > 1.0:
            raise ValueError(f"Check level mapping for spin {spin}")
        factor = e2_ratio(to_tw1, to_sp)
        comparisons[spin] = {
            "level_minus_gamma_residuals_keV": residuals,
            "pure_E2_factor": factor,
            "factor_times_f_TW1": (
                factor * e2_fraction(DELTA_TO_TW1[spin]) if spin in DELTA_TO_TW1 else None
            ),
        }

    to_tw1, to_sp, intraband = BRANCHES[12]
    fraction = e2_fraction(DELTA_TO_TW1[12])
    r2 = e2_ratio(to_tw1, intraband) * fraction
    r1 = pure_m1_ratio(to_tw1, intraband) * (1 - fraction)
    # Table I footnotes d, e and g. Check both powers against the reported ratios.
    if abs(r2 - 0.69) > 0.005 or abs(r1 - 0.18) > 0.005:
        raise ValueError("TW2 ratios for the 1522.2 keV branch disagree with Table I")
    # Stress point from the quoted marginal errors, preserving the 100% sum.
    # It is not a joint confidence limit. No likelihood for the branches is given.
    low = to_tw1[1] - 10.6
    high = to_sp[1] + 5.3
    if not math.isclose(low + high + intraband[1] + 5.3, 100):
        raise ValueError("Stress point does not close")
    stress = e2_ratio((to_tw1[0], low), (to_sp[0], high)) * e2_fraction(-2.5 + 0.7)
    # A hypothetical SP mixing amplitude, not inferred from the DCO measurement.
    reversed_ratio = stress / e2_fraction(2)
    if reversed_ratio >= 1:
        raise ValueError("Counterexample no longer reverses the E2 ordering")
    product = strength_times_lifetime(to_tw1[0], to_tw1[1] / 100 * fraction)
    # TW1 11+ -> QB1 10+ is 16.0 W.u. in Table I. The multipliers are
    # comparison scales only, with no rotational geometry correction.
    control = strength_times_lifetime(1147.8, 1) / 1061
    if not 17.0 <= control <= 19.6:
        raise ValueError("Unit check against the measured QB1 strength failed")
    return {
        "doi": "10.1103/PhysRevC.111.L061301",
        "archive": str(ARCHIVE),
        "pdf_sha256": PDFS,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "odd_spin_energy_gap_keV": {
            label: {i: round(energy - (QB1[i - 1] + QB1[i + 1]) / 2, 2) for i, energy in band.items()}
            for label, band in (("TW1", TW1), ("SP", SP))
        },
        "TW2_same_spin_gap_keV": {i: round(energy - QB1[i], 1) for i, energy in TW2.items()},
        "TW2_branch_comparison": comparisons,
        "spin12_R1_muN2_per_e2b2": r1,
        "spin12_R2": r2,
        "spin12_R1_to_SP_pure_M1_ceiling_muN2_per_e2b2": pure_m1_ratio(to_sp, intraband),
        "spin12_R2_to_SP_pure_E2_ceiling": e2_ratio(to_sp, intraband),
        "spin12_stress_factor_times_f_TW1": stress,
        "spin12_stress_equal_strength_abs_delta_SP": math.sqrt(stress / (1 - stress)),
        "spin12_stress_ratio_at_abs_delta_SP_2": reversed_ratio,
        "QB1_1147_8_strength_Wu": control,
        "TW2_1522_2_strength_times_mean_life_Wu_fs": product,
        "spin12_mean_life_fs_at_16_and_32_Wu": [product / 16, product / 32],
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, allow_nan=False))

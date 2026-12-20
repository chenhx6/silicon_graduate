"""Parameterize the 82Kr 214.8+1180.1 -> 1395.2 summing ambiguity.

The Goswamy table gives marginal gamma intensities and an energy-compatible
candidate cascade. It does not publish the single-detector summing fraction
of the 1395.2-keV peak. This script keeps that fraction explicit and reports
the resulting direct-1395.2 area range. It is an identifiability audit, not a
fit to event-level spectra.
"""

from hashlib import sha256
from pathlib import Path
import json
import math

ROOT = Path(__file__).resolve().parents[2]
GOSWAMY = ROOT / "raw/papers/gpt/query/20261219-kr82-2172/history/goswamy.xml"
GOSWAMY_SHA256 = "87938696ffe54bf43a64d5a1b4355701261cc53aae642afab0a01504adcc032e"

OBSERVED = {
    "weak_214_8": (0.013, 0.005),
    "intermediate_1180_1": (0.129, 0.005),
    "peak_1395_2": (0.014, 0.002),
}


def check_source():
    digest = sha256(GOSWAMY.read_bytes()).hexdigest()
    if digest != GOSWAMY_SHA256:
        raise ValueError("Goswamy XML hash changed")
    return digest


def direct_area(peak_area, summing_fraction):
    if not 0 <= summing_fraction <= 1:
        raise ValueError("summing fraction must lie in [0, 1]")
    return peak_area * (1 - summing_fraction)


def run():
    source_sha256 = check_source()
    peak, peak_error = OBSERVED["peak_1395_2"]
    weak, weak_error = OBSERVED["weak_214_8"]
    fractions = (0.0, 0.25, 0.50, 0.75, 0.90, 0.99)
    conditional_grid = []
    for fraction in fractions:
        direct = direct_area(peak, fraction)
        conditional_grid.append({
            "summing_fraction_of_observed_1395": fraction,
            "direct_1395_2_intensity": direct,
            "summing_component_intensity": peak - direct,
            "I214_8_over_direct_I1395_2": None if direct == 0 else weak / direct,
        })

    observed_range = [peak - peak_error, peak + peak_error]
    weak_range = [max(0.0, weak - weak_error), weak + weak_error]
    direct_range = [0.0, observed_range[1]]
    ratio_lower = weak_range[0] / direct_range[1]

    return {
        "source_sha256": source_sha256,
        "source": "Goswamy 1994 Table I intensity scale I(776.5)=100(1)",
        "observed_intensities": OBSERVED,
        "energy_closure_keV": {
            "214.8_plus_1180.1_minus_1395.2": 214.8 + 1180.1 - 1395.2,
            "214.8_plus_1180.1_plus_776.5_minus_2172": 214.8 + 1180.1 + 776.5 - 2172.0,
        },
        "conditional_summing_fraction_grid": conditional_grid,
        "marginal_identifiability": {
            "observed_1395_range_from_printed_error": observed_range,
            "nonnegative_direct_1395_range_with_unknown_summing": direct_range,
            "weak_214_8_range_from_printed_error": weak_range,
            "conditional_lower_bound_I214_8_over_direct_I1395_2": ratio_lower,
            "upper_bound_I214_8_over_direct_I1395_2": "unbounded as direct_1395_2 -> 0",
        },
        "scope": [
            "Energy closure and marginal-area identifiability only",
            "No coincidence efficiency, gate width, event count or peak fit is inferred",
            "The summing fraction is a nuisance parameter, not an estimated result",
        ],
        "decision": "The published marginal intensities do not identify the direct 1395.2-keV area or a unique branch ratio.",
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, ensure_ascii=False, allow_nan=False))

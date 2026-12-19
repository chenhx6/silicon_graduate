"""Test what two branches of the 1468.4 keV state of 135Nd can determine.

Energies are in keV and intensities use the common scale of Lv et al. Table I.
The real two-state rotation is a test of identifiability, not a fit to the QTR
basis or a determination of an experimental mixing probability.
"""

import hashlib
import json
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PAPERS = ROOT / "raw/papers/gpt/query"
INPUTS = {
    "20261209-pr135-gate-calibration/evidence/lv-2025-nd135-author-manuscript.pdf":
        "a547df2ecb34e72658fb7bde038f405726869d4767263a5f1dddff21f7e226c4",
    "20261219-nd135-versions/lv-2025-nd135-jyvaskyla-accepted.pdf":
        "d1cfd0c1336f19b8ff18161be0ba6ff123fcb1c273b2dc780bb38ee0d0012dec",
}


def branch_ratio(tip_intensity, d1_intensity, tip_energy, d1_energy):
    return tip_intensity / d1_intensity * (d1_energy / tip_energy)**5


def inverse_example(ratio, sin_squared, sign):
    """Invert the orthogonal final-state rotation for either relative sign."""
    sine = math.sqrt(sin_squared)
    cosine = math.sqrt(1 - sin_squared)
    tip = sign * math.sqrt(ratio)
    d1 = 1.0
    initial_a = cosine * tip + sine * d1
    initial_b = -sine * tip + cosine * d1
    squared_norm = initial_a**2 + initial_b**2
    predicted_tip = cosine * initial_a - sine * initial_b
    predicted_d1 = sine * initial_a + cosine * initial_b
    recovered = (predicted_tip / predicted_d1)**2
    if not math.isclose(recovered, ratio) or not math.isclose(squared_norm, 1 + ratio):
        raise ValueError("The example must preserve both observed strengths")
    return {
        "assumed_sin_squared": sin_squared,
        "relative_sign": sign,
        "amplitude_to_B_over_A": initial_b / initial_a,
        "fraction_of_intrinsic_strength_to_A": initial_a**2 / squared_norm,
        "recovered_ratio": recovered,
    }


def run():
    for path, digest in INPUTS.items():
        if hashlib.sha256((PAPERS / path).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Unexpected source version: {path}")
    # The last three rows of Table I are the same in both author copies.
    value = branch_ratio(1.2, 1.5, 751.8, 907.9)
    if abs(value - 2.0) > 0.5:
        raise ValueError("Check the branch orientation and the quoted ratio")
    return {
        "doi": "10.1103/PhysRevC.111.054304",
        "pdf_sha256_relative_to_query": INPUTS,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "B_E2_TiP1_over_D1": value,
        "opposite_marginal_endpoints": [
            branch_ratio(1.1, 1.7, 752.1, 907.6),
            branch_ratio(1.3, 1.3, 751.5, 908.2),
        ],
        "intensity_ratio_at_equal_B_E2": (751.8 / 907.9)**5,
        "single_amplitude_required_sin_squared": 1 / (1 + value),
        "examples": [
            inverse_example(value, fraction, sign)
            for fraction in (0.2, 0.3)
            for sign in (1, -1)
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, allow_nan=False))

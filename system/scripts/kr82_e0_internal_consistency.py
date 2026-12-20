"""Internal consistency audit for the 2171.7-keV E0 evaluation row.

The audit compares B(E2) implied by the tabulated X and rho^2 with B(E2)
implied by the tabulated half-life, a stated photon branch, and the E2 rate.
It does not repair the evaluation or select an input card.
"""

from hashlib import sha256
from pathlib import Path
import json
import math

ROOT = Path(__file__).resolve().parents[2]
E0_XML = ROOT / "raw/papers/gpt/query/20261219-kr82-2172/e0/kibedi-2022.xml"
E0_SHA256 = "7fe70344b9d0e01bd8f9b5d036843be4bb12ff21e0911c2f122957b6d5eee51d"
BRANCH_SOURCE = ROOT / "raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2021-82kr-critical-point.pdf"
BRANCH_SHA256 = "8d5b5141396cc82b519d570354eb597883a4259a3278cb321f8290c929f512c4"

R4_FM4 = (1.2 * 82 ** (1 / 3)) ** 4
RATE = 1.225e9
E2_KEV = 1395.1

EVALUATION = {
    "half_life_ps": 1500.0,
    "half_life_minus_ps": 900.0,
    "half_life_plus_ps": 700.0,
    "X": 0.083,
    "dX": 0.021,
    "milli_rho2": 0.013,
    "d_milli_rho2": 0.008,
}


def check_hashes():
    e0 = sha256(E0_XML.read_bytes()).hexdigest()
    if not e0.startswith(E0_SHA256):
        raise ValueError("Kibedi 2022 XML hash changed")
    branch = sha256(BRANCH_SOURCE.read_bytes()).hexdigest()
    if branch != BRANCH_SHA256:
        raise ValueError("Rajbanshi 2021 source hash changed")
    return {"kibedi_2022_xml": e0, "rajbanshi_2021_pdf": branch}


def b_from_half_life(half_life_ps, photon_branch):
    return math.log(2) * photon_branch / (
        RATE * (E2_KEV / 1000) ** 5 * half_life_ps * 1e-12
    )


def run():
    hashes = check_hashes()
    rho2 = EVALUATION["milli_rho2"] * 1e-3
    b_from_x_rho = rho2 * R4_FM4 / EVALUATION["X"]
    scenarios = {}
    for label, branch in {"Brussermann_input": 0.873, "Rajbanshi2021_in_beam": 0.995}.items():
        b_from_tau = b_from_half_life(EVALUATION["half_life_ps"], branch)
        implied_half_life_ps = (
            math.log(2) * branch / (RATE * (E2_KEV / 1000) ** 5 * b_from_x_rho) * 1e12
        )
        implied_X = rho2 * R4_FM4 / b_from_tau
        scenarios[label] = {
            "photon_branch": branch,
            "B_E2_from_1_5_ns_e2_fm4": b_from_tau,
            "B_E2_from_X_and_rho2_e2_fm4": b_from_x_rho,
            "ratio_tabulated_over_tau_derived": b_from_x_rho / b_from_tau,
            "half_life_ps_implied_by_X_rho_B_E2": implied_half_life_ps,
            "X_implied_by_1_5_ns_and_rho2": implied_X,
        }

    return {
        "source_hashes": hashes,
        "inputs": {"evaluation": EVALUATION, "R4_fm4": R4_FM4, "E2_keV": E2_KEV, "rate": RATE},
        "scenarios": scenarios,
        "decision": "The 2022 row is not self-explaining from the public table. X/rho2 and half-life/branch inputs imply different B(E2) scales, so the hidden evaluation input or state mapping remains unresolved.",
        "scope": [
            "Deterministic internal consistency check only",
            "No covariance or Monte Carlo re-evaluation",
            "No replacement of the published evaluation value",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, ensure_ascii=False, allow_nan=False))

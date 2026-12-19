"""Conditional same-spin B(M1) bounds for the two 143Eu dipole bands."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2014-143eu-article.pdf"
EXPECTED = "4cc410dfadea231ad55d94b35a247e91006a58b876d31cc69ae82ecc80f7931d"


def run():
    digest = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    if digest != EXPECTED:
        raise ValueError("143Eu source hash changed")
    db2_center = 2.93
    db2_low = 2.93 - 0.45
    db1_lower = 0.48
    tau_db1_upper = 1.22
    product_db1 = db1_lower * tau_db1_upper
    # B(M1) proportional to 1/tau under the fixed transition and branch contract.
    tau_for_delta_2 = product_db1 / (db2_center - 2.0)
    return {
        "input_sha256": digest,
        "same_spin": "43/2",
        "DBII_BM1_center_muN2": db2_center,
        "DBII_BM1_low_endpoint_muN2": db2_low,
        "DBI_BM1_lower_muN2": db1_lower,
        "DBI_tau_upper_ps": tau_db1_upper,
        "conditional_delta_B_upper_muN2": db2_center - db1_lower,
        "DBI_B_tau_product_muN2_ps": product_db1,
        "tau_DB1_for_delta_2_muN2_ps": tau_for_delta_2,
        "scope": "conditional bound under the published branch, mixing and side-feeding contract. No new lifetime fit.",
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, ensure_ascii=False))

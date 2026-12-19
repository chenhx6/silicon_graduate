"""Energy-closure checks for the 82Br weak-line alternatives near 2172 keV."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "raw/papers/gpt/query/20261219-kr82-2172/history/goswamy.xml"
EXPECTED = "87938696ffe54bf43a64d5a1b4355701261cc53aae642afab0a01504adcc032e"


def run():
    digest = hashlib.sha256(INPUT.read_bytes()).hexdigest()
    if digest != EXPECTED:
        raise ValueError("Goswamy input hash changed")
    observed = {"weak_214_8": 214.8, "intermediate_1180_1": 1180.1, "direct_1395_2": 1395.2, "downstream_776_5": 776.5, "level_2172": 2172.0}
    alternatives = {
        "direct_1395_to_776": {
            "sum_keV": observed["direct_1395_2"] + observed["downstream_776_5"],
            "residual_keV": observed["direct_1395_2"] + observed["downstream_776_5"] - observed["level_2172"],
        },
        "214_8_plus_1180_1_to_776": {
            "sum_keV": observed["weak_214_8"] + observed["intermediate_1180_1"] + observed["downstream_776_5"],
            "residual_keV": observed["weak_214_8"] + observed["intermediate_1180_1"] + observed["downstream_776_5"] - observed["level_2172"],
        },
        "214_8_plus_1180_1_vs_1395_2": {
            "sum_keV": observed["weak_214_8"] + observed["intermediate_1180_1"],
            "residual_keV": observed["weak_214_8"] + observed["intermediate_1180_1"] - observed["direct_1395_2"],
        },
    }
    return {"input_sha256": digest, "observed_keV": observed, "alternatives": alternatives, "scope": "energy closure only, no peak-area or coincidence-efficiency inference"}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, ensure_ascii=False))

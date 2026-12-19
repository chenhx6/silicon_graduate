"""Audit near-energy 135Nd gate/transition identities across 2019, 2021, erratum, and 2025 sources."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INPUTS = {
    "lv2019_vor": "raw/papers/gpt/query/20261121-135nd-chirality-version/lv-2019-135nd-024314-vor.pdf",
    "lv2021_tip": "raw/papers/2021_Lv et al_Tilted precession bands in Nd 135.pdf",
    "erratum": "raw/papers/gpt/query/20261219-nd135-erratum/lv-2021-019901.pdf",
    "lv2025_author": "raw/papers/gpt/query/20261209-pr135-gate-calibration/evidence/lv-2025-nd135-author-manuscript.pdf",
    "lv2025_accepted": "raw/papers/gpt/query/20261219-nd135-versions/lv-2025-nd135-jyvaskyla-accepted.pdf",
}


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def closure(parent: float, gamma: float, daughter: float) -> float:
    return parent - gamma - daughter


def main() -> dict:
    hashes = {name: sha(path) for name, path in INPUTS.items()}
    rows = [
        {"label": "2021 TiP1 15/2- -> 13/2- TiP1", "parent": 1127.1, "gamma": 410.2, "daughter": 716.9},
        {"label": "2021 TiP1 15/2- -> 13/2- D1", "parent": 1127.1, "gamma": 566.8, "daughter": 560.3},
        {"label": "2021 alternate 1836 -> 1270", "parent": 1836.0, "gamma": 566.0, "daughter": 1270.0},
        {"label": "2019/erratum D1 1269.8 -> 560.5", "parent": 1269.8, "gamma": 709.3, "daughter": 560.5},
        {"label": "2019/2021 alternate 1269.3 -> 560.4", "parent": 1269.3, "gamma": 708.9, "daughter": 560.4},
        {"label": "2025 new state -> TiP1", "parent": 1468.4, "gamma": 751.8, "daughter": 716.6},
        {"label": "2025 new state -> D1", "parent": 1468.4, "gamma": 907.9, "daughter": 560.5},
    ]
    for row in rows:
        row["closure_residual_keV"] = closure(row["parent"], row["gamma"], row["daughter"])
    return {
        "question": "135Nd near-line gate identity and erratum propagation",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "input_sha256": hashes,
        "near_line_separations_keV": {"566.8_vs_566.0": 0.8, "709.3_vs_708.9": 0.4},
        "same_parent_gate_sum_keV": {"566.0_plus_709.3": 1275.3, "566.8_plus_708.9": 1275.7},
        "erratum_facts": {
            "D1_709_3_keV": "unchanged",
            "D3_566_2_to_566_0_keV": True,
            "D6_841_4_to_841_2_keV": True,
            "D6_998_1_to_997_5_keV": True,
            "D6_new_lines_keV": [558.9, 953.2],
        },
        "rows": rows,
        "interpretation_boundary": [
            "All listed energy closures are consistent at printed precision.",
            "The 566.0/566.8 and 708.9/709.3 pairs are distinct printed lines with separations below or near typical unresolved gate-scale concerns.",
            "No public gate widths, peak-shape covariance, or transfer weights were used, so contamination fractions are not inferred.",
            "The 751.8/907.9 ratio remains conditional on comparable response and pure-E2 assignments.",
            "The DOI fetch for the 2025 final publication reused the archived author manuscript, so it added no independent final-layout evidence.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(main(), ensure_ascii=False, indent=2))

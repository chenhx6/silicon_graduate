"""Cross-check two paired E2 branches in 82Kr. All energies are in keV."""

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ARCHIVE = ROOT / "raw/papers/gpt/query"

# Each pair lists (energy, relative photon intensity or Br%, printed error).
# The 2172 ratio is to 1475 over to 777. The 2450 ratio uses the reverse order.
# Source order: Meyer Table I (p. 2219), Nino Table I (BNL PDF p. 5),
# Rajbanshi 2021 Table I (p. L031302-3), Hrynkiewicz 1970 Table I and
# Figs. 4-5. Use the new-intensity column in Nino. Hrynkiewicz has no
# 2450-keV control state in this paper, so its record contains only 2172.
INPUTS = {
    "Meyer1983": {
        "path": "20261213-pado-se-gate-window-audit/sources/meyer-1983-82kr-aps.pdf",
        "sha256": "bf927b993d22a83089c84d77256c7fc265c92a7fdc1fa47346d8c9126e074efd",
        "2172": ((696.86, 5.1, 0.2), (1395.14, 35.1, 0.2)),
        "2450": ((1673.5, 0.47, 0.03), (975.2, 0.56, 0.07)),
    },
    "Nino2016": {
        "path": "20261209-pado-fair-se/nino-2016-82rb-osti-bnl.pdf",
        "sha256": "811f330dfe4ba4380bdbf1c28e35e9ea15ed3b1d89670208e91d5c947f09e22d",
        "2172": ((696.85, 0.176, 0.004), (1395.26, 3.81, 0.19)),
        "2450": ((1673.70, 0.045, 0.003), (975.22, 0.056, 0.002)),
    },
    "Rajbanshi2021": {
        "path": "20261208-pado-se-response/rajbanshi-2021-82kr-critical-point.pdf",
        "sha256": "8d5b5141396cc82b519d570354eb597883a4259a3278cb321f8290c929f512c4",
        "2172": ((696.9, 0.5, 1.0), (1395.3, 99.5, 1.0)),
        "2450": ((1673.7, 48.4, 2.2), (975.2, 51.6, 2.2)),
    },
    "Hrynkiewicz1970": {
        "path": "20261220-kr82-hrynkiewicz-1970/hrynkiewicz-1970-82rb-decay.pdf",
        "sha256": "5a3fe48f3c27f801b48eee853308df25ac10ac929417b8f4c36a3fa256ee0d78",
        "2172": ((696.9, 2.2, 0.7), (1395.5, 37.8, 4.0)),
    },
}


def compare(pair, complementary):
    (energy_a, a, error_a), (energy_b, b, error_b) = pair
    scale = (energy_b / energy_a)**5
    # Sensitivity to printed marginal errors only. The two percentages in
    # Rajbanshi sum to 100 and change together, including at the boundary.
    low_a, high_a = max(0, a - error_a), a + error_a
    low_b, high_b = b - error_b, b + error_b
    if complementary:
        if a + b != 100 or error_a != error_b:
            raise ValueError("Check normalization and quoted branch errors")
        low_b, high_b = 100 - high_a, 100 - low_a
    return {
        "photon_fraction": a / (a + b),
        "equal_strength_fraction": 1 / (1 + scale),
        "strength_ratio": scale * a / b,
        "endpoint_range": [scale * low_a / high_b, scale * high_a / low_b],
    }


def run():
    result = {}
    for label, record in INPUTS.items():
        digest = hashlib.sha256((ARCHIVE / record["path"]).read_bytes()).hexdigest()
        if digest != record["sha256"]:
            raise ValueError(f"Input version changed for {label}")
        result[label] = {state: compare(record[state], label == "Rajbanshi2021")
                         for state in ("2172", "2450") if state in record}
    # The 2450 control is a different parent. Never pool these two sets of lines.
    # Hrynkiewicz 1970 has no 2450 control state in the recovered article.
    for state, expected_overlap in (("2172", False), ("2450", True)):
        intervals = [row[state]["endpoint_range"] for row in result.values()
                     if state in row]
        overlap = max(a for a, b in intervals) <= min(b for a, b in intervals)
        if overlap != expected_overlap:
            raise ValueError(f"Unexpected sensitivity result for {state}")
    return {
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "input_root": "raw/papers/gpt/query",
        "inputs": INPUTS,
        "results": result,
        "Meyer1983_peak_accounting": {
            "1395_total_relative_intensity": 36.4,
            "2172_to_776_component": 35.1,
            "2656_to_1474_neighbor_component": 1.3,
            "neighbor_fraction_of_peak": 1.3 / 36.4,
            "ratio_using_2172_component": result["Meyer1983"]["2172"]["strength_ratio"],
            "ratio_if_total_peak_is_misattributed": ((1395.14 / 696.86) ** 5) * 5.1 / 36.4,
            "interpretation": "The 1.3 component is a published neighboring transition. It is excluded from the 2172 branch ratio and retained as a peak-accounting sensitivity check.",
        },
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, allow_nan=False))

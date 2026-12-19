"""Test explanations of the 82Kr 2172-keV discrepancy with published intensities.

All printed intensities in the 82Rb ground-state comparison are rescaled to
I(776) = 100. This checks central values and rectangular error endpoints.
It does not unmix an observed spectrum or estimate a joint probability.
"""

from hashlib import sha256
from pathlib import Path
import json
import math

from kr82_e2_branch_comparison import ARCHIVE, INPUTS, ROOT

BASE = ARCHIVE / "20261219-kr82-2172"
MANIFESTS = {
    "decay": "c3c33d76b4117b17c91f2c30b1c38087a064f93566b7012e26e2252f101e9af2",
    "ensdf": "1d5c9b97dd616290f57f9336c56da2f564a86d6b8f2c39b10b55913a098c0931",
    "coulomb": "84b6f53b5a82bc6136aa244bc98a21c268eeaf3ad3fdaee386354efb90f25d43",
}
# Table I in each paper. No intensity was subtracted from either input.
RB = {
    "Meyer1983": {"698": (0.99, 0.03), "1475": (0.59, 0.02), "711": (0.38, 0.02)},
    "Nino2016": {"698": (0.95, 0.03), "1475": (0.63, 0.02), "711": (0.358, 0.008),
                 "699": (0.0042, 0.0006), "619": (0.0103, 0.0008)},
}
# Alternate populations of the 1475-keV state. Krane Table 2, and
# Tuli/Browne 82Rb 6.472 h p. 3 and 82Br 6.13 min p. 1 (both Meyer).
CONTROLS = {
    "Krane2011_Br35h": ((34.0, 0.3), (19.6, 0.2)),
    "Meyer1983_Rb6h": ((31.2, 0.8), (18.4, 0.3)),
    "Meyer1983_Br6m": ((13.1, 0.3), (7.64, 0.17)),
}
# Brüssermann, Table II. Yields x 1000 relative to 777 within each angle.
# Columns: lab 0 measured, uncertainty, fit, lab 63 measured, uncertainty, fit.
YIELDS = {
    606: (37.8, 6.1, 23.5, 21.3, 3.7, 24.2),
    698: (202, 33, 176, 150, 24, 162),
    711: (75, 12, 69, 74, 12, 72),
    952: (14.0, 2.4, 6.0, 8.5, 1.6, 5.0),
    975: (16.2, 3.4, 4.4, 4.7, 1.2, 4.6),
    1044: (280, 33, 264, 217, 25, 219),
    1081: (26.1, 4.3, 24.1, 18.9, 3.4, 19.9),
    1099: (30.0, 5.0, 29.2, 21.9, 3.6, 24.2),
    1180: (51, 8, 57, 49, 8, 43),
    1347: (8.7, 1.5, 10.5, 8.4, 1.6, 8.6),
    1395: (4.2, 0.9, 4.2, 4.6, 1.0, 4.4),
    1475: (88, 10, 91, 99, 13, 87),
    1650: (20.2, 2.6, 21.0, 16.0, 2.0, 17.0),
    1879: (16.0, 2.3, 17.9, 17.3, 2.1, 14.9),
    1957: (8.7, 1.4, 11.6, 20.0, 3.2, 14.8),
}


def check_file(path, expected):
    if sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"Version changed for {path.name}")


def check_sources():
    sources = {}
    for group, digest in MANIFESTS.items():
        manifest = BASE / group / "manifest.json"
        check_file(manifest, digest)
        for item in json.loads(manifest.read_text(encoding="utf-8"))["files"]:
            name = Path(item["path"]).name
            if name in {"pibida-transcription.json", "hoppes.xml", "krane.xml",
                        "ec6h.pdf", "adopted.pdf", "br35.pdf", "ec.pdf", "prc32-1521.pdf"}:
                sources[item["path"]] = item["sha256"]
    short_decay = "20261213-pado-se-gate-window-audit/sources/82kr-6min-beta-ensdf.pdf"
    sources["raw/papers/gpt/query/" + short_decay] = (
        "53967373ad7f656ba6063686ade10cf70fc25e8603a3d278ef84d4a2094ba4e7"
    )
    for row in INPUTS.values():
        sources["raw/papers/gpt/query/" + row["path"]] = row["sha256"]
    for name, digest in sources.items():
        check_file(ROOT / name, digest)
    return sources


def ratio_bounds(a, b):
    value, spread = a
    divisor, error = b
    if divisor <= error:
        raise ValueError("Denominator can vanish")
    return [(value - spread) / (divisor + error), value / divisor,
            (value + spread) / (divisor - error)]


def sum_bounds(data, labels):
    return [sum(data[k][0] + sign * data[k][1] for k in labels) for sign in (-1, 0, 1)]


def rb_comparison():
    result = {}
    for study, lines in RB.items():
        scale = 0.1 if study == "Meyer1983" else 1.0
        low, high = INPUTS[study]["2172"]
        intensities = dict(lines)
        intensities["697"] = (scale * low[1], scale * low[2])
        intensities["1395"] = (scale * high[1], scale * high[2])
        result[study] = {
            "photon_inputs": intensities,
            "near_pair": sum_bounds(intensities, ("697", "698")),
            "near_region_with_reported_699": sum_bounds(
                intensities, [k for k in ("697", "698", "699") if k in intensities]
            ),
            "from_2172": sum_bounds(intensities, ("697", "1395")),
            "from_1475": sum_bounds(intensities, ("698", "1475")),
            "ratio_698_to_1475": ratio_bounds(lines["698"], lines["1475"]),
        }
    old, new = result["Meyer1983"], result["Nino2016"]
    if old["near_pair"][0] <= new["near_region_with_reported_699"][2]:
        raise ValueError("The conservative peak-reallocation test changed")
    return result


def nbs_test():
    # Hoppes Table 6, numerical exponents restored *conditionally* from the
    # NIST1987 column in Pibida's slide, not an independent experiment.
    transcription = json.loads((BASE / "decay/pibida-transcription.json").read_text())
    data = {energy: (100 * value, value * percent) for energy, value, percent in transcription["rows"]}
    peak, direct, ref = data[698.3], data[1395.2], data[1474.8]
    factor = (1395.26 / 696.85) ** 5
    controls = {}
    for label, (low, high) in CONTROLS.items():
        r_min, r, r_max = ratio_bounds(low, high)
        # Hypothesis: whole 697+698 area present at equal effective response.
        excess = [
            peak[0] - peak[1] - r_max * (ref[0] + ref[1]),
            peak[0] - r * ref[0],
            peak[0] + peak[1] - r_min * (ref[0] - ref[1]),
        ]
        controls[label] = {
            "698_over_1475": [r_min, r, r_max],
            "conditional_excess": excess,
            "conditional_B_ratio": [factor * x / (direct[0] - sign * direct[1])
                                    for x, sign in zip(excess, (-1, 0, 1))],
        }
    other = controls["Krane2011_Br35h"]["conditional_excess"][1]
    predictions = {}
    for label, row in INPUTS.items():
        a, b = row["2172"]
        implied = direct[0] * a[1] / b[1]
        predictions[label] = {
            "I697_if_same_ratio": implied,
            "other_area_needed_if_complete": other - implied,
            "required_fraction_if_no_other_area": other / implied,
            "698_over_1475_needed_if_complete": (peak[0] - implied) / ref[0],
        }
    # Gaussian proxy: identical widths, full-area response, no other lines.
    # Transfer of FWHM at 776 keV to the doublet is an explicit assumption.
    weight = other / peak[0]
    separation = 698.32 - 696.85
    fwhm = 1.48
    variance = fwhm**2 / (8 * math.log(2)) + weight * (1 - weight) * separation**2
    return {
        "proxy_776_equals_100": data,
        "if_only_698": ratio_bounds(peak, ref),
        "if_both": controls,
        "unit_response_checks": predictions,
        "conditional_centroid_keV": 698.32 - weight * separation,
        "input_FWHM_at_776_keV": fwhm,
        "moment_equivalent_gaussian_FWHM_keV": math.sqrt(variance * 8 * math.log(2)),
    }


def coulex_test():
    ratios = {}
    residuals = {}
    for energy, (left, dl, fit_left, right, dr, fit_right) in YIELDS.items():
        residuals[energy] = [(left - fit_left) / dl, (right - fit_right) / dr]
        if energy in (711, 975, 1395):
            ratios[energy] = ratio_bounds((left, dl), (right, dr))
    # All three photons depopulate spin-zero states. Cancel the angle-specific 777 yield in the double ratio.
    contrasts = {}
    for a, b in ((975, 1395), (975, 711), (1395, 711)):
        a_min, center_a, a_max = ratios[a]
        b_min, center_b, b_max = ratios[b]
        contrasts[f"{a}/{b}"] = {
            "data": [a_min / b_max, center_a / center_b, a_max / b_min],
            "fit": YIELDS[a][2] * YIELDS[b][5] / (YIELDS[a][5] * YIELDS[b][2]),
        }
    if ratios[975][0] <= max(ratios[1395][2], ratios[711][2]):
        raise ValueError("Recheck the angle contrast")
    return {"residuals_in_printed_errors": residuals, "angle_ratios": ratios,
            "double_ratios": contrasts}


def run():
    sources = check_sources()
    return {
        "originals": sources,
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "branch_script_sha256": sha256(Path(__file__).with_name(
            "kr82_e2_branch_comparison.py").read_bytes()).hexdigest(),
        "units": "keV, photon intensities relative to 776=100, except Coulex 777=1000",
        "range_order": "low, central, high (marginal endpoints, not confidence intervals)",
        "rb_results": rb_comparison(),
        "control_pairs_698_1475": CONTROLS,
        "NBS_hypothesis_only": nbs_test(),
        "coulex_Table_II_0_error_fit_63_error_fit": YIELDS,
        "coulex_test": coulex_test(),
        "total_to_photon_E2_ratio_multiplier": (1 + 0.000290) / (1 + 0.00123),
        "sum_minus_direct_keV": {
            "697+698-1395": 696.85 + 698.32 - 1395.26,
            "698+777-1475": 698.32 + 776.53 - 1474.93,
            "619+777-1395": 619.16 + 776.53 - 1395.26,
        },
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, allow_nan=False))

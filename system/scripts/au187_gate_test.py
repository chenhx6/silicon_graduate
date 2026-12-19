"""Compare coincidence gates using published centroids, without fitting spectra.

Run with Python 3 from the Wiki. Numerical energies and widths are in keV.
Only distinct photons of one directed path can fill the gates and projection.
"""

import hashlib
import json
from itertools import permutations
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ARCHIVE = "raw/papers/gpt/query/20261209-pado-au-response/"
GUO = "raw/papers/2022_Guo et al_Probing the nature of the conjectured low-spin wobbling bands in atomic nuclei"
INPUTS = {
    ARCHIVE + "bourgeois-1989-au187-springer.pdf":
        "b7b7072b3ea2100be8af2ab4fd7d4c82294930a79e5b2c8b510f43c080af52bc",
    ARCHIVE + "urban-2020-au187-afrodite-thesis.pdf":
        "50f732b0abdaa3a4a63ea95de9132fcd85beb2f626cf925e80596dacc525e55e",
    "raw/theses/degree-dissertation/刘渊 - 形状共存.pdf":
        "dae7d6fb505b9baa4c8669cedc7081e51f2088099327e578f8d58b7c2c455df7",
    GUO + "3.pdf": "de541977e4c8402c905ef8268ebc5707303f4b92f244eb4f59405a70c3473206",
    GUO + " supplement.pdf": "8525caa69d98e808253e3c790430982451f621a01ce4e7f438ab3fe1d836bcd6",
}

# Selected subgraphs of Urban Figs. 3.1, 3.33 and 3.35. Integer nodes are
# figure labels, not fitted energies. Each edge gives (photon, daughter).
# Centroids from Tables 3.1, 3.6 and 3.7. The 611 label is figure-only.
AU = {
    4593: [(599.51, 3993)], 3993: [(510.59, 3483)], 3483: [(443.85, 3039)],
    3039: [(469.85, 2569)], 2569: [(471.77, 2097)],
    2097: [(400.15, 1697), (356.7, 1740)],
    1697: [(316.50, 1381), (464.68, 1233)],
    1381: [(564.83, 816), (148.1, 1233), (258.8, 1122)],
    1122: [(306.0, 816), (625.0, 497), (768.0, 354)],
    3013: [(659.0, 2354)], 2354: [(614.7, 1740)],
    2292: [(552.43, 1740), (698.80, 1594)],
    1740: [(506.83, 1233), (636.6, 1102)],
    1233: [(416.79, 816), (544.03, 689)],
    816: [(462.01, 354), (318.93, 497)],
    497: [(376.70, 120), (143.0, 354)],
    4657: [(431.8, 4225)], 4507: [(281.8, 4225), (745.4, 3762)],
    4225: [(463.04, 3762), (743.2, 3482)],
    3762: [(280.04, 3482), (633.1, 3130)],
    3482: [(352.70, 3130), (515.9, 2966)],
    3130: [(163.26, 2966), (459.9, 2670)], 2966: [(296.45, 2670)],
    2670: [(508.81, 2161)], 2800: [(638.65, 2161)],
    2161: [(566.96, 1594)], 1594: [(491.66, 1102)],
    1102: [(413.79, 689)], 689: [(334.67, 354)], 354: [(233.68, 120)],
}
PT188 = {
    3628: [(488.4, 3140)], 3140: [(328.89, 2811)], 2811: [(146.7, 2664)],
    2664: [(417.19, 2247)], 2247: [(464.3, 1783), (611, 1636)],
    1783: [(598.0, 1185)], 1636: [(451.2, 1185), (550.95, 1085)],
    1085: [(413.8, 671)], 1185: [(513.62, 671)], 671: [(405.50, 266)],
    266: [(265.70, 0)],
}
PT187 = {
    2264: [(546.6, 1717)], 1717: [(563.8, 1153)], 1153: [(258.5, 895)],
    895: [(463.9, 431)], 431: [(373.8, 57), (204.9, 226)],
    1871: [(519.7, 1351)], 1351: [(463.0, 888)],
    888: [(386.81, 501), (192.2, 695)], 1161: [(465.5, 695)],
    695: [(388.7, 307)], 501: [(296.72, 205), (194.7, 307)],
    307: [(279.8, 27)],
}
SCHEMES = {"187Au": AU, "188Pt": PT188, "187Pt": PT187}
LINES = {"187Au": (462.01, 463.04, 464.68), "188Pt": (464.3,), "187Pt": (463.0, 463.9, 465.5)}
GATES = {
    "3.3": (566.96,), "3.4": (638.65,), "3.5": (508.81,),
    "3.6": (233.68, 334.67), "3.7": (566.96, 638.65),
    "3.8": (566.96, 508.81), "3.9": (376.70,),
    "3.10": (416.79,), "3.11": (400.15,),
    "3.14": (376.70, 318.93), "3.15": (316.50, 400.15),
    "3.16": (469.85, 471.77), "3.44": (506.83, 416.79),
    "Au462": (564.83, 400.15), "Au465": (376.70, 416.79),
    "Pt405": (405.50, 416.79), "Pt598": (598.0, 416.79),
    "Pt514": (513.62, 416.79), "Pt266": (265.70, 416.79),
    "Au463": (280.04, 352.70),
}
MAX_WIDTH = 6.0


def paths(edges, level):
    if level not in edges:
        yield ()
    for energy, daughter in edges.get(level, []):
        if daughter >= level:
            raise ValueError("Check the direction of the transition")
        for tail in paths(edges, daughter):
            yield (energy,) + tail


def cascades(edges):
    daughters = {daughter for branches in edges.values() for _, daughter in branches}
    return [path for level in sorted(edges.keys() - daughters) for path in paths(edges, level)]


def first_match(paths_for_line, gates, projected):
    """Smallest common half-width for a centroid assignment up to MAX_WIDTH."""
    best = None
    for path in paths_for_line:
        for indices in permutations(range(len(path)), len(gates)):
            assigned = [path[i] for i in indices]
            if projected in assigned:
                continue
            width = round(max(abs(a - b) for a, b in zip(assigned, gates)), 3)
            if width <= MAX_WIDTH and (best is None or width < best["width"]):
                best = {"width": width, "assigned": assigned, "path": path}
    return best


def check_paths():
    results = {key: {} for key in GATES}
    for isotope, edges in SCHEMES.items():
        all_paths = cascades(edges)
        for line in LINES[isotope]:
            selected = [chain for chain in all_paths if line in chain]
            if not selected:
                raise ValueError(f"Missing projected line {line}")
            for key, gates in GATES.items():
                match = first_match(selected, gates, line)
                if match:
                    results[key][f"{isotope} {line}"] = match

    # These are predictions for the selected paths, not observed peak lists.
    expected = {
        "3.3": [463.04], "3.4": [], "3.5": [463.04],
        "3.6": [463.04, 464.68], "3.7": [], "3.8": [463.04], "3.9": [464.68],
        "3.10": [462.01, 464.68], "3.11": [462.01, 464.68],
        "3.14": [464.68], "3.15": [462.01], "3.16": [462.01, 464.68],
        "3.44": [462.01], "Au462": [462.01], "Au465": [464.68],
        "Pt405": [], "Pt598": [], "Pt514": [], "Pt266": [], "Au463": [463.04],
    }
    for key, lines in expected.items():
        zero = {line for line, item in results[key].items() if item["width"] == 0}
        if zero != {f"187Au {line}" for line in lines}:
            raise ValueError(f"Unexpected exact gate support for {key}")
    for key, line, width in [
        ("3.8", "187Au 462.01", 2.13), ("3.10", "188Pt 464.3", 0.40),
        ("3.15", "187Au 464.68", 2.43),
        ("3.44", "187Au 463.04", 3.00), ("Pt598", "187Au 464.68", 1.51),
        ("Pt514", "187Au 462.01", 3.03), ("Pt405", "187Au 464.68", 5.35),
        ("Pt266", "188Pt 464.3", 0.40), ("3.44", "187Au 464.68", 3.76),
    ]:
        if results[key][line]["width"] != width:
            raise ValueError(f"Unexpected near-line match for {key}, {line}")
    for key, line in [("Au462", "187Au 462.01"), ("Au465", "187Au 464.68"),
                      ("Au463", "187Au 463.04"), ("Pt266", "188Pt 464.3")]:
        if set(results[key]) != {line}:
            raise ValueError(f"Reassess interference in {key}")
    return results


def energy_test():
    # Urban Tables 3.1 and 3.6. Sum marginal errors for a deterministic
    # sensitivity envelope, without assigning joint coverage to the box.
    errors = {
        462.01: .04, 233.68: .03, 318.93: .04, 376.70: .05, 464.68: .06,
        416.79: .05, 316.50: .05, 564.83: .05, 417.19: .09, 464.3: .2,
        148.1: .2, 258.8: .1, 306.0: .3,
    }
    comparisons = {
        "Au_low": ([462.01, 233.68], [318.93, 376.70]),
        "Au_upper": ([464.68, 416.79], [316.50, 564.83]),
        "Au_148_bypass": ([148.1, 416.79], [564.83]),
        "Au_259_bypass": ([258.8, 306.0], [564.83]),
        "Pt_minus_Au": ([417.19, 464.3], [464.68, 416.79]),
        "gate_neighbor": ([318.93], [316.50]),
    }
    result = {}
    for key, (left, right) in comparisons.items():
        delta = sum(left) - sum(right)
        radius = sum(errors[e] for e in left + right)
        result[key] = {
            "left": left, "right": right, "difference": round(delta, 3),
            "box": [round(delta - radius, 3), round(delta + radius, 3)],
        }
    return {"marginal_errors": errors, "comparisons": result}


def intensity_test():
    # All four entries are relative photon intensities and quoted errors.
    photon_yields = {"Pt464.3": (2.7, 0.6), "Pt417.19": (7.4, 0.9),
                     "Au462.01": (43, 3), "Au318.93": (28, 2)}

    def ratio(numerator, denominator):
        a, da = photon_yields[numerator]
        b, db = photon_yields[denominator]
        return {"center": a / b, "box": [(a - da) / (b + db), (a + da) / (b - db)]}

    return {
        "scope": "Within-isotope photon scales, opposite marginal endpoints, no confidence level.",
        "relative_intensity_and_error": photon_yields,
        "Pt464.3_given_Pt417.19_emitted_upper": ratio("Pt464.3", "Pt417.19"),
        "Au462.01_over_318.93_corrected_common_parent_prediction": ratio("Au462.01", "Au318.93"),
    }


def run():
    for name, expected in INPUTS.items():
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Unexpected input version: {name}")
    matches = check_paths()
    marker_paths = [chain for chain in cascades(AU) if 491.66 in chain]
    marker = first_match(marker_paths, GATES["3.44"], 491.66)
    if marker is None or marker["width"] != 3.00:
        raise ValueError("Recheck the 491.66 keV negative control")
    with_pt_gate = [path for path in cascades(PT188) if 417.19 in path]
    bypass = [path for path in with_pt_gate if 464.3 not in path]
    if not any(513.62 in path and 405.50 in path for path in bypass):
        raise ValueError("Missing Pt bypass")
    if any((598.0 in path) != (464.3 in path) for path in with_pt_gate):
        raise ValueError("Review the Pt 598 branch assignment")
    return {
        "input_sha256": INPUTS,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "input": "Urban 2020 Figs. 3.1, 3.33, 3.35 and Tables 3.1, 3.6, 3.7. Selected paths only.",
        "controls": "Bourgeois 1989 pp. 6-9, Liu 2008 pp. 24-26, Guo 2022 p. 2 and supplement pp. 1-3.",
        "gate_keys": "Numbers refer to Urban figures with gates recentered on table values. Names are proposed gates.",
        "limits": "keV, fixed centroid gates, distinct photons, no tails, timing, efficiencies or yields. No measured gate fractions. Missing matches exceed the scan or have no path.",
        "max_half_width_keV": MAX_WIDTH,
        "projection_candidates_keV": LINES,
        "gate_centers_keV": GATES,
        "first_match_with_one_witness": matches,
        "3.44_marker_491.66": marker,
        "Pt417_bypass_paths": bypass,
        "closure_keV": energy_test(),
        "intensity_sensitivity": intensity_test(),
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, allow_nan=False))

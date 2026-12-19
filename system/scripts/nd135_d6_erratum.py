"""Propagate the 135Nd D6 erratum into photon ratios and level differences.

Run with Python 3 and SciPy. Emit a JSON receipt on stdout. The fitted variables
are relative node potentials for a consistency test, never replacement data.
"""

import hashlib
import json
import math
from pathlib import Path

from scipy.optimize import linprog


ROOT = Path(__file__).resolve().parents[2]
PAPERS = {
    "2019": (
        "raw/papers/gpt/query/20261121-135nd-chirality-version/lv-2019-135nd-024314-vor.pdf",
        "450a3032d7fecfdbc16f5a848be3d63842a536b0508dda73f3de55270fbf2066",
        "10.1103/PhysRevC.100.024314",
        "024314-2 Fig. 1, -3 to -5 Table I (D6 on -5, notes a-f), -6 and -8 text",
    ),
    "2021": (
        "raw/papers/gpt/query/20261219-nd135-erratum/lv-2021-019901.pdf",
        "ce91007f161223aa7fff6c54e93650db8ca95c6019b9d1bef4ac8e4c889edff8",
        "10.1103/PhysRevC.103.019901",
        "019901-1 text and Fig. 1, 019901-2 Table I, D5 and D6",
    ),
}

# Read down each Original/New pair in 019901-2. Keep both printed asterisks
# even for additions. This table supplies photon energies only.
# After the two cells come the separate 024314-5 fields Ei, I, DCO, ac,
# multipolarity and twice the two spins. All states here have negative parity.
# The last field is our destination band from Fig. 1, with the erratum applied.
D6 = [
    ("173.0", "173.0", 3782.0, "2.3(2)", "0.7(2)e", None, "M1/E2", 29, 27, "D6"),
    ("225.8", "225.8", 4007.8, "3.8(4)", "0.85(9)e", None, "M1/E2", 31, 29, "D6"),
    ("282.4", "282.4", 4290.2, "4.5(3)", None, "0.61(9)", "M1/E2", 33, 31, "D6"),
    ("309.4", "309.4", 4599.6, "3.1(2)", None, "0.66(7)", "M1/E2", 35, 33, "D6"),
    ("371.6", "371.6", 4971.2, "2.5(5)", None, None, None, 37, 35, "D6"),
    ("440.4", "440.4", 5411.6, "0.95(17)", None, "1.09(22)", "M1/E2", 39, 37, "D6"),
    ("463.0", "462.5∗", 3782.0, "1.12(13)", None, "0.67(8)", "M1/E2", 29, 27, "D1"),
    ("512.4", "512.4", 5924.0, "0.20(6)", None, None, None, "(41)", 39, "D6"),
    ("558.9∗", "558.9∗", None, None, None, None, None, None, None, "D5"),
    ("591.4", "591.5∗", 4599.6, "0.8(2)", None, None, None, 35, 33, "D5"),
    ("591.8", "592.3∗", 4599.6, "0.6(2)", None, None, None, 35, 31, "D6"),
    ("608.8", "608.5∗", 5924.0, "0.25(4)", None, None, None, "(41)", 39, "D5"),
    ("640.2", "640.4∗", 4290.2, "0.57(3)", None, "1.38(23)", "M1/E2", 33, 31, "D5"),
    ("648.9", "649.2∗", 4007.8, "1.8(2)", None, "0.22(3)", "M1/E2", 31, 29, "D5"),
    ("668.4", "668.4", 3609.0, "2.5(2)", "0.66(12)e", None, "M1/E2", 27, 25, "D5"),
    ("671.0", "671.2∗", 3782.0, "2.1(2)", "0.73(16)e", None, "M1/E2", 29, 27, "D5"),
    ("681.0", "681.2∗", 4971.2, "0.55(10)", None, None, None, 37, 33, "D6"),
    ("812.0", "812.4∗", 5411.6, "0.18(5)", None, None, None, 39, 35, "D6"),
    ("841.4", "841.2∗", 3782.0, "1.58(17)", "0.55(9)e", None, "M1/E2", 29, 27, "D5"),
    ("896.8", "897.4∗", 4007.8, "0.79(6)", "1.02(16)e", None, "E2", 31, 27, "D5"),
    ("931.3", "931.5∗", 4290.2, "0.50(3)", None, "1.53(17)", "E2", 33, 29, "D5"),
    ("934.9", "934.9", 5787.6, "0.70(20)", None, "1.46(23)", "E2", 41, 37, None),
    ("949.6", "950.5∗", 4599.6, "0.69(8)", None, "1.51(27)", "E2", 35, 31, "D5"),
    ("953.2∗", "953.2∗", None, None, None, None, None, None, None, "D6"),
    ("963.0", "963.5∗", 4971.2, "0.53(5)", None, "1.47(14)", "E2", 37, 33, "D5"),
    ("998.1", "997.5∗", 5412.6, "0.85(6)", None, "1.42(16)", "E2", 39, 35, "D5"),
    ("1071.3", "1071.1∗", 5924.0, "0.22(3)", None, None, None, "(41)", 37, "D5"),
]

# Table I, D5, 024314-4/5 and 019901-2. Select both endpoints in 25/2..39/2.
# Map by the old row, since two D5 new energies read 291.4.
D5 = [
    (170.4, 170.4, 27, 25), (247.9, 247.9, 29, 27), (291.1, 291.4, 31, 29),
    (358.2, 358.2, 33, 31), (406.3, 406.3, 35, 33), (418.3, 418.1, 29, 25),
    (438.2, 438.2, 37, 35), (462.4, 462.4, 39, 37), (539.0, 538.9, 31, 27),
    (649.3, 649.1, 33, 29), (764.5, 764.4, 35, 31), (844.5, 844.9, 37, 33),
    (900.7, 901.2, 39, 35),
]


def sources():
    records = {}
    for year, (name, expected, doi, locator) in PAPERS.items():
        path = ROOT / name
        manifest = path.with_name("manifest.json")
        entries = json.loads(manifest.read_bytes())["files"]
        entry, = [item for item in entries if item["path"] == name]
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != expected or digest != entry["sha256"] or path.stat().st_size != entry["size"]:
            raise ValueError(f"PDF or manifest mismatch: {name}")
        records[year] = {
            "path": name, "sha256": digest, "bytes": entry["size"], "doi": doi,
            "locator": locator, "manifest": manifest.relative_to(ROOT).as_posix(),
            "manifest_sha256": hashlib.sha256(manifest.read_bytes()).hexdigest(),
        }
    return records


def ledger():
    rows = []
    overrides = {558.9: (39, 37), 953.2: ("(41)", 37), 841.2: (29, 25)}
    for index, row in enumerate(D6):
        original, new, level, intensity, dco, ac, multipole, initial, final, band = row
        energy = float(new.rstrip("∗"))
        old = None
        if level is not None:
            old = {
                "gamma": float(original), "Ei": level, "I_gamma": intensity,
                "R_DCO": dco, "R_ac": ac, "multipolarity": multipole,
                "twice_spin": [initial, final],
            }
        start, end = overrides.get(energy, (initial, final))
        endpoints = [f"D6:{start}", f"{band}:{end}"] if band else None
        rows.append({
            "column_pair": index // 7 + 1, "row_in_pair": index % 7 + 1,
            "Original": original, "New": new, "old_D6": old, "energy": energy,
            "figure_endpoints": endpoints,
        })
    return rows


def intensity_error(printed):
    value, digits = printed.rstrip(")").split("(")
    return float(value), int(digits) / 10 ** len(value.split(".")[1])


def coefficient(reference, branch, power):
    """Propagate only the energy revision at fixed published photon intensities."""
    inside = reference["old_D6"]
    outside = branch["old_D6"]
    if inside["Ei"] != outside["Ei"] or inside["twice_spin"][0] != outside["twice_spin"][0]:
        raise ValueError("Different initial states")
    i_in, s_in = intensity_error(inside["I_gamma"])
    i_out, s_out = intensity_error(outside["I_gamma"])
    e_in, e_out = reference["energy"], branch["energy"]
    old = (i_out / i_in) * (inside["gamma"] / outside["gamma"]) ** power
    new = (i_out / i_in) * (e_in / e_out) ** power
    # Sensitivity only: assume the original sub-MeV 0.2 keV scale and printed
    # intensity errors are marginal SDs. The joint covariance was not published.
    terms = [s_in / i_in, s_out / i_out, power * 0.2 / e_in, power * 0.2 / e_out]
    return {
        "power": power, "old": old, "new": new, "change_percent": 100 * (new / old - 1),
        "conditional_sd_log_independent": math.hypot(*terms),
        "conditional_sd_log_any_correlation": [max(0, 2 * max(terms) - sum(terms)), sum(terms)],
        "d_log_d_common_energy_offset_per_keV": power * (1 / e_in - 1 / e_out),
    }


def level_network(rows):
    """One edge per assigned transition. A new energy alone is not a global key."""
    edges = {new: (f"D5:{i}", f"D5:{j}") for _, new, i, j in D5}
    for row in rows:
        pair = row["figure_endpoints"]
        if pair is None or pair[1].startswith("D1:"):
            continue
        energy = row["energy"]
        if energy in edges:
            raise ValueError(f"Non-unique energy in the selected subgraph: {energy}")
        edges[energy] = tuple(pair)
    if len(edges) != 38:
        raise ValueError("Expected 13 D5 and 25 D6 edges")
    return edges


def closure(edges, direct, *path):
    """Check the signed walk before comparing the two energies in tenths of keV."""
    current, target = edges[direct]
    for step in path:
        start, end = edges[abs(step)]
        if step < 0:
            start, end = end, start
        if current != start:
            raise ValueError(f"Disconnected path at {step}")
        current = end
    if current != target:
        raise ValueError(f"Wrong destination for {direct}")
    total = sum(round(10 * step) for step in path)
    return {"direct": direct, "signed_path": path, "sum": total / 10,
            "direct_minus_path": (round(10 * direct) - total) / 10}


def network_test(edges, offset=0.0, *, project_at=None):
    """Minimize the largest scaled discrepancy, or bound the held-out spacing.

    For 997.5 only, the emitting state can lie offset keV above D6 39/2.
    Each other line enters once. A common energy origin is immaterial.
    """
    nodes = sorted({node for pair in edges.values() for node in pair})
    positions = {node: i for i, node in enumerate(nodes)}
    matrix, bounds = [], []
    for energy, (start, end) in edges.items():
        spacing = energy - offset if energy == 997.5 else energy
        for sign in (1, -1):
            row = [0.0] * (len(nodes) + 1)
            row[positions[start]] = sign
            row[positions[end]] = -sign
            row[-1] = -0.2 if energy < 1000 else -0.5
            matrix.append(row)
            bounds.append(sign * spacing)

    limits = [(None, None)] * len(nodes) + [(0, project_at)]
    limits[positions["D5:25"]] = (0, 0)

    def solve(cost):
        result = linprog(cost, A_ub=matrix, b_ub=bounds, bounds=limits, method="highs")
        if not result.success:
            raise ValueError(result.message)
        return round(result.fun, 10)

    if project_at is None:
        return solve([0] * len(nodes) + [1])
    if 997.5 in edges:
        raise ValueError("Projection requires holding out the target")
    cost = [0] * (len(nodes) + 1)
    cost[positions["D6:39"]] = 1
    cost[positions["D5:35"]] = -1
    low, high = solve(cost), -solve([-value for value in cost])
    width = 0.2 * project_at
    return {
        "scale": project_at, "spacing_without_997.5": [low, high],
        "allowed_parent_offset": [round(997.5 - width - high, 10), round(997.5 + width - low, 10)],
    }


def compare(edges):
    return {"common": network_test(edges), "higher_by_1_keV": network_test(edges, 1.0)}


def sensitivity(edges):
    held_out = {e: pair for e, pair in edges.items() if e != 997.5}
    baseline = network_test(held_out)
    swapped = edges.copy()
    swapped[591.5], swapped[592.3] = edges[592.3], edges[591.5]
    tests = {
        "as_drawn": compare(edges),
        "swap_591.5_and_592.3": compare(swapped),
        "move_558.9_to_37_to_35": compare({**edges, 558.9: ("D6:37", "D5:35")}),
        "return_841.2_to_D5_27": compare({**edges, 841.2: ("D6:29", "D5:27")}),
        "without_997.5": baseline,
        "held_out_projections": [network_test(held_out, project_at=k) for k in (baseline, 2, 2.5)],
        "omit_812.4_and_953.2": compare({e: pair for e, pair in edges.items() if e not in (812.4, 953.2)}),
        "omit_one": {
            str(drop): compare({e: pair for e, pair in edges.items() if e != drop})
            for drop in (558.9, 591.5, 764.4, 812.4, 950.5, 953.2)
        },
    }
    # Independent lower bounds from closed walks. Equality certifies the
    # optima without interpreting the scale as a statistical significance.
    common = abs(591.5 + 649.1 - 291.4 - 950.5) / (4 * 0.2)
    shifted = abs(997.5 - 1.0 + 764.4 - 812.4 - 950.5) / (4 * 0.2)
    if not (math.isclose(tests["as_drawn"]["common"], common)
            and math.isclose(tests["as_drawn"]["higher_by_1_keV"], shifted)):
        raise ValueError("Check endpoint mapping and minimax bounds")
    return tests


def run():
    originals = sources()
    rows = ledger()
    edges = level_network(rows)
    by_energy = {row["energy"]: row for row in rows}
    return {
        "task": "ND6", "task_date_utc": "2026-12-19", "sources": originals,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "units": "keV, twice-spins (all negative parity), dimensionless relative photon intensities",
        "transcription": "2019 Table I columns and 2021 Table I pairs read manually. Null means blank or absent.",
        "figure_key": "Band:2J, parentheses tentative. The old and corrected figures both show 559 and 953.",
        "D6": rows,
        "D5_old_new_2Ji_2Jf": D5,
        "printed_exceptions": {
            "841.2": {"R_DCO": "0.84(28)", "multipolarity": "E2", "gate_note_reprinted": False},
            "both_columns_starred_without_2019_table_row": [558.9, 953.2],
            "D6_966.3_omitted_in_erratum": {
                "Ei": 6281.5, "I_gamma": "0.68(10)", "R_ac": "1.39(17)",
                "multipolarity": "E2", "twice_spin": [43, 39], "new_energy": None,
            },
            "D5_namesakes_only_old_new_Ei_I_ac": [
                [934.9, 935.0, 5787.6, "0.91(15)", "1.46(23)"],
                [966.3, 966.5, 6281.5, "0.68(10)", "1.39(17)"],
            ],
        },
        "closure_keV": [
            closure(edges, 841.2, 173.0, 668.4),
            closure(edges, 841.2, 671.2, 170.4),
            closure(edges, 897.4, 225.8, 671.2),
            closure(edges, 897.4, 649.2, 247.9),
            closure(edges, 649.2, 225.8, 671.2, -247.9),
            closure(edges, 841.2, -225.8, 897.4, 170.4),
            closure(edges, 591.5, 950.5, -358.2),
            closure(edges, 592.3, 309.4, 282.4),
            closure(edges, 950.5, 591.5, 649.1, -291.4),
            closure(edges, 953.2, 512.4, 440.4),
            closure(edges, 558.9, -512.4, 608.5, 462.4),
            closure(edges, 997.5, 558.9, 438.2),
            closure(edges, 997.5, 812.4, 591.5, -406.3),
            closure(edges, 997.5, -512.4, 608.5, 901.2),
            closure(edges, 997.5, 812.4, 950.5, -764.4),
            closure(edges, 997.5, 440.4, 963.5, -406.3),
        ],
        "same_parent_31": {
            "C_E2": coefficient(by_energy[225.8], by_energy[897.4], 5),
            "D_M1": coefficient(by_energy[225.8], by_energy[649.2], 3),
            "conditions": "Matched photon response, pure 897.4 E2, M1/E2 truncation on the mixed lines",
            "ratios": ["C/f225", "D*(1-f649)/(1-f225)"], "f": "delta^2/(1+delta^2)",
            "experimental_fractions": None, "joint_covariance": None, "absolute_B": None,
        },
        "scale_definition": "max absolute mismatch / old 0.2 or 0.5 keV error scale, minimized over node energies",
        "network_scope": "D5 25..39 and D6 27..(41) in 2J. Exclude D1, unresolved 934.9 and missing D6 966.3.",
        "offset_definition": "Energy of emitter of 997.5 minus D6 39/2, with the D5 35/2 final state fixed.",
        "conditional_network": sensitivity(edges),
        "scope": "Same spectra. No event refit, revised level energies, confidence interval or independent lifetime.",
    }


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, allow_nan=False, indent=2))

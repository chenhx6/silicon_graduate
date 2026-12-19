"""Check half-life and monopole scales at 1488 and 2172 keV in 82Kr.

Run from any directory with Python 3. The JSON records printed inputs and
conditional calculations separately. Numerical end points are sensitivity
checks, not confidence intervals. All B(E2) here are downward, in e^2 fm^4.
"""

import hashlib
import json
import math
from pathlib import Path
from xml.etree import ElementTree

from kr82_e2_branch_comparison import ARCHIVE, INPUTS

FOLDER = ARCHIVE / "20261219-kr82-2172"
MANIFEST_HASHES = {
    "decay": "c3c33d76b4117b17c91f2c30b1c38087a064f93566b7012e26e2252f101e9af2",
    "coulomb": "84b6f53b5a82bc6136aa244bc98a21c268eeaf3ad3fdaee386354efb90f25d43",
    "e0": "fcd9b21ef716ef1a9872fd5792f4fe5b64255a1cb0c3454b6c30d1a8cfff3e73",
    "ensdf": "1d5c9b97dd616290f57f9336c56da2f564a86d6b8f2c39b10b55913a098c0931",
    "history": "bb3a0784820cf59262d6c62c51241a3bf031cffc108d28fd7f0e021832d52bf6",
}
# Kibédi et al. Eqs. (6), (10), (11), (13). Their rounded prefactor
# 2.54e9 includes the 1.2^4 from the nuclear radius in fm.
A = 82
R4 = (1.2 * A ** (1 / 3)) ** 4
WU = (3 / 5) ** 2 * R4 / (4 * math.pi)
RATE = 1.225e9  # s^-1 MeV^-5 (e^2 fm^4)^-1
COULEX = {
    "1488": {"energy_keV": 711.09, "B": 324, "minus": 108, "plus": 108, "input_pct": 100},
    "2172": {"energy_keV": 1395.26, "B": 45, "minus": 33, "plus": 55, "input_pct": 87.3},
}
# Energies from Nino Table I. Strengths from Brüssermann Table IV,
# input percentages from Table III. No covariance matrix is available.
INGA = {"energy_keV": 1395.3, "tau_ps": 0.6, "dtau_ps": 0.1,
        "photon_branch_pct": 99.5, "B_Wu": 12.1, "dB_Wu": 2.0}
EVAL = {
    "2005": {
        "1488": {"half_ps": 10, "X": 0.0174, "milli_rho2": 7.3},
        "2172": {"half_ps": 2, "X": 0.10, "milli_rho2": 7, "approximate": True},
    },
    "2022": {
        "1488": {"half_ps": 10, "X": 0.0195, "milli_rho2": 9.1},
        "2172": {"half_ps": 1500, "minus_ps": 900, "plus_ps": 700,
                 "X": 0.083, "dX": 0.021, "milli_rho2": 0.013, "d_milli_rho2": 0.008},
    },
}


def verify(path, expected):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"Input version changed: {path.name}")


def table_rows(year):
    """Read the structured table, including the literal unit outside MathML."""
    tree = ElementTree.parse(FOLDER / "e0" / f"kibedi-{year}.xml")
    table = tree.find(".//*[@id='tbl1']")
    rows = [
        [" ".join("".join(cell.itertext()).split()) for cell in row]
        for row in table.iter() if row.tag.endswith("}row")
    ]
    index = next(i for i, row in enumerate(rows) if row[0] == "36 82 Kr 46")
    pair = rows[index:index + 2]
    if [row[1] for row in pair] != ["1487.6", "2171.7"]:
        raise ValueError("Check state identity and table ordering")
    expected_half = {"2005": "≈2ps", "2022": "1.5−9+7ns"}[year]
    if pair[1][2].replace(" ", "") != expected_half:
        raise ValueError("Unexpected 2172 half-life or unit")
    for state, row in zip(("1488", "2172"), pair):
        for column, field in ((8, "X"), (9, "milli_rho2")):
            number = row[column].split("(")[0].split()[0].strip("≈")
            if float(number) != EVAL[year][state][field]:
                raise ValueError(f"Check {year} {state} {field}")
    return pair


def gamma_half_ps(energy_keV, strength):
    """ln(2) / photon rate. An upper bound for the parent half-life."""
    return 1e12 * math.log(2) / (RATE * (energy_keV / 1000) ** 5 * strength)


def milli_rho2(x_ratio, strength):
    return 1000 * x_ratio * strength / R4


def historical_check():
    """Sensitivity to the contested 214.8-keV line, with 2019 coefficients."""
    old = (FOLDER / "history/ensdf.082").read_bytes().splitlines()
    for number, values in {
        3068: [b"2171.67", b"2 PS", b"AP"],
        3071: [b"from BE2 measured in COULOMB"],
        3072: [b"214.8", b"9E+1"],
        3073: [b"696.86", b"14.5"],
        3074: [b"1395.14", b"100.0"],
        3076: [b"BE2W AP 1.2"],
    }.items():
        if any(value not in old[number - 1] for value in values):
            raise ValueError(f"Check historical ENSDF record {number}")
    # ENSDF 2003 adopted gamma intensities, plus its E0 total (not a photon).
    weights = {"214": 90, "697": 14.5, "1395": 100, "E0_total": 0.011}
    conversion = {"214": 0.0556, "697": 0.00123, "1395": 0.000290}
    base = weights["E0_total"] + sum(weights[k] * (1 + conversion[k]) for k in ("697", "1395"))
    cases = {}
    for low in (0, 50, weights["214"], 130):
        fraction = weights["1395"] / (base + low * (1 + conversion["214"]))
        cases[low] = {
            "photon_fraction_1395": fraction,
            "B_1395_Wu_if_half_2ps": fraction * gamma_half_ps(1395.14, WU) / 2,
        }
    return {"adopted_2003": weights, "alpha_2019": conversion, "vary_I214": cases}


def level_balance():
    """Bound a feed into the 1957 level conditional on its listed exits.

    Nino Table I, I(776) = 100. Use only photons on the incoming side;
    omitted conversion or positive beta feeding would tighten the bound.
    The tabulated inferred direct beta feed is not an independent datum.
    """
    incoming = {
        "523.24": (0.062, 0.002), "699.41": (0.0042, 0.0006),
        "987.60": (0.0031, 0.0005), "1230.35": (0.0134, 0.0007),
        "1276.93": (0.0048, 0.0008), "1399.31": (0.0010, 0.0002),
        "1608.21": (0.0194, 0.0010), "1759.25": (0.0026, 0.0004),
        "1785.85": (0.018, 0.001),
    }
    # Outgoing triples: intensity, quoted error, total conversion coefficient.
    exits = {"1180.31": (0.112, 0.006, 0.000336), "1956.97": (0.043, 0.002, 0.000411)}
    _, high, high_error = INPUTS["Nino2016"]["2172"][1]
    results = {}
    for key, shift in (("central", 0), ("relaxed_endpoints", 1)):
        outgoing = sum((v + shift * e) * (1 + alpha) for v, e, alpha in exits.values())
        feeds = sum(v - shift * e for v, e in incoming.values())
        direct = high - shift * high_error
        # The 2003 ratio 90(40) / 100(0.5) at the same favorable endpoints.
        old_ratio = (90 - shift * 40) / (100 + shift * 0.5)
        required = old_ratio * direct * (1 + 0.0556)
        if not 0 < outgoing - feeds < outgoing < required:
            raise ValueError("Recheck the 1957 level balance")
        results[key] = {
            "detected_exit_total": outgoing, "incoming_photons": feeds,
            "max_214_to_1395_if_all_other_feeds_ignored": outgoing / ((1 + 0.0556) * direct),
            "max_214_to_1395_with_listed_feeds": (outgoing - feeds) / ((1 + 0.0556) * direct),
            "old_214_to_1395_test": old_ratio, "required_feed_214_including_conversion": required,
            "minimum_missing_exit_if_old_ratio": required + feeds - outgoing,
            "minimum_missing_fraction_if_old_ratio": 1 - outgoing / (required + feeds),
        }
    return {"incoming": incoming, "outgoing": exits, "results": results}


def run():
    originals = {}
    for folder, expected in MANIFEST_HASHES.items():
        manifest = FOLDER / folder / "manifest.json"
        verify(manifest, expected)
        for item in json.loads(manifest.read_text(encoding="utf-8"))["files"]:
            name = Path(item["path"]).name
            if name in {"kibedi-2005.xml", "kibedi-2022.xml", "zemel.pdf",
                        "prc32-1521.pdf", "adopted.pdf", "ec.pdf", "ensdf.082",
                        "goswamy.xml", "krane.xml"}:
                verify(FOLDER / folder / name, item["sha256"])
                originals[item["path"]] = item["sha256"]
    for entry in INPUTS.values():
        verify(ARCHIVE / entry["path"], entry["sha256"])
        originals["raw/papers/gpt/query/" + entry["path"]] = entry["sha256"]

    observed = {year: table_rows(year) for year in EVAL}
    constraints = {}
    for state, data in COULEX.items():
        energy = data["energy_keV"]
        strength = data["B"]
        bounds = [gamma_half_ps(energy, s) for s in
                  (strength + data["plus"], strength, strength - data["minus"])]
        constraints[state] = {
            "single_photon_upper_ps_at_B_high_central_low": bounds,
            "with_1985_photon_fraction_ps": bounds[1] * data["input_pct"] / 100,
            "milli_rho2_given_1985_B": {
                year: milli_rho2(rows[state]["X"], strength) for year, rows in EVAL.items()
            },
        }

    new = EVAL["2022"]["2172"]
    lower_2022_ps = new["half_ps"] - new["minus_ps"]
    weakest_B = COULEX["2172"]["B"] - COULEX["2172"]["minus"]
    primary_bound = constraints["2172"]["single_photon_upper_ps_at_B_high_central_low"][-1]
    # Independent check against the adjacent state. A lifetime is never counted
    # as another observation when it was itself used to infer the strength.
    control = constraints["1488"]["with_1985_photon_fraction_ps"]
    if not 7 < control < 13 or primary_bound >= lower_2022_ps:
        raise ValueError("Check the control and the ps/ns discrepancy")

    tau = INGA["tau_ps"]
    B_inga = INGA["B_Wu"] * WU
    predicted_B = INGA["photon_branch_pct"] / 100 / (
        tau * 1e-12 * RATE * (INGA["energy_keV"] / 1000) ** 5
    )
    if not math.isclose(predicted_B, B_inga, rel_tol=0.01):
        raise ValueError("Check W.u., tau and total versus photon branch")
    # Fix the two-branch normalization only for this sensitivity test.
    # X may share intensity inputs with these data. Do not pool results.
    sensitivity = {}
    for label, entry in INPUTS.items():
        (_, low, _), (_, high, _) = entry["2172"]
        photon_fraction = high / (high + low)
        strength = predicted_B * photon_fraction / (INGA["photon_branch_pct"] / 100)
        sensitivity[label] = {
            "fraction_1395_among_two": photon_fraction,
            "B_1395_given_tau_0.6": strength,
            "milli_rho2_given_tau_0.6_and_X2022": milli_rho2(new["X"], strength),
        }

    return {
        "sources": originals,
        "historical_214_sensitivity": historical_check(),
        "1957_balance": level_balance(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "branch_script_sha256": hashlib.sha256(
            Path(__file__).with_name("kr82_e2_branch_comparison.py").read_bytes()
        ).hexdigest(),
        "constants": {"R4_fm4": R4, "one_Wu_e2_fm4": WU, "photon_rate_prefactor": RATE},
        "xml_table1_rows": observed,
        "inputs": {"evaluations": EVAL, "coulex_Tables_III_IV": COULEX, "INGA_Table_I": INGA},
        "constraints": constraints,
        "T2022_low_over_1985_upper": lower_2022_ps / primary_bound,
        "max_B_1395_at_T2022_low": gamma_half_ps(COULEX["2172"]["energy_keV"], 1) / lower_2022_ps,
        "min_1985_B_printed_endpoint": weakest_B,
        "half_ps_from_INGA_tau": tau * math.log(2),
        "B_1395_check_from_tau": predicted_B,
        "B_1395_from_Wu": B_inga,
        "milli_rho2_given_INGA_B_and_X2022": milli_rho2(new["X"], B_inga),
        "milli_rho2_same_sign_endpoints": [
            milli_rho2(new["X"] + sign * new["dX"], (INGA["B_Wu"] + sign * INGA["dB_Wu"]) * WU)
            for sign in (-1, 1)
        ],
        "branch_sensitivity_fixed_tau_and_X": sensitivity,
        "scope": "Conditional scale checks only. No unit replacement, joint fit or E0 re-evaluation.",
    }


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2, allow_nan=False))

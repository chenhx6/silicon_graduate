"""Prepare or replay the private TeX locators for this particular report."""

import argparse
from collections import Counter
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import NamedTemporaryFile

FOLDER = Path(__file__).resolve().parent
ROOT = FOLDER.parents[2]
sys.path.insert(0, str(ROOT / "system/scripts"))
import report_qa as qa
from wiki_archive_gate import check_manifest, manifest_entries


def report_sections(tex, sections, table_inputs):
    text = "\n".join(line for line, mode in qa.syntax.tex_lines(tex.splitlines()) if mode)
    includes = re.findall(r"\\(?:input|include|subfile)\b\s*(?:\{([^}]+)\})?", text)
    if sorted(includes) != sorted(table_inputs):
        raise ValueError("TeX includes differ from the two approved table paths")
    commands = re.compile(r"\\(?:title|chapter|section|subsection|subsubsection)\*?\s*(?:\[[^\]]*\]\s*)?\{")
    headings = []
    for match in commands.finditer(text):
        depth = 1
        for end in range(match.end(), len(text)):
            char = text[end]
            if char in "{}" and not qa.syntax.escaped(text, end):
                depth += 1 if char == "{" else -1
                if depth == 0:
                    headings.append((text[match.end():end], match.start(), end + 1))
                    break
        else:
            raise ValueError("unclosed TeX heading")
    selected = []
    for section in sections:
        title = section["heading"]
        found = [(start, end) for heading, start, end in headings if title in heading]
        if not found and section["id"] == "bibliography":
            found = [m.span() for m in re.finditer(r"\\begin\{thebibliography\}", text)]
        if len(found) != 1:
            raise ValueError(f"{section['id']}: expected one TeX heading, found {len(found)}")
        selected.append((*found[0], section))
    if len({row[0] for row in selected}) != len(sections):
        raise ValueError("two declared sections match the same TeX heading")
    selected.sort(key=lambda row: row[0])
    bodies = {}
    for index, (_, end, section) in enumerate(selected):
        stop = selected[index + 1][0] if index + 1 < len(selected) else len(text)
        body = text[end:stop]
        if not body.strip():
            raise ValueError(f"empty section: {section['id']}")
        bodies[section["id"]] = body
    return bodies


def source_hashes(paths):
    experiment = qa.load(paths["experiment-data"])["sources"]
    if not experiment:
        raise ValueError("empty experimental source inventory")
    for name, record in experiment.items():
        original = qa.safe_path(ROOT, record["raw_path"])
        if not record["locators"] or qa.digest(original.read_bytes()) != record["sha256"]:
            raise ValueError(f"experimental locator or original identity differs: {name}")
    exact = qa.load(paths["exact-data"])
    inference = qa.load(paths["inference-data"])["inputs"]
    records = [exact[key] for key in ("script", "frozen_source", "reference")]
    records.extend(inference[key] for key in ("study_script", "frozen", "publication", "publication_supplement"))
    records.extend(inference["multipolepdm_modules"])
    records.extend(qa.load(paths["injection-suite"])["inputs"])
    records.extend(qa.load(paths["experimental-suite"])["inputs"].values())
    pdm_inputs = qa.load(paths["pdm-data"])["inputs"]
    records.extend(record for key, record in pdm_inputs.items() if key != "response_modules")
    records.extend(pdm_inputs["response_modules"])
    for record in records:
        original = qa.safe_path(ROOT, record["path"])
        if qa.digest(original.read_bytes()) != record["sha256"]:
            raise ValueError(f"calculation input identity differs: {record['path']}")
    geometry = qa.load(paths["geometry-data"])
    if not all(geometry[key] for key in ("special_angles_degrees", "finite_acceptance", "crosscheck")):
        raise ValueError("geometry data lacks the angle calculation, finite acceptance or numerical cross-check")
    if qa.safe_path(ROOT, qa.load(paths["prior-art"])["manifest"]) != paths["prior-manifest"]:
        raise ValueError("prior-art inventory points to a different research archive")
    failures = check_manifest(ROOT, paths["prior-manifest"])
    if failures:
        raise ValueError(f"prior-art archive identity: {failures[0]}")


def figure_captions(tex, contract, paths):
    text = "\n".join(line for line, mode in qa.syntax.tex_lines(tex.splitlines()) if mode)
    graphics = list(re.finditer(r"\\includegraphics(?:\[[^\]]*\])?\s*\{([^}]+)\}", text))
    figures = next(check["figures"] for check in contract["checks"] if check["id"] == "figures")
    if len(graphics) != len(figures):
        raise ValueError("figure inventory differs from the delivery contract")
    for index, (graphic, figure) in enumerate(zip(graphics, figures), 1):
        actual = (paths["tex"].parent / graphic[1]).resolve()
        if actual != paths[figure["artifact"]].resolve():
            raise ValueError(f"figure {index} refers to the wrong file")
        stop = graphics[index].start() if index < len(graphics) else len(text)
        caption = re.search(r"\\caps\{图\s*(\d+)\}\s*\\quad\s*", text[graphic.end():stop])
        if not caption or int(caption[1]) != index or not text[graphic.end() + caption.end():].startswith(figure["label"]):
            raise ValueError(f"number or caption does not match figure {index}")


def injection_rows(spec, suite, frozen):
    required = {(tuple(angle), sign * magnitude) for angle in spec["ratio_angles_deg"]
                for sign in spec["signs"] for magnitude in spec["absolute_delta"]}
    centers, runs, table_data = {}, [], {}
    cases = suite["cases"]
    frozen_rows = [row for group in ("old_injections", "new_injections") for row in frozen[group] if row["mode"] == "P_ADO"]
    if set(cases) != {row["id"] for row in frozen_rows}:
        raise ValueError("injection identifiers differ from frozen P_ADO inputs")
    for source in frozen_rows:
        ident = source["id"]
        case = cases[ident]
        job = source["input"]
        angles = tuple(job["geometry"][key]["directions"][0]["theta_deg"] for key in ("ratio_group_a", "ratio_group_b"))
        center = tuple(job["observations"][key]["value"] for key in ("P", "R_ADO"))
        key = (angles, case["delta0"])
        if key in centers or case["id"] != ident or case["geometry"] != ident[0] or case["delta0"] != source["delta_truth"] or tuple(case["center_P_R"]) != center:
            raise ValueError(f"duplicate or misidentified injection center: {ident}")
        if case["s0"] != source["sigma_over_i_truth"] or not case["center_inverse"]["roots"]:
            raise ValueError(f"injected alignment or center roots missing: {ident}")
        centers[key] = ident
        settings = set()
        for name, work in case["working_errors"].items():
            pair = tuple(work["u_P_R"])
            if len(pair) != 2 or min(pair) <= 0 or pair in settings:
                raise ValueError(f"invalid or repeated measurement error pair: {ident}/{name}")
            settings.add(pair)
            for level in ("68.27", "95"):
                intervals = work["levels"][level]
                if not intervals["delta_intervals"] or not intervals["s_intervals"]:
                    raise ValueError(f"missing projected intervals: {ident}/{name}/{level}")
            table_data[(ident, pair[0])] = work["levels"]
            runs.append(f"{ident}/{name}")
        if settings != {tuple(pair) for pair in spec["measurement_errors_P_R"]}:
            raise ValueError(f"incomplete measurement error grid: {ident}")
    if set(centers) != required:
        raise ValueError("injection geometries and signed mixing ratios do not cover the contracted grid")
    for row in suite["brief_table"]:
        key = (row["id"], row["u_P"])
        levels = table_data.pop(key, None)
        if levels is None or row["injected_delta"] != cases[row["id"]]["delta0"]:
            raise ValueError(f"unmatched or duplicate injection table row: {key}")
        for label, level in (("68", "68.27"), ("95", "95")):
            if row[label]["delta"] != levels[level]["delta_intervals"] or row[label]["s"] != levels[level]["s_intervals"]:
                raise ValueError(f"injection table input differs from its computed intervals: {key}/{label}")
    if table_data:
        raise ValueError("injection table input omits a calculated error scenario")
    return sorted(centers.values()), sorted(runs)


def experimental_rows(spec, inputs, results):
    sources = qa.records(inputs, "cases")
    cases = qa.records(results, "cases")
    if sources.keys() != cases.keys() or {row["nuclide"] for row in sources.values()} != set(spec["experimental_nuclides"]):
        raise ValueError("experimental inventory differs by transition or nuclide")
    rows = []
    for ident, source in sources.items():
        case = cases[ident]
        for field in ("nuclide", "energy", "Ji", "Jf", "P", "R", "uP", "uR", "quoted_errors", "geometry_id", "applicability"):
            if source[field] != case[field]:
                raise ValueError(f"experimental source/result identity differs: {ident}/{field}")
        if not source["locator"]:
            raise ValueError(f"missing primary-source locator: {ident}")
        if source["applicability"]["ready"]:
            if not isinstance(case["best_fit"], dict) or case["evaluation"] == "not_applicable":
                raise ValueError(f"expected evaluated measurement: {ident}")
            qa.number(case["best_fit"]["q_min"])
            for level in ("68.27", "95"):
                if type(case["compatible"][level]) is not bool or level not in case["confidence_delta"] or level not in case["confidence_s"]:
                    raise ValueError(f"missing interval/compatibility result: {ident}/{level}")
        elif source["applicability"]["scope"] == "pure_control" and all(source[key] is not None for key in ("P", "R", "uP", "uR")):
            if case["evaluation"] != "pure_forward_control" or case["confidence_delta"] is not None:
                raise ValueError(f"fixed multipole control reported as a mixing-ratio fit: {ident}")
            qa.number(case["best_fit"]["q_min"])
        elif case["evaluation"] != "not_applicable" or case["best_fit"] is not None or not source["applicability"]["reason"]:
            raise ValueError(f"missing scope boundary or unexpected fit: {ident}")
        rows.append(f"{ident} ({case['nuclide']}, {case['energy']} keV, {case['evaluation']})")
    return sorted(rows)


def coverage_ledger(contract, paths, statement):
    totals = re.search(r"(\d+)\s*个精确注入中心.*?(\d+)\s*个误差场景", statement)
    if not totals:
        raise ValueError("coverage passage does not identify its center and error-case totals")
    spec = contract["suite_coverage"]
    centers, runs = injection_rows(spec, qa.load(paths["injection-suite"]), qa.load(paths["frozen"]))
    inputs = qa.load(paths["experimental-inputs"])
    results = qa.load(paths["experimental-suite"])
    rows = experimental_rows(spec, inputs, results)
    table_ids = re.findall(r"^\s*([ON]\d+)\s*&", paths["injection-table"].read_text(encoding="utf-8"), re.M)
    if Counter(table_ids) != Counter(centers):
        raise ValueError("injection table and calculated center identifiers differ")
    all_lines = Counter((row["nuclide"], qa.number(row["energy"])) for row in results["cases"])
    mixed_lines = Counter((row["nuclide"], qa.number(row["energy"])) for row in results["cases"] if row["evaluation"] != "pure_forward_control")
    table_text = paths["experimental-table"].read_text(encoding="utf-8")
    labels = re.findall(r"\{\}\^\{(\d+)\}\\mathrm\{([A-Za-z]+)\}\\\s+([\d.]+)\\\)", table_text)
    table_lines = Counter((mass + element, qa.number(energy)) for mass, element, energy in labels)
    if mixed_lines - table_lines or table_lines - all_lines:
        raise ValueError("experimental table misses an expected transition or contains an extra transition")
    figure_text = subprocess.run(["pdftotext", "-layout", str(paths["fig-experimental-suite"]), "-"],
                                 capture_output=True, check=True, timeout=30).stdout.decode("utf-8")
    figure_rows = re.findall(r"^\s*(\d+[A-Z][a-z]?)\s+([\d.]+)\s+keV\b", figure_text, re.M)
    if Counter((isotope, qa.number(energy)) for isotope, energy in figure_rows) != all_lines:
        raise ValueError("figure 4 labels do not match the full three-nuclide transition inventory")
    ledger = []
    for title, declaration, items in (
        ("注入中心", f"正文登记中心共 {totals[1]} 个。", centers),
        ("误差案例", f"正文登记误差案例共 {totals[2]} 组。", runs),
        ("实测跃迁", f"冻结输入登记跃迁共 {len(inputs['cases'])} 条。", rows),
    ):
        ledger += ["## " + title, "", declaration, "", *["- " + item for item in items], ""]
    return "\n".join(ledger)


def pdm_counts(paths):
    suite = qa.load(paths["pdm-data"])
    injections = qa.load(paths["injection-suite"])["cases"]
    measured = qa.load(paths["experimental-suite"])["cases"]
    expected = {}
    for ident, case in injections.items():
        for setting, work in case["working_errors"].items():
            expected[f"{ident}_{setting}"] = (case["center_P_R"], work["u_P_R"], case["delta0"])
    eligible = {case["id"] for case in measured if case["evaluation"] in ("mixed_delta_I_1", "mixed_spin_control")}
    for case in measured:
        if case["id"] in eligible:
            expected[case["id"]] = ([case["P"], case["R"]], [case["uP"], case["uR"]], None)
    if set(suite["excluded_experimental_cases"]) != {case["id"] for case in measured} - eligible or expected.keys() != suite["cases"].keys():
        raise ValueError("matched PDM set differs from the actual eligible injection/measurement sets")
    hits = 0
    tolerance = suite["contract"]["angle_comparison_atol_deg"]
    for ident, (center, errors, injected) in expected.items():
        row = suite["cases"][ident]
        if row["id"] != ident or row["center_P_R"] != center or row["u_P_R"] != errors:
            raise ValueError(f"matched PDM inputs differ from the direct case: {ident}")
        comparison = row["fine"]["level_comparisons"]["95"]["hdi_contains_truth"]
        if injected is None:
            if row["injected_truth"] is not None or comparison is not None:
                raise ValueError(f"experimental PDM row has a truth-membership classification: {ident}")
            continue
        truth = row["injected_truth"]
        if truth["delta"] != injected:
            raise ValueError(f"PDM injection truth differs: {ident}")
        intervals = row["fine"]["pdm"]["angle_HDI"]["95"]["xi_deg_intervals"]
        inside = any(left - tolerance <= truth["xi_deg"] <= right + tolerance for left, right in intervals)
        if inside is not comparison:
            raise ValueError(f"95% angular HDI and truth-membership flag differ: {ident}")
        hits += int(inside)
    summary = suite["summary"]
    if summary["experiments"]["cases"] != len(eligible) or summary["injections"]["cases"] != len(expected) - len(eligible):
        raise ValueError("PDM cohort sizes differ from the underlying matched records")
    if summary["injections"]["by_level"]["95"]["hdi_contains_truth"] != hits:
        raise ValueError("PDM summary differs from the injection interval recount")
    return {"source_sha256": qa.digest(paths["pdm-data"].read_bytes()), "case_count": len(expected),
            "injections": len(expected) - len(eligible), "measured": len(eligible), "injection_hdi95_contains_truth": hits}


def make_projection(contract, paths):
    locators = qa.load(paths["locators"])
    sections = contract["sections"]
    tex = paths["tex"].read_text(encoding="utf-8-sig")
    figure_captions(tex, contract, paths)
    table_inputs = [paths[a["id"]].relative_to(paths["tex"].parent).as_posix() for a in contract["artifacts"] if a["kind"] == "source-text"]
    bodies = report_sections(tex, sections, table_inputs)
    records = {section["id"]: [] for section in sections}
    claim_ids = {check["id"] for check in contract["checks"] if check["type"] == "claim"}
    if set(locators["claims"]) != claim_ids or set(locators["metrics"]) != {m["id"] for m in contract["metrics"]}:
        raise ValueError("private claim/metric inventory differs from contract")
    for ident, row in locators["claims"].items():
        qa.nonempty(row, ("section", "quote"))
        if bodies[row["section"]].count(row["quote"]) != 1:
            raise ValueError(f"claim passage is absent or ambiguous in final TeX: {ident}")
        records[row["section"]].append(f"主张定位 {ident}")
    expected = {"tex_sha256": qa.digest(paths["tex"].read_bytes()), "metrics": {}}
    counts = pdm_counts(paths)
    counts_text = json.dumps(counts, ensure_ascii=False, indent=2) + "\n"
    for metric in contract["metrics"]:
        ident = metric["id"]
        row = locators["metrics"][ident]
        values = qa.selected(bodies[row["section"]], {"prefix": row["prefix"], "suffix": row["suffix"]})
        shown = qa.number(values[0].replace("−", "-"))
        places = metric["decimals"]
        if -shown.as_tuple().exponent != places:
            raise ValueError(f"unexpected display precision: {ident}")
        source = metric["source"]
        data_path = paths[source["artifact"]]
        data = counts if source["artifact"] == "pdm-counts" else qa.load(data_path)
        source_bytes = counts_text.encode() if source["artifact"] == "pdm-counts" else data_path.read_bytes()
        raw_value = qa.number(qa.pointer(data, source["pointer"]))
        expected["metrics"][ident] = {
            **source, "sha256": qa.digest(source_bytes), "section": row["section"],
            "source_value": str(raw_value), "decimals": places, "displayed": str(shown),
            "rounded_source_value": str(raw_value.quantize(Decimal(1).scaleb(-places))),
        }
        records[row["section"]].append(f"正文读数 {ident} = {shown} [1]")
    lines = [f"TeX SHA-256 `{qa.digest(paths['tex'].read_bytes())}`", ""]
    for section in sections:
        lines += ["## " + section["heading"], "", *records[section["id"]], ""]
    return {
        "content": "\n".join(lines).rstrip() + "\n",
        "expected": json.dumps(expected, ensure_ascii=False, indent=2) + "\n",
        "coverage-ledger": coverage_ledger(contract, paths, locators["claims"]["full-suite-coverage"]["quote"]),
        "pdm-counts": counts_text,
    }


def check_compilation(contract, paths):
    log = paths["log"].read_text(encoding="utf-8", errors="replace")
    if re.search(r"(?:Reference|Citation).{0,240}undefined|There were undefined|multiply.defined|Rerun to get", log, re.I):
        raise ValueError("final compile log has unresolved or unstable references")
    for artifact in contract["artifacts"]:
        if artifact["kind"] == "source-text" and paths[artifact["id"]].name not in "".join(log.splitlines()):
            raise ValueError(f"table input was not read in the final build: {artifact['id']}")
    build = qa.load(paths["build"])
    if not build.get("command") or build.get("cwd") != paths["tex"].parent.relative_to(ROOT).as_posix():
        raise ValueError("build record needs the actual compiler command and report directory")
    event = qa.safe_path(ROOT, build["event"])
    if build["event_sha256"] != qa.digest(event.read_bytes()):
        raise ValueError("final compiler event changed since the build was bound")
    for name, digest in build.get("transcript_sha256", {}).items():
        if qa.digest(qa.safe_path(ROOT, name).read_bytes()) != digest:
            raise ValueError(f"compiler transcript changed since the build was bound: {name}")
    log_pages = re.search(r"Output written on\s+(?:\S*/)?report\.pdf\s+\((\d+)\s+pages?", log)
    pdf_check = next(item for item in contract["checks"] if item["id"] == "pdf-pages")
    if not log_pages or int(log_pages[1]) != pdf_check["pages"]:
        raise ValueError("final XeLaTeX log page count differs from the PDF contract")
    pdf_text = subprocess.run(["pdftotext", "-layout", str(paths["pdf"]), "-"], capture_output=True, check=True, timeout=60).stdout.decode("utf-8")
    compact = "".join(pdf_text.split())
    for section in contract["sections"]:
        if section["heading"] not in compact:
            raise ValueError(f"section marker absent from final PDF: {section['id']}")


def check_boundaries(paths):
    result = qa.load(paths["boundary-data"])
    if result["schema"] != "pado.boundary-validation.v1" or result["input"] != paths["inference-data"].name or result["input_sha256"] != qa.digest(paths["inference-data"].read_bytes()):
        raise ValueError("CLI boundary record and its actual inference input differ")
    required = {
        "L04_135Pr_747.3_keV", "N02_missed_width_minimum", "L04_narrow_strong_alignment",
        "L04_finite_near_pure_E2", "L04_finite_s_near_isotropy", "O02_pure_E2_join", "L04_isotropic_strictly_inside",
    }
    for ident in required:
        case = result["cases"][ident]
        level = case["result"]["levels"]["95"]
        if not case["result"]["certificate"] or not level["charts"] or not level["boundaries"] or case["exact_ratio_witness"]["accepted"] is not True:
            raise ValueError(f"incomplete CLI boundary evidence: {ident}")
    synthetic = result["synthetic"]
    if any(synthetic[key]["accepted"] is not True for key in ("unequal_denominators", "isolated_exact_contact")):
        raise ValueError("missing rational witness for a synthetic boundary test")
    if synthetic["isotropic_point_without_finite_width_tail"] != "included" or synthetic["zero_denominator_t0"] != "excluded":
        raise ValueError("synthetic endpoint handling differs from the declared regression")
    if set(synthetic["budget_fallbacks"]) != {"max_boxes", "time_limit", "degree_limit"}:
        raise ValueError("incomplete boundary solver budget diagnostics")


def check_final_archive(paths):
    manifest = paths["study-manifest"]
    failures = check_manifest(ROOT, manifest)
    if failures:
        raise ValueError(f"final research archive identity: {failures[0]}")
    archived = {entry["path"] for entry in manifest_entries(ROOT, manifest)}
    project = paths["tex"].parent
    expected = {path.relative_to(ROOT).as_posix() for ident, path in paths.items()
                if path.is_relative_to(project) and ident not in {"brief", "study-manifest"}}
    if expected - archived:
        raise ValueError(f"final archive lacks declared study files: {sorted(expected - archived)}")


def bind_build(contract, paths, event_path):
    event = qa.load(qa.safe_path(ROOT, event_path))
    qa.nonempty(event, ("operator", "pdf_sha256", "cwd"))
    expected_cwd = paths["tex"].parent.relative_to(ROOT).as_posix()
    command = ["xelatex", "-no-shell-escape", "-halt-on-error", "-file-line-error", "-interaction=nonstopmode", "report.tex"]
    codes = event["exit_codes"]
    if event["cwd"] != expected_cwd or event["command"] != command:
        raise ValueError("build event does not describe the agreed final XeLaTeX invocation")
    if not isinstance(codes, list) or len(codes) != 2 or any(type(code) is not int for code in codes):
        raise ValueError("both observed process exit codes are required")
    transcripts = {}
    if isinstance(event["evidence"], list):
        names = qa.strings(event["evidence"], "XeLaTeX transcripts")
        if len(names) != len(codes):
            raise ValueError("compiler transcripts and reported invocations differ in count")
        for name, code in zip(names, codes):
            content = qa.safe_path(ROOT, name).read_bytes()
            if not code and (b"This is XeTeX" not in content or b"Output written on report.pdf" not in content):
                raise ValueError(f"successful XeLaTeX invocation is missing from its transcript: {name}")
            transcripts[name] = qa.digest(content)
    else:
        qa.nonempty(event, ("evidence",))
    check = next(item for item in contract["checks"] if item["id"] == "compiled")
    files = {aid: qa.digest(paths[aid].read_bytes()) for aid in check["targets"]}
    if event["pdf_sha256"] != files["pdf"]:
        raise ValueError("reported final PDF differs from current PDF")
    if not re.search(r"Output written on\s+(?:\S*/)?report\.pdf\s+\(\d+\s+pages?", paths["log"].read_text(encoding="utf-8", errors="replace")):
        raise ValueError("final log does not identify report.pdf and its pages")
    record = {
        **event, "schema": "wiki-report-build-v1",
        "exit_code": next((code for code in codes if code), 0), "files": files,
        "event": event_path, "event_sha256": qa.digest(qa.safe_path(ROOT, event_path).read_bytes()),
        "transcript_sha256": transcripts,
    }
    qa.atomic_json(paths["build"], record)
    print(json.dumps({"build": paths["build"].name, "exit_codes": codes, "files": len(files)}))


def check_render_manifest(paths):
    visual = qa.load(paths["visual"])
    manifest = qa.load(qa.safe_path(ROOT, visual["render_manifest"]))
    if manifest["pdf_sha256"] != qa.digest(paths["pdf"].read_bytes()) or manifest["pdf_sha256"] != visual["files"]["pdf"]:
        raise ValueError("page render and visual audit refer to different PDF bytes")
    keys = ("page", "path", "sha256")
    rendered = sorted(tuple(page[key] for key in keys) for page in manifest["pages"])
    reviewed = sorted(tuple(page[key] for key in keys) for page in visual["pages"])
    if not rendered or reviewed != rendered:
        raise ValueError("visual inventory differs from the original render-pages manifest")
    for page in visual["pages"]:
        qa.nonempty(page, ("observation",))


def accept():
    manifest = (FOLDER / "contract.json").relative_to(ROOT).as_posix()
    receipt = (FOLDER / "qa.local.json").relative_to(ROOT).as_posix()
    checker = [sys.executable, "system/scripts/report_qa.py"]
    command = [*checker, "check", manifest, "--receipt", receipt]
    if (ROOT / receipt).is_file():
        command.extend(["--previous", receipt])
    checked = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
    result = json.loads(checked.stdout)
    if checked.returncode not in (0, 1) or qa.load(ROOT / receipt)["run_id"] != result["run_id"]:
        raise ValueError(f"check did not save this run's receipt: {result.get('error', checked.stderr)}")
    verified = subprocess.run([*checker, "verify", receipt], cwd=ROOT, capture_output=True, text=True)
    verification = json.loads(verified.stdout)
    record = {
        "run_id": result["run_id"], "receipt": receipt,
        "receipt_sha256": qa.digest((ROOT / receipt).read_bytes()), "contract_sha256": result["contract_sha256"],
        "pdf_sha256": result["artifacts"]["pdf"]["sha256"], "check_exit": checked.returncode,
        "verify_exit": verified.returncode, **verification,
    }
    qa.atomic_json(FOLDER / f"verify-{result['run_id']}.local.json", record)
    qa.atomic_json(FOLDER / "verify.local.json", record)
    print(json.dumps(record, ensure_ascii=False, indent=2))
    return checked.returncode or verified.returncode


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("readiness", "prepare", "verify", "hashes", "bind-build", "accept"))
    parser.add_argument("check_id", nargs="?", choices=("compiled", "visual-audit", "science-audit"))
    parser.add_argument("--event", help="repository-relative record of the actual final build")
    args = parser.parse_args()
    contract = qa.load(FOLDER / "contract.json")
    paths = {item["id"]: qa.safe_path(ROOT, item["path"]) for item in contract["artifacts"]}
    if args.action == "bind-build":
        if not args.event or args.check_id:
            parser.error("bind-build requires --event")
        return bind_build(contract, paths, args.event)
    if args.event:
        parser.error("--event is only for bind-build")
    if args.action == "readiness":
        qa.validate(ROOT, contract)
        actual = ""
        if paths["tex"].is_file():
            actual = "\n".join(line for line, mode in qa.syntax.tex_lines(paths["tex"].read_text(encoding="utf-8-sig").splitlines()) if mode)
        print(json.dumps({
            "contract": contract["id"], "version": contract["version"],
            "view_matches": paths["sop"].is_file() and paths["sop"].read_text(encoding="utf-8") == qa.render_view(contract),
            "missing_artifacts": [aid for aid, path in paths.items() if not path.is_file()],
            "tex_inputs": re.findall(r"\\(?:input|include|subfile)\s*\{([^}]+)\}", actual),
            "scope": "contract and artifact presence only",
        }, ensure_ascii=False, indent=2))
        return
    if args.action == "hashes":
        if not args.check_id:
            parser.error("hashes requires a check ID")
        check = next(item for item in contract["checks"] if item["id"] == args.check_id)
        print(json.dumps({aid: qa.digest(paths[aid].read_bytes()) for aid in check["targets"]}, indent=2))
        return
    if args.check_id:
        parser.error("only hashes takes a check ID")
    source_hashes(paths)
    for aid, text in make_projection(contract, paths).items():
        path = paths[aid]
        encoded = text.encode("utf-8")
        if not path.is_file() or path.read_bytes() != encoded:
            if args.action != "prepare":
                raise ValueError(f"local projection missing or stale: {aid}")
            if path.parent != FOLDER or ".local." not in path.name:
                raise ValueError("private projection destination is outside the report QA directory")
            with NamedTemporaryFile(dir=FOLDER, delete=False) as handle:
                handle.write(encoded)
            Path(handle.name).replace(path)
    if args.action in ("verify", "accept"):
        check_compilation(contract, paths)
        check_render_manifest(paths)
        check_boundaries(paths)
        check_final_archive(paths)
    if args.action == "accept":
        return accept()
    print(json.dumps({"action": args.action, "contract": contract["id"], "projections": ["content", "expected", "coverage-ledger", "pdm-counts"]}))


if __name__ == "__main__":
    try:
        sys.exit(run())
    except (KeyError, IndexError, InvalidOperation, OSError, ValueError, subprocess.SubprocessError) as error:
        sys.exit(f"P–ADO QA: {error}")

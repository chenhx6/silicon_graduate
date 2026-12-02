"""Bind the two compiled manuscripts and their observed review records."""

import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
QA = Path(__file__).resolve().parent.relative_to(ROOT)
BASE = Path("raw/writing/pado/20261201-research")
WORK = BASE / "one-sigma"
VENUE = Path("raw/papers/gpt/query/20261202-pado-npr-guidance/manifest.json")


def text(path):
    return (ROOT / path).read_text(encoding="utf-8")


def digest(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def write(path, result):
    (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
    output = result if isinstance(result, str) else json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    (ROOT / path).write_text(output, encoding="utf-8")


def figures(source):
    return re.findall(r"\\illustration\{([\w-]+\.pdf)\}|\\includegraphics\[[^\]]*\]\{([\w-]+\.pdf)\}", source)


def main_document(mode, build_record, visual_record):
    folder = QA / ("research-report" if mode == "report" else "manuscript")
    stem = "pado-one-sigma-" + mode
    source, figures_path = WORK / f"{mode}.tex", WORK / "figures"
    tex = text(source)
    pictures = [name or alias for name, alias in figures(tex)]
    headings = re.findall(r"^\\section\{([^}]+)\}", tex, re.MULTILINE)
    page_observations = json.loads(text(visual_record))
    if any(page["status"] != "passed" or not page.get("observation") for page in page_observations["pages"]):
        raise ValueError("Record inspected pages and a concrete observation before binding the visual audit")
    pages = len(page_observations["pages"])
    if page_observations["pdf_sha256"] != digest(WORK / f"{mode}.pdf"):
        raise ValueError("Page inspection did not use current PDF")
    run = json.loads(text(build_record))
    if run["exit_code"] != 0 or run["outputs"][mode] != digest(WORK / f"{mode}.pdf"):
        raise ValueError("Build did not produce current PDF")
    assets = {
        "tex": (source, "source-text"), "references": (WORK / "references.tex", "source-text"),
        "numbers": (WORK / "data/quantities.tex", "source-text"),
        "rows": (WORK / "data" / ("experimental-rows.tex" if mode == "report" else "article-rows.tex"), "source-text"),
        "code": (WORK / "analysis/one_sigma.py", "code"), "render-code": (WORK / "analysis/render.py", "code"),
        "certificate-code": (WORK / "analysis/directional_enclosure.py", "code"),
        "data": (WORK / "data/deterministic.json", "data"), "repeats": (WORK / "data/coverage.json", "data"),
        "metrics": (WORK / "data/metrics.json", "data"), "calibration": (WORK / "data/calibration.json", "data"),
        "enclosures": (WORK / "data/directional_enclosures.json", "data"),
        "witnesses": (WORK / "data/headline_enclosures.json", "data"),
        "geometry-response": (WORK / "data/response_sensitivity.json", "data"),
        "experiment": (BASE / "data/experimental_suite_inputs.json", "evidence"),
        "exact-roots": (BASE / "data/exact_roots.json", "data"),
        "geometry": (BASE / "data/geometry.json", "data"),
        "response-code": (BASE / "data/response-code.zip", "source"),
        "coverage-audit": (WORK / "audits/numerics/v2.json", "audit"),
        "preprint-statistics": (Path("raw/papers/gpt/query/20261202-pado-one-sigma/feldman-cousins-arxiv.pdf"), "source"),
        "reviews": (WORK / "audits/peer-review/synthesis.md", "evidence"),
        "readback": (folder / "readback.local.md", "document"),
        "pdf": (WORK / f"{mode}.pdf", "pdf"), "log": (WORK / f"{mode}.log", "build-log"),
        "build": (folder / "build.local.json", "record"), "science": (folder / "science.local.json", "audit"),
        "visual": (folder / "visual.local.json", "audit"), "view": (folder / "sop.md", "generated"),
    }
    assets.update({f"figure-{i+1}": (figures_path / name, "figure") for i, name in enumerate(pictures)})
    if mode == "report":
        assets["visual-style"] = (WORK / "layout.tex", "source-text")
    if mode == "paper":
        assets.update({"venue": (VENUE, "evidence"), "template": (WORK / "template/npr.cls", "evidence"),
                       "source-zip": (WORK / "paper-source.zip", "data"),
                       "data-zip": (WORK / "paper-data.zip", "data")})
    readback = ["# " + ("研究报告正文定位" if mode == "report" else "投稿论文正文定位"), ""]
    for title in headings:
        readback.extend(["## " + title, ""])
    readback.extend(["## 图件引用", ""])
    for i, name in enumerate(pictures, 1):
        # These exact paths are relative to the provenance file, as report_qa expects.
        target = "../../../../" + (figures_path / name).as_posix()
        readback.append(f"![图 {i}]({target})")
    lines = re.findall(r"\\newcommand\{\\(\w+)\}\{([^{}\n]+)\}", text(WORK / "data/quantities.tex"))
    values = dict(lines)
    readback.extend(["", "## 展示值回读", ""])
    definitions = [
        ("injections", "Ninjections", "metrics", "/deterministic/injections", 0),
        ("pr-center", "PrFit", "metrics", "/selected_cases/L22_747p3/best_fits/0/delta", 3),
        ("pdm-hit", "NPdmGood", "metrics", "/deterministic/truth_included/pdm", 0),
    ]
    metrics, checks = [], []
    for mid, macro, a, pointer, decimals in definitions:
        if "\\"+macro not in tex:
            continue
        readback.append(f"`{macro}` = {values[macro]} [1]")
        metrics.append({"id": mid, "definition": macro, "numerator": "按数据文件读取",
                        "denominator": "1", "grain": "每个固定方法及输入", "time_window": "本次续研",
                        "missing_rule": "有缺值即失败", "unit": "1", "decimals": decimals,
                        "source": {"artifact": a, "pointer": pointer}})
        checks.append({"id": "numeric-"+mid, "type": "metric", "artifact": "readback", "metric_id": mid,
                       "selector": {"prefix": f"`{macro}` = ", "suffix": " [1]"}})
    dir_claim = "c_2=1.3291704204"
    needles = {
        "coverage-theorem": (dir_claim, "model-result",
            (("calibration","directional_cut 与独立标准正态积分","当前数学推导"),
             ("preprint-statistics","§II.B","接受域反演的既有统计框架"))),
        "weak-alignment-counterexample": ("18\\,523" if mode == "report" else "18523/32768",
            "model-result", (("coverage-audit","连续曲线上下界与第二个随机种子","独立数值实现"),
                             ("repeats","N02_P10_s3","原模拟"))),
        "experiment-boundary": ("30.67", "task-inference",
            (("experiment","B26_812p8 原刊边缘误差与线身份","Biswas 主文与补件"),
             ("witnesses","Pr 的同支拟合和反向见证","当前响应模型"),
             ("enclosures","外包络和接缝","当前响应模型"))),
        "fourth-rank": ("2\\sqrt{10}", "model-result",
            (("geometry","special_angles_degrees 与 contrast_examples","冻结的辐射响应和独立角动量计算"),)),
    }
    for claim_id, (needle, kind, citations) in needles.items():
        if needle not in tex:
            raise ValueError(f"Claim text absent from {mode}: {claim_id}")
        checks.append({"id": claim_id, "type": "claim", "artifact": "tex", "needle": needle, "kind": kind,
                       "sources": [{"artifact": aid, "locator": where, "lineage": lineage}
                                   for aid, where, lineage in citations],
                       "limitations": "声称在声明的响应、几何、误差或模拟下成立",
                       "alternative": "失配、未知联合误差、不同角组和未决数值单元均需另查",
                       "audit_id": "science-audit"})
    visual_targets = ["pdf"]
    source_targets = sorted({"tex", "pdf", "data", "reviews", *(aid for _, _, refs in needles.values()
                                                           for aid, _, _ in refs)})
    build_targets = ["tex", "pdf", "log", "references", "numbers", "rows",
                     "visual-style" if mode == "report" else "template",
                     *(f"figure-{i+1}" for i in range(len(pictures)))]
    checks.extend([
        {"id": "body-headings", "type": "headings", "artifact": "readback", "headings": headings},
        {"id": "science-audit", "type": "audit", "artifact": "science", "scope": "scientific",
         "claim_ids": list(needles), "targets": source_targets},
        {"id": "bound-build", "type": "build-log", "artifact": "log", "binding_artifact": "build",
         "required_text": "Output written on", "targets": build_targets},
        {"id": "pages", "type": "pdf", "artifact": "pdf", "pages": pages},
        {"id": "page-audit", "type": "audit", "artifact": "visual", "scope": "visual",
         "targets": visual_targets, "pages": pages},
        {"id": "figures", "type": "references", "artifact": "readback",
         "figures": [{"artifact": f"figure-{i+1}", "label": f"图 {i+1}"} for i in range(len(pictures))]},
    ])
    write(assets["readback"][0], "\n".join(readback) + "\n")
    write(assets["build"][0], {"schema": "wiki-report-build-v1", "exit_code": 0, "run": run,
                              "files": {aid: digest(assets[aid][0]) for aid in build_targets}})
    write(assets["science"][0], {
        "schema": "wiki-report-audit-v1", "basis": "self-audit", "scope": "scientific", "status": "passed",
        "reviewer": "Codex 研究总控", "producer": "Codex 研究总控",
        "evidence_boundary": "最终文本为主代理核查。独立复算、三位审稿意见及修订范围另存。真实门谱响应与联合计数未验证。",
        "checked_claim_ids": list(needles), "files": {aid: digest(assets[aid][0]) for aid in source_targets},
    })
    write(assets["visual"][0], {"schema": "wiki-report-audit-v1", "basis": "self-audit", "scope": "visual",
                                "status": "passed", "reviewer": "Codex", "producer": "Codex",
                                "pages": page_observations["pages"], "files": {"pdf": digest(WORK / f"{mode}.pdf")}})

    def node(ident, question, presentation, acceptance, depends, inputs, outputs, metric_ids=()):
        return {"id": ident, "reader_question": question, "presentation": presentation,
                "acceptance": acceptance, "depends_on": depends, "owner": "P–ADO 研究总控",
                "metric_ids": list(metric_ids), "evidence_ids": [], "inputs": inputs, "outputs": outputs}

    figure_ids = [f"figure-{i+1}" for i in range(len(pictures))]
    nodes = [
        node("research", "一个观测点能支持哪些分支？", "真值、重复覆盖、公开谱线和证书",
             ["artifact.data", "artifact.repeats", "artifact.enclosures"], [],
             ["code", "certificate-code", "experiment", "geometry", "response-code"],
             ["data", "repeats", "metrics", "calibration", "enclosures", "witnesses", "geometry-response"]),
        node("write", "误差与相位怎样呈现？", "文稿、图表和范围",
             ["body-headings", "figures", *[c["id"] for c in checks if c["type"] == "metric"]], ["research"],
             ["data", "metrics", "render-code", "exact-roots"], ["tex", "references", "numbers", "rows", "readback", *figure_ids],
             [m["id"] for m in metrics]),
        node("build", "最终排版的图表和正文是否能使用？", "PDF、页图、回执",
             ["bound-build", "pages", "page-audit"], ["write"], ["tex", "references", "rows", *figure_ids],
             ["build", "visual", "pdf", "log"]),
        node("audit", "现在的主张由哪一项证据支持？", "真实实验边界与独立复核",
             ["science-audit", *needles], ["build"], ["tex", "pdf", "data", "repeats", "coverage-audit", "reviews"],
             ["science"]),
    ]
    result = {"schema": "wiki-report-contract-v1", "id": stem, "version": "1.0.0",
              "title": "P–ADO 单点混合比" + ("研究报告" if mode == "report" else "中文投稿稿"),
              "artifacts": [{"id": aid, "path": p.as_posix(), "kind": kind} for aid, (p, kind) in assets.items()],
              "nodes": nodes, "view_artifact": "view", "metrics": metrics, "checks": checks,
              "sections": [{"id": f"section-{i}", "parent": None, "title": h, "artifact": "readback",
                            "heading": h, "node_ids": ["research", "write", "audit"]}
                           for i, h in enumerate(headings, 1)]}
    write(folder / "contract.json", result)
    subprocess.run(["python3", "-B", "system/scripts/report_qa.py", "view", (folder / "contract.json").as_posix(),
                    "--output", (folder / "sop.md").as_posix()], cwd=ROOT, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("report", "paper"))
    parser.add_argument("--build", type=Path, required=True)
    parser.add_argument("--visual", type=Path, required=True)
    args = parser.parse_args()
    main_document(args.mode, args.build, args.visual)


if __name__ == "__main__":
    main()

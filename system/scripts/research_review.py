"""Review packets, source dependencies and exception-driven research questions."""

from __future__ import annotations

import csv
import hashlib
import io
from collections import Counter, defaultdict
from math import isfinite

if __package__:
    from .research_discovery import generation_tasks, route_tags, transfers
else:
    from research_discovery import generation_tasks, route_tags, transfers


def required_text(obj, key):
    value = obj.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{key} must be nonempty text")
    return value


def names(obj, key):
    values = obj.get(key, [])
    if not isinstance(values, list) or any(
        not isinstance(value, str) or not value.strip() for value in values
    ):
        raise ValueError(f"{key} must be a list of nonempty strings")
    if len(set(values)) != len(values):
        raise ValueError(f"duplicate {key}")
    return values


def objects(obj, key):
    items = obj.get(key, [])
    if not isinstance(items, list) or not all(isinstance(item, dict) for item in items):
        raise ValueError(f"{key} must be an array of objects")
    return items


def _number(value):
    return type(value) is int or (type(value) is float and isfinite(value))


def inspect_observation(item):
    """Compare the supplied interval only. No outlier rejection or significance test."""
    for key in ("label", "unit", "locator"):
        required_text(item, key)
    if "kind" in item and item["kind"] not in {
        "experiment",
        "calculation",
        "simulation",
        "derived",
        "statistic",
    }:
        raise ValueError("unknown kind or display-only values")
    bounds = item.get("expected")
    if (
        not isinstance(bounds, list)
        or len(bounds) != 2
        or not all(map(_number, bounds))
        or bounds[0] > bounds[1]
        or "observed" not in item
    ):
        raise ValueError("expected ordered finite bounds and an observed value or null")
    value = item["observed"]
    if value is None:
        flag = "missing"
        check = "查阈值、背景、效率、分析窗和负对照，量化缺失对机制区分的影响"
    elif not _number(value):
        raise ValueError("observed must be finite or null")
    elif not bounds[0] <= value <= bounds[1]:
        flag = "outside"
        check = "回读该点的单位、符号、输入版本与误差，比较响应偏移和机制变化两种预测"
    else:
        flag = "within"
        check = None
    return {**item, "flag": flag, "check": check}


def screen_table(data, source):
    """Screen every row of a declared comparison table. Preserve original strings."""
    required = {"label", "observed", "lower", "upper", "unit", "locator", "kind"}
    reader = csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline=""), strict=True)
    columns = reader.fieldnames or []
    if len(columns) != len(set(columns)) or not required <= set(columns):
        raise ValueError(f"expected unique CSV columns including {sorted(required)}")
    rows = []
    counts = Counter()
    for row in reader:
        if None in row or None in row.values():
            raise ValueError(f"misaligned columns at line {reader.line_num}")
        result = inspect_observation(
            {
                "label": row["label"],
                "unit": row["unit"],
                "locator": row["locator"],
                "kind": row["kind"],
                "observed": float(row["observed"]) if row["observed"].strip() else None,
                "expected": [float(row["lower"]), float(row["upper"])],
            }
        )
        counts[result["flag"]] += 1
        rows.append({"line": reader.line_num, "original": row, "observation": result})
    if not rows:
        raise ValueError("no comparison rows")
    return {"source": source, "sha256": hashlib.sha256(data).hexdigest(), "counts": counts, "rows": rows}


def review_packets(question, hypothesis, inputs):
    """Distribute questions first. Do not send one reviewer's verdict to another."""
    route = hypothesis["route"]
    shared = {
        "question": question,
        "id": hypothesis["id"],
        "context": route["context"],
        "observable": route["observable"],
        "inputs": inputs,
        "read_only": True,
    }
    auditor = {
        **shared,
        "role": "auditor",
        "check": hypothesis["minimum_check"],
        "task": "从原件独立复核量定义、输入谱系与可用范围，记录已见信息和未决处",
    }
    skeptic = {
        **shared,
        "role": "skeptic",
        "prediction": hypothesis["prediction"],
        "task": "构造最强替代解释，寻找会推翻预测的观测和适用边界",
    }
    return [auditor, skeptic]


def _review_round(cycle, objections, lineages, leads):
    cid = cycle["id"]
    hid = cycle["hypothesis_id"]
    actors = {}
    for review in objects(cycle, "reviews"):
        for field in ("role", "actor", "locator", "finding", "next_check", "exposure"):
            required_text(review, field)
        role = review["role"]
        if role not in ("auditor", "skeptic") or role in actors:
            raise ValueError("each review role must be unique and either auditor or skeptic")
        actors[role] = review["actor"]
        for assumption in names(review, "assumptions"):
            objections[assumption].add(cid)
        for lineage in names(review, "lineages"):
            lineages[lineage].add(cid)
        leads.append(
            {
                "from": cid,
                "parent": hid,
                "trigger": role,
                "question": review["finding"],
                "check": review["next_check"],
                "locator": review["locator"],
            }
        )
    mode = "incomplete"
    if len(actors) == 2:
        mode = "self-audit" if len(set(actors.values())) == 1 else "distinct-actors"
    return {"cycle": cid, "review_mode": mode, "actors": actors}


def _inspect_rows(cycle, observations, leads):
    cid = cycle["id"]
    hid = cycle["hypothesis_id"]
    for raw in objects(cycle, "observations"):
        result = inspect_observation(raw)
        observations.append({"cycle": cid, "observation": result})
        if result["flag"] != "within":
            leads.append(
                {
                    "from": cid,
                    "parent": hid,
                    "trigger": result["flag"],
                    "question": f"{result['label']} 的偏离或缺失能否用测量条件解释？",
                    "check": result["check"],
                    "locator": result["locator"],
                }
            )


def review_results(record):
    """Reconstruct review history and shared risks from the original cycles."""
    assumptions = defaultdict(set)
    lineages = defaultdict(set)
    objections = defaultdict(set)
    observations = []
    rounds = []
    leads = []
    hypotheses = {h["id"]: h for h in record["hypotheses"]}
    for hid, h in hypotheses.items():
        route = h.get("route", {})
        for label in names(route, "assumptions"):
            assumptions[label].add(hid)
    for cycle in record["cycles"]:
        cid = cycle["id"]
        hid = cycle["hypothesis_id"]
        for evidence in cycle.get("evidence", []):
            lineages[evidence["lineage"]].add(cid)
        _inspect_rows(cycle, observations, leads)
        if cycle["action"]["state"] != "executed":
            continue
        rounds.append(_review_round(cycle, objections, lineages, leads))
        if cycle["outcome"] in ("refutes", "no-material-change"):
            h = hypotheses[hid]
            leads.append(
                {
                    "from": cid,
                    "parent": hid,
                    "trigger": cycle["outcome"],
                    "constraint": cycle.get("failure_constraint", cycle["belief_revision"]),
                    "question": h["alternative"],
                    "check": cycle["next_action"],
                    "transfer": transfers(route_tags(h)),
                }
            )

    def shared(groups):
        return {key: sorted(ids) for key, ids in groups.items() if len(ids) > 1}

    for premise, ids in shared(objections).items():
        leads.append(
            {
                "from": ids,
                "trigger": "recurring-objection",
                "question": f"撤销共同前提「{premise}」后，哪些预测还能区分？",
                "check": "选择一个不依赖该前提的独立对照，写出预期与反驳条件",
            }
        )
    if leads:
        followup = next((q for q in leads if q["trigger"] == "recurring-objection"), leads[-1])
        tasks = generation_tasks(followup["question"])
    else:
        tasks = []
    return {
        "shared_assumptions": shared(assumptions),
        "shared_lineages": shared(lineages),
        "recurring_objections": shared(objections),
        "rounds": rounds,
        "observations": observations,
        "leads": leads,
        "regeneration_tasks": tasks,
    }

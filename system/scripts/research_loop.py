"""Derive a research decision from one canonical research-cycle record."""

from __future__ import annotations

from collections import Counter, defaultdict
from copy import deepcopy
from itertools import product

if __package__:
    from .research_discovery import (
        generation_tasks,
        overlap_pairs,
        route_tags,
        transfers,
    )
    from .research_review import (
        inspect_observation,
        names,
        objects,
        required_text,
        review_packets,
        review_results,
    )
    from .wiki_learning_deadline import aware_datetime
    from .wiki_research_cycle import SCHEMA, SHA256, exploration_review, validate_record
else:
    from research_discovery import (
        generation_tasks,
        overlap_pairs,
        route_tags,
        transfers,
    )
    from research_review import (
        inspect_observation,
        names,
        objects,
        required_text,
        review_packets,
        review_results,
    )
    from wiki_learning_deadline import aware_datetime
    from wiki_research_cycle import SCHEMA, SHA256, exploration_review, validate_record


VALUES = ("discriminate", "verify", "explore")
ROUTES = {
    "evidence": ["wiki-evidence-query", "get-paper", "research-archive"],
    "model": ["phys-model", "sympy", "test"],
    "data": ["analy", "uncertainty-and-units", "test"],
    "statistics": ["statistical-analysis", "zhu-experimental-statistics"],
    "transfer": ["wiki-evidence-query", "phys-model", "test"],
}


def positive(value, key):
    if type(value) is not int or value < 1:
        raise ValueError(f"{key} must be a positive integer")
    return value


def check_binding(binding):
    if not isinstance(binding, dict):
        raise TypeError("expected a file binding")
    required_text(binding, "path")
    if not SHA256.fullmatch(required_text(binding, "sha256")):
        raise ValueError("expected sha256")


def _validate_config(config):
    if "deadline" in config:
        aware_datetime(config["deadline"], "deadline")
    if "scope" in config:
        required_text(config, "scope")
    if "budget" in config:
        positive(config["budget"], "budget")
    if "control" in config:
        control = config["control"]
        if not isinstance(control, dict) or control.get("state") not in (
            "pause",
            "stop",
            "finish",
            "exhaust",
        ):
            raise ValueError("invalid control state")
        required_text(control, "reason")
    for key in ("mechanisms", "methods"):
        names(config, key)
    for label, binding in config.get("inputs", {}).items():
        if not label.strip():
            raise ValueError("empty input label")
        check_binding(binding)


def _validate_route(h):
    route = h.get("route")
    if "route" not in h:
        return  # Historical cards are available for comparison only.
    if not isinstance(route, dict):
        raise TypeError("route must be an object")
    for field in ("mechanism", "observable", "method", "context"):
        required_text(route, field)
    for field in ("assumptions", "requires", "revive_on"):
        names(route, field)
    positive(route.get("cost", 1), "cost")
    if route.get("value", "explore") not in VALUES:
        raise ValueError("invalid route value")
    if route.get("task", "evidence") not in ROUTES:
        raise ValueError("unknown task category")
    if "test_id" in route:
        required_text(route, "test_id")
        required_text(route, "equivalence_basis")
    if h.get("disposition") not in (None, "active", "rejected"):
        raise ValueError("unknown route disposition")
    _validate_transfer(route)


def _validate_transfer(route):
    if route.get("task") == "transfer" and "transfer" not in route:
        raise ValueError("a transfer requires its boundary test")
    if "transfer" in route:
        transfer = route["transfer"]
        if not isinstance(transfer, dict):
            raise TypeError("transfer must describe a mapping and a boundary test")
        for field in ("source", "mapping", "constraint"):
            required_text(transfer, field)
        inspect_observation(transfer)


def _validate_pending(config, record):
    if "pending" in config:
        pending = config["pending"]
        if not isinstance(pending, dict):
            raise TypeError("pending must identify an action")
        for key in ("run_id", "hypothesis_id", "checkpoint", "check"):
            required_text(pending, key)
        names(pending, "input_hashes")
        if pending["hypothesis_id"] not in {h["id"] for h in record["hypotheses"]}:
            raise ValueError("pending refers to an unknown hypothesis")


def _validate_execution(cycle):
    if "spent" in cycle:
        positive(cycle["spent"], "spent")
    if "artifact_sha256" in cycle:
        check_binding({"path": cycle["action"].get("artifact"), "sha256": cycle["artifact_sha256"]})
        if cycle["action"]["state"] != "executed" or cycle["verification"]["basis"] == "not-performed":
            raise ValueError("bound results must have execution and verification")
        names(cycle, "input_hashes")
        names(cycle, "input_ids")
    assessments = cycle.get("assessments", {})
    if not isinstance(assessments, dict):
        raise TypeError("assessments must map hypothesis IDs to judgments and locators")
    for assessment in assessments.values():
        if not isinstance(assessment, dict):
            raise TypeError("invalid assessment")
        required_text(assessment, "locator")
        required_text(assessment, "revision")
    if cycle["action"]["state"] == "planned" and (
        cycle.get("reviews") or cycle.get("observations") or assessments
    ):
        raise ValueError("planned action cannot supply review results or observations")


def validate(record):
    errors = validate_record(record)
    if errors:
        raise ValueError("; ".join(errors))
    config = record.get("exploration", {})
    if not isinstance(config, dict) or not isinstance(config.get("inputs", {}), dict):
        raise TypeError("exploration and inputs must be objects")
    _validate_config(config)
    _validate_pending(config, record)
    for hypothesis in record["hypotheses"]:
        _validate_route(hypothesis)
    for cycle in record["cycles"]:
        _validate_execution(cycle)


def _planned(hypothesis):
    return {
        "id": "plan-" + required_text(hypothesis, "id"),
        "hypothesis_id": hypothesis["id"],
        "action": {"state": "planned", "description": required_text(hypothesis, "minimum_check")},
        "selection_reason": "待比较可行性、区分能力与已有检验",
        "evidence": [],
        "verification": {"basis": "not-performed", "scope": "计划"},
        "outcome": "not-executed",
        "belief_revision": "计划阶段，保留原判断",
        "next_action": hypothesis["minimum_check"],
    }


def start(event):
    candidates = objects(event, "hypotheses")
    record = {
        "schema": SCHEMA,
        "question": required_text(event, "question"),
        "exploration": event.get("exploration", {}),
        "hypotheses": candidates,
        "cycles": [_planned(h) for h in candidates],
    }
    validate(record)
    if "pending" in record["exploration"] or "control" in record["exploration"]:
        raise ValueError("start cannot import an existing run state")
    if any("route" not in h for h in candidates):
        raise ValueError("new proposals need route descriptors")
    return record


def _context(h):
    route = h["route"]
    return route["context"], route["observable"], route["method"]


def _cell(h):
    route = h["route"]
    return route["mechanism"], route["method"]


def _check(h, hashes):
    # Only an explicitly justified test_id can bridge different wording.
    route = h["route"]
    test = (
        ("id", route["test_id"]) if "test_id" in route else ("text", " ".join(h["minimum_check"].split()))
    )
    return (
        _context(h),
        route.get("task", "evidence"),
        test,
        tuple(sorted(route.get("assumptions", []))),
        tuple(sorted(route.get("requires", []))),
        tuple(sorted(hashes)),
    )


def _opportunities(record, history, inputs):
    cards = [(h["id"], h) for h in record["hypotheses"]]
    evidence = []
    for path, old in history:
        tried = {c["hypothesis_id"]: c for c in old["cycles"] if c["action"]["state"] == "executed"}
        for h in old["hypotheses"]:
            ref = f"{path}#{h['id']}"
            cards.append((ref, h))
            if h.get("disposition") == "rejected":
                needed = names(h.get("route", {}), "revive_on")
                previous = tried.get(h["id"], {}).get("input_hashes", [])
                evidence.append(
                    {
                        "id": ref,
                        "constraint": h["rejection_reason"],
                        "condition": h["revival_condition"],
                        "missing": sorted(set(needed) - inputs.keys()),
                        "candidate": _new_material(needed, inputs, previous),
                    }
                )
        for cycle in old["cycles"]:
            if cycle["outcome"] == "refutes":
                evidence.append(
                    {
                        "id": f"{path}#{cycle['id']}",
                        "constraint": cycle["failure_constraint"],
                        "locator": cycle["action"]["artifact"],
                    }
                )
    return {"possible_overlap": overlap_pairs(cards), "prior_constraints": evidence}


def _control(config, now, remaining):
    control = config.get("control")
    if control:
        return control["state"], control["reason"]
    if "deadline" in config and now >= aware_datetime(config["deadline"]):
        return "deadline", config["deadline"]
    if remaining is not None and remaining <= 0:
        return "budget", "no effort remains"
    return None


def _queue(ready, current, held):
    queue = []
    tests = {}
    for _, item in sorted(ready, key=lambda pair: pair[0]):
        h = current[item["id"]]
        signature = _check(h, item["input_hashes"])
        if signature in tests:
            primary = tests[signature]
            primary["also_assess"].append({"id": h["id"], "prediction": h["prediction"]})
            held[h["id"]] = {"reason": "shared-test", "with": primary["id"]}
        else:
            item["also_assess"] = []
            tests[signature] = item
            queue.append(item)
    return queue


def _prior_tests(current, cycles):
    visits = Counter()
    completed = {}
    stalled = set()
    for cycle in cycles:
        h = current[cycle["hypothesis_id"]]
        if "route" not in h:
            continue
        if cycle["action"]["state"] == "planned":
            if cycle.get("run_id"):
                stalled.add(_cell(h))
            continue
        visits[_cell(h)] += 1
        if cycle["outcome"] in ("no-material-change", "refutes"):
            stalled.add(_cell(h))
        else:
            stalled.discard(_cell(h))
        if "artifact_sha256" in cycle:
            completed[_check(h, names(cycle, "input_hashes"))] = cycle

    return visits, stalled, completed


def _new_material(revival, inputs, previous):
    return set(revival) <= inputs.keys() and any(
        inputs[key]["sha256"].lower() not in previous for key in revival
    )


def _prerequisites(h, latest, inputs):
    route = h["route"]
    rejected = h.get("disposition") == "rejected"
    if not rejected and latest and latest["action"]["state"] == "executed":
        return {"reason": "already-executed", "cycle": latest["id"], "next": latest["next_action"]}
    if "transfer" in route:
        result = inspect_observation(route["transfer"])
        if result["flag"] != "within":
            return {"reason": "transfer-boundary", "test": result}
    required = set(route.get("requires", []))
    if rejected:
        revival = route.get("revive_on", [])
        previous = set(latest.get("input_hashes", [])) if latest else set()
        if not _new_material(revival, inputs, previous):
            return {
                "reason": "rejected",
                "condition": h["revival_condition"],
                "constraint": h["rejection_reason"],
                "missing": sorted(set(revival) - inputs.keys()),
            }
        required.update(revival)
    if route.get("task") == "data" and not required:
        return {"reason": "data-identity", "next": "identify the data and bind a verified input"}
    if missing := required - inputs.keys():
        return {"reason": "missing-input", "missing": sorted(missing)}
    return {"inputs": {key: inputs[key] for key in sorted(required)}}


def _schedule(config, current, cycles, last, inputs, remaining):
    visits, stalled, completed = _prior_tests(current, cycles)
    cells = defaultdict(list)
    held = {}
    ready = []
    for hid, h in current.items():
        if "route" not in h:
            held[hid] = {"reason": "legacy-review"}
            continue
        route = h["route"]
        cell = _cell(h)
        cells[cell].append(hid)
        prerequisites = _prerequisites(h, last.get(hid), inputs)
        if "reason" in prerequisites:
            held[hid] = prerequisites
            continue
        bindings = prerequisites["inputs"]
        cost = route.get("cost", 1)
        hashes = sorted({b["sha256"].lower() for b in bindings.values()})
        check = _check(h, hashes)
        if check in completed:
            shared = completed[check]
            held[hid] = {
                "reason": "reuse-result",
                "cycle": shared["id"],
                "prediction_to_assess": h["prediction"],
                "assessment": shared.get("assessments", {}).get(hid),
            }
            continue
        if remaining is not None and cost > remaining:
            held[hid] = {"reason": "cost", "cost": cost}
            continue
        rank = (cell in stalled, visits[cell], VALUES.index(route.get("value", "explore")), cost, hid)
        ready.append(
            (
                rank,
                {
                    "id": hid,
                    "cost": cost,
                    "inputs": bindings,
                    "input_hashes": hashes,
                    "mode": "retest" if h.get("disposition") == "rejected" else "test",
                    "check": h["minimum_check"],
                    "visits": visits[cell],
                    "previously_stalled": cell in stalled,
                },
            )
        )

    mechanisms = set(config.get("mechanisms", [])) | {m for m, _ in cells}
    methods = set(config.get("methods", [])) | {m for _, m in cells}
    matrix = [
        {"mechanism": m, "method": t, "ids": cells[m, t], "executions": visits[m, t]}
        for m, t in product(sorted(mechanisms), sorted(methods))
    ]
    queue = _queue(ready, current, held)
    return matrix, queue, held


def _blind_spots(matrix, ledger, question):
    """An empty cell suggests a question, never a mandatory experiment."""
    gaps = [cell for cell in matrix if not cell["ids"]]
    if not gaps:
        return
    for gap in gaps:
        gap["question"] = (
            f"能否用「{gap['method']}」区分「{gap['mechanism']}」与最强替代解释？"
            "哪个输入能使两者预测分离，什么条件会让检验失效？"
        )
    if not ledger["regeneration_tasks"]:
        ledger["regeneration_tasks"] = generation_tasks(f"{question} {gaps[0]['question']}")


def decide(record, *, inputs, artifacts, history, now):
    """inputs and artifacts are freshly verified by the caller on every resume."""
    validate(record)
    config = record.get("exploration", {})
    ledger = review_results(record)
    current = {h["id"]: h for h in record["hypotheses"]}
    executed = [c for c in record["cycles"] if c["action"]["state"] == "executed"]
    spent = sum(c.get("spent", 0) for c in executed)
    remaining = config["budget"] - spent if "budget" in config else None
    last = {c["hypothesis_id"]: c for c in executed}
    matrix, queue, held = _schedule(config, current, record["cycles"], last, inputs, remaining)
    _blind_spots(matrix, ledger, record["question"])
    report = {
        "question": record["question"],
        "spent": spent,
        "remaining": remaining,
        "deadline": config.get("deadline"),
        "scope": config.get("scope", record["question"]),
        "recovery": exploration_review(record),
        "matrix": matrix,
        "held": held,
        "queue": queue,
        "review": ledger,
        "changed_artifacts": artifacts,
        "pending": config.get("pending"),
        **_opportunities(record, history, inputs),
    }
    stop = _control(config, now, remaining)
    if stop and stop[0] in ("pause", "stop"):
        report.update(decision=stop[0], reason=stop[1])
    elif artifacts:
        report.update(decision="recheck", reason="verify missing or changed work before reuse")
    elif stop:
        report.update(decision=stop[0], reason=stop[1])
    elif "pending" in config:
        report.update(
            decision="recover", reason="inspect the existing run before collecting or releasing it"
        )
    elif queue:
        chosen = queue[0]
        h = current[chosen["id"]]
        turning = bool(executed and executed[-1]["outcome"] in ("refutes", "no-material-change"))
        task = h["route"].get("task", "evidence")
        report.update(
            decision="pivot" if turning else "execute",
            selected=chosen,
            reason="prefer unstalled, less visited cells, then discriminating value, cost and ID",
            dispatch={"task": task, "skills": ROUTES[task]},
            review_tasks=review_packets(record["question"], h, chosen["inputs"]),
            transfer=transfers(route_tags(h)),
        )
    elif any(
        item["reason"]
        in ("missing-input", "data-identity", "cost", "rejected", "transfer-boundary", "legacy-review")
        for item in held.values()
    ):
        report.update(decision="blocked", reason="resolve prerequisites or propose a different test")
    else:
        report.update(
            decision="regenerate", reason="review outcomes and blind spots before another proposal"
        )
    return report


def _result(event, decision):
    selected = decision.get("selected")
    if not selected or selected["id"] != event.get("hypothesis_id"):
        raise ValueError("result must match the current selected action")
    assessments = event.get("assessments", {})
    linked = {item["id"] for item in selected["also_assess"]}
    if not isinstance(assessments, dict) or assessments.keys() - linked:
        raise ValueError("assessments must refer to hypotheses sharing the selected test")
    cycle = {
        key: event[key]
        for key in (
            "id",
            "hypothesis_id",
            "evidence",
            "outcome",
            "verification",
            "failure_constraint",
            "belief_revision",
            "next_action",
            "validation",
            "absent_companion",
            "independent_lineages_claimed",
            "reviews",
            "observations",
            "assessments",
        )
        if key in event
    }
    artifact = event.get("artifact")
    check_binding(artifact)
    cycle.update(
        action={"state": "executed", "description": selected["check"], "artifact": artifact["path"]},
        selection_reason=decision["reason"],
        artifact_sha256=artifact["sha256"],
        input_ids=sorted(selected["inputs"]),
        input_hashes=selected["input_hashes"],
        spent=positive(event.get("spent", selected["cost"]), "spent"),
    )
    if decision["remaining"] is not None and cycle["spent"] > decision["remaining"]:
        raise ValueError("insufficient remaining budget")
    verification = cycle.get("verification")
    if not isinstance(verification, dict) or verification.get("basis") == "not-performed":
        raise ValueError("verify the artifact before recording a result")
    missing = any(row.get("observed") is None for row in objects(cycle, "observations"))
    if cycle.get("outcome") == "refutes" and missing:
        absence = cycle.get("absent_companion")
        if not isinstance(absence, dict) or type(absence.get("used_as_falsifier")) is not bool:
            raise ValueError("specify whether the missing observation was used as a falsifier")
    return cycle


def _retire(updated, config, event):
    hid = required_text(event, "hypothesis_id")
    card = next((item for item in updated["hypotheses"] if item["id"] == hid), None)
    if card is None or "route" not in card or card.get("disposition") == "rejected":
        raise ValueError("retire requires an active route")
    revival = names(event, "revive_on")
    if revival and set(revival) <= config.get("inputs", {}).keys():
        raise ValueError("revival must require new inputs")
    card.update(
        disposition="rejected",
        rejection_reason=required_text(event, "reason"),
        revival_condition=required_text(event, "condition"),
    )
    card["route"]["revive_on"] = revival


def _propose(updated, config, event):
    new = objects(event, "hypotheses")
    bindings = event.get("inputs", {})
    if not isinstance(bindings, dict) or not (bindings or new):
        raise ValueError("supply new hypotheses or new inputs")
    known = config.setdefault("inputs", {})
    if known.keys() & bindings.keys():
        raise ValueError("input version already registered; bind a new ID")
    known.update(bindings)
    for h in new:
        if "route" not in h:
            raise ValueError("new proposals need route descriptors")
        updated["hypotheses"].append(h)
        updated["cycles"].append(_planned(h))


def _close_or_pause(record, event, decision):
    kind = event["kind"]
    state = decision["decision"]
    if kind == "finish" and (
        state == "pause"
        or decision["pending"]
        or decision["changed_artifacts"]
        or not any(c.get("artifact_sha256") for c in record["cycles"])
    ):
        raise ValueError("finish requires a verified execution")
    if kind == "exhaust" and state not in ("regenerate", "blocked"):
        raise ValueError("review outstanding actions before exhaustion")
    return {"state": kind, "reason": required_text(event, "reason")}


def _begin(record, config, event, decision):
    selected = decision.get("selected")
    if not selected or selected["id"] != event.get("hypothesis_id"):
        raise ValueError("begin requires the selected action")
    run = required_text(event, "run_id")
    if any(c.get("run_id") == run for c in record["cycles"]):
        raise ValueError("run_id already used")
    config["pending"] = {
        "run_id": run,
        "hypothesis_id": selected["id"],
        "input_hashes": selected["input_hashes"],
        "check": selected["check"],
        "checkpoint": required_text(event, "checkpoint"),
    }


def _recover(record, config, event, decision):
    pending = config.pop("pending")
    if event.get("run_id") != pending["run_id"]:
        raise ValueError("verify the pending run_id first")
    hid = pending["hypothesis_id"]
    if event["kind"] == "release":
        # Retain a failed attempt without turning it into experimental evidence.
        record["cycles"].append(
            {
                "id": "release-" + pending["run_id"],
                "hypothesis_id": hid,
                "run_id": pending["run_id"],
                "action": {"state": "planned", "description": pending["check"]},
                "selection_reason": required_text(event, "reason"),
                "outcome": "not-executed",
                "evidence": [],
                "verification": {"basis": "not-performed", "scope": pending["checkpoint"]},
                "belief_revision": "未取得可核验结果",
                "next_action": required_text(event, "next_action"),
            }
        )
        return
    selected = next((item for item in decision["queue"] if item["id"] == hid), None)
    if (
        event["kind"] != "result"
        or not selected
        or selected["check"] != pending["check"]
        or selected["input_hashes"] != pending["input_hashes"]
    ):
        raise ValueError("verify pending inputs and collect the result or release the run")
    cycle = _result(event, {**decision, "selected": selected})
    cycle["run_id"] = pending["run_id"]
    record["cycles"].append(cycle)


def _work(updated, config, event, decision):
    kind = event["kind"]
    if decision["pending"]:
        _recover(updated, config, event, decision)
    elif kind == "begin":
        _begin(updated, config, event, decision)
    elif kind == "retire":
        _retire(updated, config, event)
    elif kind == "propose":
        _propose(updated, config, event)
    elif kind == "result":
        if "run_id" in event:
            raise ValueError("no pending run")
        updated["cycles"].append(_result(event, decision))
    else:
        raise ValueError("unknown event kind")


def advance(record, event, decision):
    """Apply a single coordinator event to a copy. No execution or writes here."""
    updated = deepcopy(record)
    config = updated.setdefault("exploration", {})
    kind = required_text(event, "kind")
    state = decision["decision"]
    if state in ("stop", "finish", "exhaust"):
        raise ValueError("closed research record")
    if kind in ("pause", "stop", "finish", "exhaust"):
        config["control"] = _close_or_pause(record, event, decision)
    elif kind == "resume":
        if state != "pause":
            raise ValueError("only paused work can resume")
        del config["control"]
    elif state in ("pause", "deadline", "budget", "recheck"):
        raise ValueError(f"cannot advance while {state}")
    else:
        _work(updated, config, event, decision)
    validate(updated)
    return updated

"""Research Go: discover questions, plan a round, or record one verified event."""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

if __package__:
    from .literature_learning import file_hash
    from .research_discovery import expertise, frontier, project_links, question_topic
    from .research_loop import advance, decide, positive, start, validate
    from .research_review import screen_table
    from .wiki_lint import release_metadata
    from .wiki_research_cycle import BLOCK, SCHEMA, load_records
else:
    from literature_learning import file_hash
    from research_discovery import expertise, frontier, project_links, question_topic
    from research_loop import advance, decide, positive, start, validate
    from research_review import screen_table
    from wiki_lint import release_metadata
    from wiki_research_cycle import BLOCK, SCHEMA, load_records


READABLE = {"knowledge", "outputs", "tmp", "system"}


def local_path(root, value, allowed):
    path = root / value
    relative = path.relative_to(root)
    if (
        not relative.parts
        or relative.parts[0] not in allowed
        or any(part.startswith(".") for part in relative.parts)
        or path.resolve() != path
    ):
        raise ValueError("use a local path inside the permitted Wiki directories without symlinks")
    return path


def verified(root, binding, record_path):
    if Path(binding["path"]).is_absolute():
        raise ValueError("file bindings require repository-relative paths")
    path = local_path(root, binding["path"], READABLE | {"raw"})
    if path == record_path:
        raise ValueError("record cannot bind its own mutable content")
    return path.is_file() and file_hash(path) == binding["sha256"].lower()


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _json(text):
    def invalid(number):
        raise ValueError(f"invalid JSON number: {number}")

    return json.loads(text, object_pairs_hook=_unique, parse_constant=invalid)


def _block(path, data, number):
    text = data.decode("utf-8")
    if path.suffix == ".json":
        if number not in (None, 1):
            raise ValueError("JSON contains one record")
        return _json(text.removeprefix("\ufeff")), (0, len(text))
    if path.suffix != ".md":
        raise ValueError("expected Markdown or JSON")
    blocks = list(BLOCK.finditer(text))
    if len(blocks) > 1 and number is None:
        raise ValueError("choose one research-cycle with --block")
    index = 1 if number is None else number
    if not 1 <= index <= len(blocks):
        raise ValueError("research-cycle block not found")
    block = blocks[index - 1]
    return _json(block[1]), block.span(1)


def _render(record, before, span):
    text = before.decode("utf-8")
    newline = "\r\n" if "\r\n" in text else "\n"
    payload = json.dumps(record, ensure_ascii=False, allow_nan=False, indent=2).replace("\n", newline)
    return (text[: span[0]] + payload + newline + text[span[1] :]).encode("utf-8")


def _commit(path, before, data):
    """One writer owns a record. Never replace an intervening edit or stale snapshot."""
    lock = path.with_name(path.name + ".research.lock")
    try:
        lock.touch(exist_ok=False)
    except FileExistsError:
        raise ValueError("research record locked; inspect the current writer") from None
    try:
        if __package__:
            from .wiki_citation_io import publish
        else:
            from wiki_citation_io import publish
        try:
            publish(path, before, data)
        except ValueError as exc:
            raise ValueError("record changed during update; plan again") from exc
    finally:
        lock.unlink(missing_ok=True)


def _plan(root, path, record, snapshot, history, block):
    validate(record)
    registered = record.get("exploration", {}).get("inputs", {})
    inputs = {key: binding for key, binding in registered.items() if verified(root, binding, path)}
    changed = []
    for cycle in record["cycles"]:
        if "artifact_sha256" in cycle:
            binding = {"path": cycle["action"]["artifact"], "sha256": cycle["artifact_sha256"]}
            keys = set(cycle.get("input_ids", []))
            available = {inputs[key]["sha256"].lower() for key in keys & inputs.keys()}
            if (
                not verified(root, binding, path)
                or not keys <= inputs.keys()
                or set(cycle.get("input_hashes", [])) != available
            ):
                changed.append(cycle["id"])
    report = decide(
        record, inputs=inputs, artifacts=changed, history=history, now=dt.datetime.now().astimezone()
    )
    subject = record["question"]
    if "selected" in report:
        card = next(h for h in record["hypotheses"] if h["id"] == report["selected"]["id"])
        route = card["route"]
        subject = " ".join(
            [
                subject,
                card["claim"],
                card["prediction"],
                card["minimum_check"],
                route["context"],
                route["mechanism"],
                route["observable"],
                route["method"],
            ]
        )
    report["expertise"] = expertise(root, subject)
    if "dispatch" in report:
        specialists = [skill for hint in report["expertise"] for skill in hint["skills"]]
        dispatch = report["dispatch"]
        dispatch["skills"] = list(dict.fromkeys([*dispatch["skills"], *specialists]))
    report["unverified_inputs"] = sorted(registered.keys() - inputs.keys())
    # Bind edits to both the file contents and the requested Markdown block.
    version = hashlib.sha256(snapshot)
    version.update(path.relative_to(root).as_posix().encode("utf-8"))
    version.update(f"\nblock={block if block is not None else 1}".encode())
    report["base"] = version.hexdigest()
    return report


def _read_event(root, path, args):
    event = None
    if args.command == "advance":
        relative = path.relative_to(root)
        if not (
            (relative.parts[0] == "tmp" and path.suffix == ".json")
            or (
                relative.parts[:2] in {("knowledge", "projects"), ("knowledge", "research-notes")}
                and path.suffix == ".md"
            )
        ):
            raise ValueError("write only a scratch JSON record or a project or research-note block")
        source = (
            sys.stdin.read()
            if args.event == "-"
            else local_path(root, args.event, {"tmp"}).read_text(encoding="utf-8")
        )
        event = _json(source)
        if not isinstance(event, dict):
            raise TypeError("expected an event object")

    return event


def _history(root, path, values):
    histories = []
    seen = set()
    for value in values:
        other = local_path(root, value, READABLE)
        if other == path or other.suffix not in (".json", ".md"):
            raise ValueError("history must be another research record")
        if other in seen:
            continue
        seen.add(other)
        for index, item in enumerate(load_records(other), 1):
            validate(item)
            histories.append((f"{other.relative_to(root).as_posix()}:{index}", item))
    return histories


def coordinate(root, args):
    path = local_path(root, args.path, READABLE)
    histories = _history(root, path, args.history)
    event = _read_event(root, path, args)
    if event and event.get("kind") == "start":
        if path.exists() or path.suffix != ".json" or args.block is not None:
            raise ValueError("start requires a new tmp JSON record")
        updated = start(event)
        before, span = None, (0, 0)
    else:
        before = path.read_bytes()
        record, span = _block(path, before, args.block)
        report = _plan(root, path, record, before, histories, args.block)
        if event is None:
            return report
        if event.get("base") != report["base"]:
            raise ValueError("stale base; plan again before submitting this event")
        updated = advance(record, event, report)

    data = _render(updated, before or b"", span)
    report = _plan(root, path, updated, data, histories, args.block)
    new_bindings = (
        event.get("exploration", {}).get("inputs", {})
        if event["kind"] == "start"
        else event.get("inputs", {})
    )
    if set(report["unverified_inputs"]).intersection(new_bindings):
        raise ValueError("unverified new input; keep unavailable names in requires until the file is ready")
    if report["changed_artifacts"] and event["kind"] == "result":
        raise ValueError("missing or changed artifact")
    if not args.preview:
        _commit(path, before, data)
    return {**report, "written": not args.preview}


def _discover(root, args):
    positive(args.limit, "limit")
    if args.offset < 0:
        raise ValueError("offset must be nonnegative")
    pages = {}
    for value in ["knowledge/questions.md", *args.pages]:
        path = local_path(root, value, {"knowledge"})
        if path.suffix != ".md":
            raise ValueError("frontier expects knowledge Markdown pages")
        pages[path.relative_to(root).as_posix()] = path.read_text(encoding="utf-8-sig")
    if not args.pages:
        for name in project_links(pages["knowledge/questions.md"]):
            value = f"knowledge/projects/{name}.md"
            path = local_path(root, value, {"knowledge"})
            if path.is_file():
                pages[value] = path.read_text(encoding="utf-8-sig")
    report = frontier(pages, args.topic, args.limit, args.offset)
    subject = args.topic
    if not subject and report["candidates"]:
        subject = question_topic(report["candidates"][0]["text"])
    report["expertise"] = expertise(root, subject)
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", action="store_true", help="show the installed Wiki release and record schema")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    commands = parser.add_subparsers(dest="command")
    discover = commands.add_parser("frontier", help="scan open questions and selected knowledge pages")
    discover.add_argument("pages", nargs="*")
    discover.add_argument("--topic", default="")
    discover.add_argument("--limit", type=int, default=10)
    discover.add_argument("--offset", type=int, default=0)
    screen = commands.add_parser("screen", help="inspect a declared CSV comparison without dropping rows")
    screen.add_argument("path")
    for name in ("plan", "advance"):
        command = commands.add_parser(
            name, help="read a record" if name == "plan" else "apply one coordinator event"
        )
        command.add_argument("path")
        command.add_argument("--block", type=int, help="1-based Markdown record number")
        command.add_argument(
            "--history", action="append", default=[], help="compare another project record"
        )
        if name == "advance":
            command.add_argument("event", help="tmp JSON path or - for stdin")
            command.add_argument("--preview", action="store_true", help="validate without writing")
    args = parser.parse_args(argv)
    if args.version:
        citation = Path(__file__).resolve().parents[2] / "CITATION.cff"
        try:
            version, _ = release_metadata(citation.read_text(encoding="utf-8-sig"))
        except (OSError, ValueError) as exc:
            parser.error(f"cannot read Wiki release: {exc}")
        print(f"Research Go V{version} ({SCHEMA})")
        return 0
    root = args.root.resolve()
    try:
        if not args.command or args.command == "frontier":
            if not args.command:
                args = parser.parse_args(["frontier"])
            report = _discover(root, args)
        elif args.command == "screen":
            path = local_path(root, args.path, READABLE | {"raw"})
            if path.suffix.lower() != ".csv":
                raise ValueError("screen expects CSV")
            report = screen_table(path.read_bytes(), path.relative_to(root).as_posix())
        else:
            report = coordinate(root, args)
        print(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False))
    except (TypeError, ValueError, OSError, RuntimeError, csv.Error) as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

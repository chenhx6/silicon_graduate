"""Check complete local deliverables and bind them to the two input manifests."""

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from PIL import Image
from run import OUT, ROOTS

ROOT = OUT.parents[5]
SOURCE = Path(__file__).parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_images():
    files = sorted((OUT / "figures").rglob("*.png"))
    expected = {
        "geometry": 48,
        "same": 128,
        "cross": 128,
        "observations/same": 32,
        "observations/cross": 32,
        "compare/same": 32,
        "compare/cross": 32,
    }
    assert len(files) == sum(expected.values())
    for directory, count in expected.items():
        names = list((OUT / "figures" / directory).glob("*.png"))
        assert len(names) == count
        if directory.startswith("compare/"):
            assert all(f.name.startswith(f.parent.name + "_") for f in names)
            continue
        assert sum(f.name.startswith("Up_") for f in names) == count // 2
        assert sum(f.name.startswith("Down_") for f in names) == count // 2
    records = []
    for f in files:
        with Image.open(f) as img:
            assert img.format == "PNG" and round(img.info["dpi"][0]) == 450
            img.verify()
        records.append({"path": str(f.relative_to(OUT)), "sha256": digest(f)})
    pd.DataFrame(records).to_csv(OUT / "figures.csv", index=False)


def main():
    audit = pd.read_csv(OUT / "audit.csv")
    summary = pd.read_csv(OUT / "summary.csv")
    branches = pd.read_csv(OUT / "branches.csv")
    assert len(audit) == 640 and audit.cross_sha256.count() == 320
    assert (
        len(summary) == 1280
        and summary.n.sum() == len(branches) == audit.branches.sum()
    )
    assert len(summary.drop_duplicates(["stage", "case_id", "gate"])) == 1280
    summary["single_interior"] = (summary.n == 1) & ~summary.edge
    summary["single_interior_hit"] = summary.single_interior & summary.contains
    summary["multiple"] = summary.n > 1
    summary["angle_error"] = (summary.x_peak - summary.angle_rad).abs()
    summary["delta_error"] = (summary.delta_peak - summary.delta).abs()
    book = load_workbook(OUT / "DCO_RMI.xlsx", read_only=True, data_only=True)
    for sheet, expected in [("评估", summary), ("全部分支", branches)]:
        it = book[sheet].values
        assert list(next(it)) == list(expected.columns)
        for cells, row in zip(
            it, expected.itertuples(index=False, name=None), strict=True
        ):
            for a, b in zip(cells, row, strict=True):
                assert a == b or (isinstance(b, float) and abs(a - b) < 1e-12)
    verify_images()
    files = [p for p in OUT.iterdir() if p.is_file() and p.name != "manifest.json"]
    files += [root / "manifest.json" for root in ROOTS.values()]
    files += list(SOURCE.glob("*.py"))
    files.append(OUT.parents[2] / "GUI/src/multipolepdm/pdm/observations.py")
    contents = [
        {
            "path": p.relative_to(ROOT).as_posix(),
            "size": p.stat().st_size,
            "sha256": digest(p),
            "source": "Deterministic P-DCO / PDCO E2 injection study",
        }
        for p in sorted(files)
    ]
    manifest = {
        "archive_type": "research-archive-v1",
        "archive_required": True,
        "retrieved_at": datetime.now(UTC).isoformat(),
        "files": contents,
        "arrays": "audit.csv indexes curves.npz and cross likelihood.npz by stage/case_id. Same-model grids are in the input manifests.",
        "plots": "figures.csv lists display PNGs and SHA256.",
    }
    path = OUT / "manifest.json"
    path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(len(contents), digest(path))


if __name__ == "__main__":
    main()

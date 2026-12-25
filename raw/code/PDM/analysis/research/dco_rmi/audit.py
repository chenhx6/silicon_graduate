"""Read back profiles, check crossings, and verify cross-model files on disk."""

import hashlib
import io
import json
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
from run import OUT, ROOTS, THRESHOLD, inputs


def check(case):
    stage, cid = case
    folder = OUT / stage / cid
    summary = pd.read_csv(folder / "summary.csv")
    regions = pd.read_csv(folder / "branches.csv")
    assert set(summary.gate) == {"Global", "G03"} and len(summary) == 2
    record = {"stage": stage, "case_id": cid, "branches": len(regions)}
    if stage == "cross":
        raw = (folder / "likelihood.npz").read_bytes()
        record["cross_sha256"] = hashlib.sha256(raw).hexdigest()
        with np.load(io.BytesIO(raw)) as z:
            assert (
                z["case_id"] == cid and z["response_id"] == summary.response_id.iloc[0]
            )
            L = z["gaus2d"]
        del raw
    blob = (folder / "curves.npz").read_bytes()
    record["curves_sha256"] = hashlib.sha256(blob).hexdigest()
    with np.load(io.BytesIO(blob)) as curves:
        x, s = curves["x"], curves["s"]
        for row in summary.itertuples():
            y = curves[row.gate]
            best = curves[row.gate + "_s"]
            assert y.max() == 1 and y.min() >= 0 and np.isfinite(y).all()
            assert best.min() >= s.min() and best.max() <= s.max()
            if stage == "cross":
                # Check the full projection by reducing over s in blocks.
                peak = np.zeros_like(y)
                for start in range(0, len(s), 50):
                    part = L[start : start + 50]
                    if row.gate == "G03":
                        part = part * np.exp(
                            -50 * (s[start : start + 50, None] - 0.3) ** 2
                        )
                    peak = np.maximum(peak, np.max(part, axis=0))
                np.testing.assert_allclose(
                    peak, y * row.peak_value, atol=1e-13, rtol=1e-12
                )
            mask = np.zeros_like(y, dtype=bool)
            branches = regions[regions.gate == row.gate]
            assert len(branches) == row.n and branches.contains.any() == row.contains
            assert (np.interp(row.angle_rad, x, y) >= THRESHOLD) == row.contains
            for b in branches.itertuples():
                pick = (x >= b.x_lo - 1e-13) & (x <= b.x_hi + 1e-13)
                assert not mask[pick].any()
                mask |= pick
                for end, truncated in [(b.x_lo, b.left_edge), (b.x_hi, b.right_edge)]:
                    if not truncated:
                        assert abs(np.interp(end, x, y) - THRESHOLD) < 1e-10
                np.testing.assert_allclose(
                    np.tan([b.x_lo, b.x_peak, b.x_hi]),
                    [b.delta_lo, b.delta_peak, b.delta_hi],
                    atol=1e-11,
                )
                assert abs(y[pick].max() - b.height) < 1e-12
            assert np.array_equal(mask, y >= THRESHOLD)
    return record


if __name__ == "__main__":
    for root in ROOTS.values():
        manifest = json.loads((root / "manifest.json").read_text())
        for f in manifest["files"]:
            if "/inputs/" in f["path"]:
                assert (
                    hashlib.sha256(
                        (root / "inputs" / f["path"].split("/")[-1]).read_bytes()
                    ).hexdigest()
                    == f["sha256"]
                )
    cases = [(stage, c) for stage in ["same", "cross"] for c in inputs().case_id]
    records = []
    with ThreadPoolExecutor(2) as pool:
        for result in pool.map(check, cases):
            records.append(result)
            if len(records) % 40 == 0:
                print("Verified", len(records), flush=True)
    pd.DataFrame(records).sort_values(["stage", "case_id"]).to_csv(
        OUT / "audit.csv", index=False
    )

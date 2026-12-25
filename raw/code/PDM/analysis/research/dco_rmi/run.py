"""Two-stage deterministic DCO injection study. Run from any directory."""

import hashlib
import io
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parents[2] / "benchmarks"
OUT = BASE / "20261225_dco_rmi"
sys.path.insert(0, str(BASE.parents[1] / "GUI/src"))
from multipolepdm.contracts import Measurement
from multipolepdm.pdm.observations import observation_density

THRESHOLD = np.exp(-0.5)
ROOTS = {
    "U": BASE / "20261225_likelihood_injection",
    "D": BASE / "20261225_likelihood_injection_downstream",
}


def inputs():
    frames = []
    for order, root in ROOTS.items():
        jobs = json.loads((root / "inputs/jobs.json").read_text())
        truth, obs = [
            pd.read_csv(root / f"inputs/{file}.csv", float_precision="round_trip")
            for file in ("injection_truth", "observations")
        ]
        data = truth.merge(obs, on=["case_id", "response_id"], validate="one_to_one")
        assert len(data) == 160
        data["order"] = order
        data["folder"] = [
            str(root / "outputs" / jobs[key]["folder"]) for key in data.response_id
        ]
        frames.append(data)
    data = pd.concat(frames, ignore_index=True)
    keys = [
        "order",
        "Ii",
        "If",
        "I_ref",
        "theta_A",
        "theta_B",
        "theta_P",
        "sigma_over_I",
        "delta",
    ]
    opposite = data.copy()
    opposite["mode"] = opposite["mode"].map({"PDCO": "P_DCO", "P_DCO": "PDCO"})
    matched = data.merge(
        opposite, on=keys + ["mode"], suffixes=("", "_other"), validate="one_to_one"
    )
    assert len(matched) == 320 and (matched.R_DCO == matched.R_DCO_other).all()
    return matched


def checked(path, hashes):
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == hashes[path.name]
    return np.load(io.BytesIO(raw))


def intervals(x, relative):
    inside = relative >= THRESHOLD
    starts, stops = (
        np.flatnonzero(np.diff(np.r_[False, inside, False])).reshape(-1, 2).T
    )

    def edge(i):
        if i == 0 or i == len(x):
            return x[0 if i == 0 else -1]
        fraction = (THRESHOLD - relative[i - 1]) / (relative[i] - relative[i - 1])
        return x[i - 1] + fraction * (x[i] - x[i - 1])

    for a, b in zip(starts, stops):
        yield edge(a), edge(b), a + np.argmax(relative[a:b])


def project(L, x, s, info, folder):
    rows, branches = [], []
    curves = {"x": x, "s": s}
    for gate in ["Global", "G03"]:
        if gate == "G03":
            L = L * np.exp(-0.5 * ((s[:, None] - 0.3) / 0.1) ** 2)
        best = L.argmax(axis=0)
        profile = L[best, np.arange(len(x))]
        peak = profile.argmax()
        relative = profile / profile[peak]
        curves[gate] = relative
        curves[gate + "_s"] = s[best]
        # Display only. Max over blocks retains narrow ridges.
        curves[gate + "_image"] = (
            np.maximum.reduceat(
                np.maximum.reduceat(L, np.arange(0, len(s), 4), axis=0),
                np.arange(0, len(x), 25),
                axis=1,
            )
            / profile[peak]
        )
        ranges = list(intervals(x, relative))
        common = dict(**info, gate=gate)
        for n, (lo, hi, i) in enumerate(ranges, 1):
            branches.append(
                dict(
                    **common,
                    branch=n,
                    x_lo=lo,
                    x_peak=x[i],
                    x_hi=hi,
                    delta_lo=np.tan(lo),
                    delta_peak=np.tan(x[i]),
                    delta_hi=np.tan(hi),
                    height=relative[i],
                    s_best=s[best[i]],
                    left_edge=lo == x[0],
                    right_edge=hi == x[-1],
                    contains=lo <= info["angle_rad"] <= hi,
                )
            )
        rows.append(
            dict(
                **common,
                n=len(ranges),
                edge=ranges[0][0] == x[0] or ranges[-1][1] == x[-1],
                contains=any(lo <= info["angle_rad"] <= hi for lo, hi, i in ranges),
                x_peak=x[peak],
                delta_peak=np.tan(x[peak]),
                s_best=s[best[peak]],
                peak_value=profile[peak],
                truth_relative=np.interp(info["angle_rad"], x, relative),
                tied_grid_points=int((relative == 1).sum()),
            )
        )
    np.savez(folder / "curves.npz", **curves)
    pd.DataFrame(rows).to_csv(folder / "summary.csv", index=False)
    pd.DataFrame(branches).to_csv(folder / "branches.csv", index=False)


def process(group):
    order = group.order.iloc[0]
    folder = Path(group.folder.iloc[0])
    root = ROOTS[order]
    hashes = {
        Path(v["path"]).name: v["sha256"]
        for v in json.loads((root / "manifest.json").read_text())[
            "grids_hashed_on_export"
        ]
        if Path(v["path"]).parent.parts[-4:] == folder.parts[-4:]
    }
    with checked(folder / "response.npz", hashes) as z:
        p, r, x, s = [
            z[k]
            for k in ("P_theory", "R_DCO_theory", "arctan_delta_rad", "sigma_over_I")
        ]
        assert z["response_id"].item() == group.response_id.iloc[0]
    for cross in (False, True):
        stage = "cross" if cross else "same"
        for row in group.itertuples():
            cid = row.case_id_other if cross else row.case_id
            target = OUT / stage / cid
            if (target / "done.json").exists():
                continue
            target.mkdir(parents=True, exist_ok=True)
            pol = row.P_other if cross else row.P
            ratio = row.R_DCO
            assert row.err_P == row.err_R_DCO == 0.1
            if cross:
                density = observation_density(
                    p, r, Measurement(pol, 0.1, 0.1), Measurement(ratio, 0.1, 0.1)
                )
                path = target / "likelihood.npz"
                np.savez(
                    path,
                    case_id=cid,
                    response_id=row.response_id,
                    P_observed=pol,
                    R_DCO_observed=ratio,
                    P_error=0.1,
                    R_DCO_error=0.1,
                    gaus2d=density,
                )
            else:
                path = folder / (cid + ".npz")
                with checked(path, hashes) as z:
                    assert (
                        z["case_id"].item() == cid
                        and z["response_id"].item() == row.response_id
                    )
                    assert z["P_observed"] == pol and z["R_DCO_observed"] == ratio
                    density = z["gaus2d"]
            assert density.shape == p.shape and np.isfinite(density).all()
            ix = np.linspace(0, p.size - 1, 101, dtype=int)
            expected = np.exp(
                -50 * ((p.flat[ix] - pol) ** 2 + (r.flat[ix] - ratio) ** 2)
            ) / (2 * np.pi * 0.01)
            np.testing.assert_allclose(
                density.flat[ix], expected, rtol=1e-11, atol=1e-15
            )
            info = {
                "stage": stage,
                "case_id": cid,
                "order": order,
                "injected": row.mode
                if not cross
                else ("PDCO" if row.mode == "P_DCO" else "P_DCO"),
                "fit": row.mode,
                "response_id": row.response_id,
                "Ii": row.Ii,
                "If": row.If,
                "I_ref": row.I_ref,
                "A": row.theta_A,
                "s": row.sigma_over_I,
                "delta": row.delta,
                "angle_rad": row.angle_rad,
                "P": pol,
                "R_DCO": ratio,
                "abs_dP": abs(row.P - row.P_other),
                "density_path": str(path.relative_to(BASE)),
            }
            project(density, x, s, info, target)
            (target / "done.json").write_text(json.dumps(info))
            del density
        print(stage, group.response_id.iloc[0], flush=True)


if __name__ == "__main__":
    data = inputs()
    with ProcessPoolExecutor(4) as pool:
        list(pool.map(process, [group for _, group in data.groupby("response_id")]))
    for name in ("summary", "branches"):
        paths = sorted(OUT.glob(f"*/*/{name}.csv"))
        assert len(paths) == 640
        pd.concat(
            [pd.read_csv(path, float_precision="round_trip") for path in paths]
        ).to_csv(OUT / f"{name}.csv", index=False)

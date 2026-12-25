"""Render physical grids and case panels. All compression here is display-only."""

import sys
from concurrent.futures import ProcessPoolExecutor

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import patheffects
from matplotlib.colors import SymLogNorm
from matplotlib.lines import Line2D
from run import OUT, THRESHOLD, Path, inputs

BLUE, RED, GREEN = "#0061a9", "#d9450a", "#138051"
GATES = ["Global", "G03"]
LABELS = ["Global", "Gaussian gate (0.3, 0.1)"]
PI = np.pi
plt.rcParams.update(
    {
        "font.size": 9,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.linewidth": 0.7,
        "legend.frameon": False,
        "axes.titlepad": 4,
    }
)


def save(fig, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=450, pil_kwargs={"compress_level": 3})
    plt.close(fig)


def axis(ax, coord, limit=57.29, vertical=False):
    if coord == "angle":
        ticks = np.arange(-2, 3) * PI / 4
        labels = ["−π/2", "−π/4", "0", "π/4", "π/2"]
        if vertical:
            ax.set_yticks(ticks, labels)
        else:
            ax.set_xticks(ticks, labels)
        limit = PI / 2
    if vertical:
        ax.set_ylim(-limit, limit)
    else:
        ax.set_xlim(-limit, limit)


def title(row):
    order = "Upstream" if row.order == "U" else "Downstream"
    return f"{order} E2   |   {row['mode'].replace('_', '-')}   |   {row.Ii:g} → {row.If:g}   |   {row.theta_A}/90°"


def figure_name(order, model, spin, final, angle, s=None, fit=None):
    prefix = "Up" if order == "U" else "Down"
    if fit and fit != model:
        model += "_to_" + fit
    model = model.replace("P_DCO", "P-DCO")
    name = f"{prefix}_{model}_Ii{spin:g}_If{final:g}_A{angle:g}_B90"
    return name if s is None else f"{name}_s{s:g}"


def grid(group):
    row = group.iloc[0]
    dest = OUT / "figures" / "geometry"
    name = figure_name(row.order, row["mode"], row.Ii, row.If, row.theta_A)
    with np.load(Path(row.folder) / "response.npz") as z:
        x, s = z["arctan_delta_rad"], z["sigma_over_I"]
        p, r = z["P_theory"], z["R_DCO_theory"]
        fig, ax = plt.subplots(figsize=(9, 5.6))
        fig.subplots_adjust(left=0.1, right=0.73, bottom=0.13)
        angles = ["−3π/8", "−π/4", "−π/8", "0", "π/8", "π/4", "3π/8"]
        for i, (a, label) in enumerate(zip(np.arange(-3, 4) * PI / 8, angles)):
            j = np.argmin(abs(x - a))
            ax.plot(
                r[:, j],
                p[:, j],
                color=plt.cm.viridis(0.05 + i * 0.14),
                label=f"x = {label}",
            )
        for value, style in zip(
            [0.2, 0.4, 0.6, 0.8], ["--", "-.", ":", (0, (5, 2, 1, 2, 1, 2))]
        ):
            j = np.argmin(abs(s - value))
            ax.plot(r[j], p[j], color="#98284f", ls=style, lw=1.2, label=f"s = {value}")
        ax.set(xlabel="R_DCO", ylabel="P", title=title(row))
        ax.legend(
            loc="center left",
            bbox_to_anchor=(1.03, 0.5),
            title="x = arctan(δ)     s = σ/I_ref",
        )
        ax.grid(alpha=0.15)
        save(fig, dest / f"{name}_map.png")
        del p, r
        for coord, key in [("angle", "arctan"), ("delta", "delta")]:
            j = z[f"Jacobian_{key}_signed"]
            peak = np.abs(j).max()
            y = j[::2, ::10]
            xx = x[::10] if coord == "angle" else np.tan(x[::10])
            fig, ax = plt.subplots(figsize=(8.6, 4.6))
            fig.subplots_adjust(bottom=0.16, top=0.85)
            image = ax.pcolormesh(
                xx,
                s[::2],
                y,
                cmap="RdBu_r",
                shading="auto",
                norm=SymLogNorm(peak * 0.005, vmin=-peak, vmax=peak),
            )
            if j.min() < 0 < j.max():
                ax.contour(xx, s[::2], y, levels=[0], colors="black", linewidths=0.7)
            fig.colorbar(image, ax=ax, label="Signed J (symmetric log scale)")
            axis(ax, coord)
            ax.set(
                xlabel="arctan(δ)" if coord == "angle" else "δ",
                ylabel="σ/I_ref",
                title=title(row)
                + "\n∂(P, R_DCO) / ∂("
                + ("x" if coord == "angle" else "δ")
                + ", s)     |     Black contour at J = 0",
            )
            save(fig, dest / f"{name}_jacobian_{coord}.png")
            del j, y


def obs(task):
    folder, cases = task
    with np.load(Path(folder) / "response.npz") as grid_data:
        assert grid_data["response_id"].item() == cases.response_id.iloc[0]
        p = grid_data["P_theory"].ravel()
        r = grid_data["R_DCO_theory"].ravel()

    # All response points participate. Keep the strongest point per display
    # pixel, equivalent to drawing the highest-density square last.
    def limits(values, observed):
        low = min(values.min(), observed.min() - 0.1)
        high = max(values.max(), observed.max() + 0.1)
        margin = 0.045 * (high - low)
        return low - margin, high + margin

    xlim = limits(r, cases.R_DCO)
    ylim = limits(p, cases.P)
    width, height = 1100, 985
    ix = ((r - xlim[0]) * width / (xlim[1] - xlim[0])).astype(np.int32)
    iy = ((p - ylim[0]) * height / (ylim[1] - ylim[0])).astype(np.int32)
    pixels = iy * width + ix
    del ix, iy
    for (stage, s), group in cases.groupby(["stage", "s"]):
        row = group.iloc[0]
        name = figure_name(row.order, row.injected, row.Ii, row.If, row.A, s, row.fit)
        fig, axes = plt.subplots(2, 5, figsize=(16, 6.7), sharex=True, sharey=True)
        fig.subplots_adjust(
            left=0.06, right=0.922, bottom=0.125, top=0.845, wspace=0.12, hspace=0.29
        )
        order = "Upstream" if row.order == "U" else "Downstream"
        fig.suptitle(
            f"{order} E2    |    Inject {row.injected.replace('_', '-')} → fit {row.fit.replace('_', '-')}    |    {row.Ii:g} → {row.If:g}    |    {row.A}/90°    |    σ/I_ref = {s:g}    |    Global",
            y=0.966,
            fontsize=14,
        )
        for ax, q in zip(
            axes.flat, group.sort_values("delta").itertuples(), strict=True
        ):
            # Identical independent errors in this study. Minimize chi² before
            # exponentiation and check the result against the saved gaus2d peak.
            chi2 = np.full(width * height, np.inf)
            distance = ((p - q.P) / 0.1) ** 2 + ((r - q.R_DCO) / 0.1) ** 2
            np.minimum.at(chi2, pixels, distance)
            del distance
            occupied = np.flatnonzero(np.isfinite(chi2))
            density = np.exp(-0.5 * chi2[occupied]) / (2 * PI * 0.1**2)
            np.testing.assert_allclose(density.max(), q.peak_value, rtol=1e-12)
            y, x = np.divmod(occupied, width)
            rank = np.argsort(density)
            dots = ax.scatter(
                xlim[0] + (x[rank] + 0.5) * np.ptp(xlim) / width,
                ylim[0] + (y[rank] + 0.5) * np.ptp(ylim) / height,
                c=density[rank] / q.peak_value,
                s=0.55,
                marker="s",
                linewidths=0,
                vmin=0,
                vmax=1,
                cmap="viridis",
            )
            for color, lw in [("white", 2.7), ("#cc103c", 1.35)]:
                ax.errorbar(
                    q.R_DCO,
                    q.P,
                    xerr=0.1,
                    yerr=0.1,
                    fmt="o",
                    color=color,
                    markeredgecolor="white",
                    markeredgewidth=0.65,
                    ms=4.8,
                    elinewidth=lw,
                    capsize=3.5,
                    capthick=lw,
                    zorder=5,
                )
            ax.set(xlim=xlim, ylim=ylim, title=f"{q.case_id}    δ = {q.delta:+g}")
            ax.tick_params(labelbottom=True, labelleft=True, labelsize=8)
        fig.colorbar(
            dots,
            cax=fig.add_axes([0.941, 0.14, 0.009, 0.69]),
            label="Relative height   (gaus2d / max)",
        )
        fig.supxlabel(r"$R_{\mathrm{DCO}}$", y=0.023)
        fig.supylabel("P (90°)", x=0.012)
        save(fig, OUT / "figures" / "observations" / stage / f"{name}.png")
        print(stage, name, flush=True)


def boundaries(values, block):
    indices = np.arange(block, len(values), block)
    return np.r_[values[0], (values[indices] + values[indices - 1]) / 2, values[-1]]


def panels(task, kinds=("likelihood", "profile")):
    stage, group = task
    row = group.iloc[0]
    target = OUT / "figures" / stage
    fit = (
        row["mode"]
        if stage == "same"
        else ("PDCO" if row["mode"] == "P_DCO" else "P_DCO")
    )
    name = figure_name(
        row.order, row["mode"], row.Ii, row.If, row.theta_A, row.sigma_over_I, fit
    )
    heading = (
        title(row)
        .replace("   |   ", "   |   Inject ", 1)
        .replace(
            "   |   " + f"{row.Ii:g}",
            f" → fit {fit.replace('_', '-')}   |   {row.Ii:g}",
            1,
        )
    )
    heading += f"   |   s = {row.sigma_over_I:g}"
    series = []
    for cid in group.case_id:
        with np.load(OUT / stage / cid / "curves.npz") as file:
            series.append(dict(file))
    for coord in ["angle", "delta"]:
        label = "arctan(δ)" if coord == "angle" else "δ"
        for kind in kinds:
            fig, axes = plt.subplots(4, 5, figsize=(16, 10))
            fig.subplots_adjust(
                left=0.065,
                right=0.932,
                bottom=0.079,
                top=0.886,
                hspace=0.55,
                wspace=0.27,
            )
            fig.suptitle(heading, y=0.978, fontsize=14)
            if kind == "profile":
                lines = [
                    Line2D([], [], color=c, ls=l, lw=w)
                    for c, l, w in [
                        (BLUE, "-", 2),
                        (RED, "--", 1.6),
                        (GREEN, ":", 2),
                        ("#444", "--", 1),
                    ]
                ]
                fig.legend(
                    lines,
                    LABELS + ["Injection", "RMI threshold (shading above cut)"],
                    loc="upper center",
                    bbox_to_anchor=(0.5, 0.951),
                    ncol=4,
                    fontsize=10,
                )
            else:
                star = {
                    "marker": "*",
                    "markersize": 10.5,
                    "markerfacecolor": "#ed1740",
                    "markeredgecolor": "white",
                    "markeredgewidth": 0.85,
                    "linestyle": "none",
                }
                contour = Line2D(
                    [],
                    [],
                    color="white",
                    lw=1.2,
                    path_effects=[
                        patheffects.withStroke(linewidth=3.2, foreground="#38445a")
                    ],
                )
                fig.legend(
                    [Line2D([], [], **star), contour],
                    ["Injected value", "Relative likelihood = exp(−1/2)"],
                    loc="center right",
                    bbox_to_anchor=(0.476, 0.936),
                    ncol=2,
                    fontsize=10,
                )
                fig.text(
                    0.50,
                    0.936,
                    "Rows 1 & 3: Global     /     Rows 2 & 4: Gaussian gate (0.3, 0.1)",
                    va="center",
                    fontsize=10,
                )
            for k, (q, data) in enumerate(zip(group.itertuples(), series)):
                x, s = data["x"], data["s"]
                xx = x if coord == "angle" else np.tan(x)
                truth = q.angle_rad if coord == "angle" else q.delta
                support = np.maximum(data["Global"], data["G03"]) >= 0.05
                limit = min(57.29, 1.12 * max(1, abs(truth), abs(xx[support]).max()))
                for line in range(2):
                    ax = axes[2 * (k // 5) + line, k % 5]
                    if line == 0:
                        caption = f"δ = {q.delta:+g}"
                        if kind == "profile" and coord == "angle":
                            caption = f"{label} = {truth / PI:+.3f}π"
                        ax.set_title(f"{q.case_id}     {caption}")
                    if kind == "likelihood":
                        xe = boundaries(x, 25)
                        if coord == "delta":
                            xe = np.tan(xe)
                        se = boundaries(s, 4)
                        v = data[GATES[line] + "_image"]
                        img = ax.pcolormesh(
                            xe, se, v, vmin=0, vmax=1, cmap="viridis", shading="flat"
                        )
                        ax.contour(
                            (xe[1:] + xe[:-1]) / 2,
                            (se[1:] + se[:-1]) / 2,
                            v,
                            levels=[THRESHOLD],
                            colors="white",
                            linewidths=0.6,
                        )
                        ax.plot(truth, q.sigma_over_I, zorder=5, clip_on=False, **star)
                        if k % 5 == 0:
                            ax.set_ylabel(["Global   σ/I_ref", "Gate   σ/I_ref"][line])
                    else:
                        for gate, color, ls, width in zip(
                            GATES, [BLUE, RED], ["-", "--"], [2, 1.35]
                        ):
                            y = data[gate + ("_s" if line else "")]
                            ax.plot(xx, y, c=color, ls=ls, lw=width)
                            if not line:
                                ax.fill_between(
                                    xx,
                                    0,
                                    1,
                                    where=y >= THRESHOLD,
                                    color=color,
                                    alpha=0.16,
                                )
                        ax.axvline(truth, c=GREEN, lw=1.5, ls=":")
                        if line == 0:
                            ax.axhline(THRESHOLD, c="#444", ls="--", lw=0.7)
                        ax.set_ylim(0, 2.04 if line else 1.035)
                        if k % 5 == 0:
                            ax.set_ylabel("s_best" if line else "Relative profile")
                    axis(ax, coord, limit)
            if kind == "likelihood":
                fig.colorbar(
                    img,
                    cax=fig.add_axes([0.952, 0.19, 0.009, 0.6]),
                    label="Relative likelihood",
                )
            fig.supxlabel(label, y=0.019)
            save(fig, target / f"{name}_{kind}_{coord}.png")
    print(stage, row.case_id, flush=True)


if __name__ == "__main__":
    data = inputs()
    groups = [
        g.sort_values("delta") for _, g in data.groupby(["response_id", "sigma_over_I"])
    ]
    with ProcessPoolExecutor(5) as pool:
        if "observations" in sys.argv:
            summary = pd.read_csv(OUT / "summary.csv", float_precision="round_trip")
            assert (data.err_P == 0.1).all() and (data.err_R_DCO == 0.1).all()
            folders = data.set_index("response_id").folder.to_dict()
            cases = summary[summary.gate == "Global"]
            list(
                pool.map(
                    obs, [(folders[key], g) for key, g in cases.groupby("response_id")]
                )
            )
        if "geometry" in sys.argv:
            list(pool.map(grid, [g for _, g in data.groupby("response_id")]))
        for stage in ["same", "cross"]:
            if stage in sys.argv:
                list(pool.map(panels, [(stage, g) for g in groups]))

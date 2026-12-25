"""Side-by-side RMI branches for each spin, detector angle and orientation."""

from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd
from figures import BLUE, GATES, LABELS, OUT, PI, RED, Line2D, axis, plt, save


def panel_grid(task):
    (stage, spin, angle, s), group = task
    name = f"{stage}_Ii{spin:g}_A{angle}_s{s:g}"
    for coord in ["angle", "delta"]:
        variable = "x" if coord == "angle" else "delta"
        symbol = "arctan(δ)" if coord == "angle" else "δ"
        for style in ["branches", "scatter"]:
            table = style == "branches"
            fig, axes = plt.subplots(2, 2, figsize=(15, 11 if table else 9.6))
            fig.subplots_adjust(
                left=0.078,
                right=0.97,
                bottom=0.165 if table else 0.1,
                top=0.865,
                hspace=0.64 if table else 0.35,
                wspace=0.2,
            )
            fig.suptitle(
                f"{'Same model' if stage == 'same' else 'Cross model'}     |     {spin:g} → {spin - 1:g}     |     {angle}/90°     |     σ/I_ref = {s:g}     |     {symbol}   Profile-RMI",
                fontsize=15,
                y=0.977,
            )
            legend = [
                Line2D([], [], color=c, marker=m, lw=1.5)
                for c, m in [(BLUE, "s"), (RED, "^")]
            ]
            legend.append(Line2D([], [], color="#333333", ls="--", lw=1))
            fig.legend(
                legend,
                LABELS + ["Injected value"],
                ncol=3,
                loc="upper center",
                bbox_to_anchor=(0.5, 0.949),
                fontsize=11,
            )
            limit = 1.08 * max(
                10, group.delta_lo.abs().max(), group.delta_hi.abs().max()
            )
            for ax, (order, model) in zip(
                axes.flat,
                [("U", "P_DCO"), ("U", "PDCO"), ("D", "P_DCO"), ("D", "PDCO")],
            ):
                part = group[(group.order == order) & (group.injected == model)]
                assert part.case_id.nunique() == 10
                description = ("Upstream" if order == "U" else "Downstream") + " E2"
                ax.set_title(
                    f"{description}    |    {model.replace('_', '-')} → {part.fit.iloc[0].replace('_', '-')}",
                    fontsize=11,
                )
                ds = np.sort(part.delta.unique())
                values = np.arctan(ds) if coord == "angle" else ds
                if table:
                    labels = [
                        f"{v / PI:.3f}π" if coord == "angle" else f"{v:g}"
                        for v in values
                    ]
                    ax.set_xticks(range(10), labels, fontsize=8)
                    ax.set_xlim(-0.5, 9.5)
                    ax.plot(range(10), values, color=".2", ls="--", lw=1)
                else:
                    axis(ax, coord, 11)
                    ax.axline((0, 0), slope=1, color=".2", ls="--", lw=1)
                axis(ax, coord, limit, vertical=True)
                ax.grid(axis="y", alpha=0.2)
                ax.set_ylabel("Estimated " + symbol)
                for k, (gate, color, marker) in enumerate(
                    zip(GATES, [BLUE, RED], ["s", "^"])
                ):
                    rows = part[part.gate == gate].sort_values(["delta", "branch"])
                    indices = np.searchsorted(ds, rows.delta)
                    positions = indices + (k - 0.5) * 0.3 if table else values[indices]
                    y = rows[variable + "_peak"].to_numpy()
                    errors = np.array(
                        [y - rows[variable + "_lo"], rows[variable + "_hi"] - y]
                    )
                    ax.errorbar(
                        positions,
                        y,
                        yerr=errors,
                        fmt=marker,
                        ms=4 if table else 5 - k,
                        color=color,
                        ecolor=color,
                        elinewidth=1.6 if k == 0 else 1,
                        capsize=3 - k,
                        alpha=0.9 if table else 0.78,
                    )
                    if table:
                        for i, d in enumerate(ds):
                            heights = rows.loc[rows.delta == d, "height"]
                            label = "/".join(
                                "1" if v == 1 else ("≈1" if v >= 0.9995 else f"{v:.3f}"[1:])
                                for v in heights
                            )
                            ax.text(
                                i,
                                -0.165 - 0.078 * k,
                                label,
                                transform=ax.get_xaxis_transform(),
                                ha="center",
                                va="center",
                                fontsize=6 if len(label)>10 else 7,
                                color=color,
                            )
            if table:
                fig.text(
                    0.5,
                    0.046,
                    "Injected "
                    + symbol
                    + " (equally spaced cases)     |     Colored rows: relative peak height of each branch, ordered from low to high "
                    + symbol,
                    ha="center",
                    fontsize=10,
                )
                fig.text(
                    0.5,
                    0.022,
                    "Bars show every connected RMI. An endpoint at the scan limit is truncated.",
                    ha="center",
                    fontsize=9,
                )
            else:
                fig.supxlabel("Injected " + symbol, y=0.025)
            save(fig, OUT / "figures" / "compare" / stage / f"{name}_{style}_{coord}.png")


if __name__ == "__main__":
    branches = pd.read_csv(OUT / "branches.csv")
    with ProcessPoolExecutor(4) as pool:
        list(pool.map(panel_grid, branches.groupby(["stage", "Ii", "A", "s"])))

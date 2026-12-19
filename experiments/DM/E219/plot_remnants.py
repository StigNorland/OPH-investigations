"""Rebuild the E219 figure from the saved diagnostic data."""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def plot(folder):
    data = json.loads((folder / "diagnostics/remnants.json").read_text())
    base = data["levels"][-1]
    fine = data["half_step"]
    rows = base["trace"][-5:]
    ink = "#1b3042"
    teal = "#087c75"
    blue = "#375791"
    rust = "#b94f25"
    grey = "#496070"
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 10,
            "text.color": ink,
            "axes.labelcolor": ink,
            "xtick.color": grey,
            "ytick.color": grey,
        }
    )
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(12.2, 5.2))
    fig.subplots_adjust(left=0.085, right=0.97, bottom=0.21, top=0.71, wspace=0.31)
    fig.text(
        0.03,
        0.91,
        "Collision readout depends on which packet and window we measure",
        fontsize=16,
        weight="bold",
    )
    fig.text(
        0.03,
        0.839,
        "E219   /   Reconstructed 1D initial data     •     Spatial step 0.025     •     Left half of the domain",
        color=grey,
        fontsize=11,
    )
    for a in (ax, bx):
        a.spines[["top", "right", "left"]].set_visible(False)
        a.spines["bottom"].set_color("#c6ced5")
        a.grid(axis="y", color="#e1e7eb")
        a.set_axisbelow(True)
        a.tick_params(length=0, pad=7)
    ax.set_title(
        "A    Which packet has the larger |charge|?",
        loc="left",
        fontweight="bold",
        pad=14,
        fontsize=12,
    )
    time = [r["t"] for r in rows]
    for key, col, symbol in [
        ("positive", teal, "Positive"),
        ("negative", rust, "Negative"),
    ]:
        x = [r[key]["x"] for r in rows]
        ax.plot(time, x, color=col, lw=1.9, marker="o", ms=6)
        ax.text(405, x[-1], symbol, color=col, va="center", weight="bold")
    ax.scatter(
        time,
        [r[r["largest_absolute"]]["x"] for r in rows],
        s=188,
        facecolors="none",
        edgecolors=ink,
        lw=1.4,
        zorder=4,
    )
    ax.set(
        xticks=time,
        ylim=(-362, -45),
        xlim=(293, 431),
        xlabel="Model time",
        ylabel="Window center",
    )
    bx.set_title(
        "B    Positive packet at time 400",
        loc="left",
        fontweight="bold",
        pad=14,
        fontsize=12,
    )
    pos = np.arange(3)
    for j, (r, col, offset) in enumerate([(base, teal, -0.11), (fine, blue, 0.11)]):
        y = [
            r["trace"][-1]["positive"][f"r{k}"]["rest_per_charge"] for k in [6, 12, 24]
        ]
        bx.plot(
            pos + offset,
            y,
            "o" if j == 0 else "s",
            color=col,
            ms=7,
            label=f"Δt = {r['dt']}",
        )
        for i, value in enumerate(y):
            bx.text(
                i + offset,
                value + 0.012 * (1 if j else -1),
                f"{value:.3f}",
                ha="center",
                color=col,
                va="bottom" if j else "top",
                fontsize=9,
            )
    bx.axhline(1, color=ink, ls="--", lw=1.2)
    bx.text(-0.39, 1.006, "Threshold", fontsize=9, weight="bold")
    bx.set(
        xticks=pos,
        xticklabels=["6", "12", "24"],
        xlabel="Window half-width",
        ylabel="Rest energy / |charge|",
        ylim=(0.835, 1.11),
        xlim=(-0.42, 2.46),
    )
    bx.legend(frameon=False, loc="upper left", ncol=1)
    fig.text(
        0.03,
        0.045,
        "Rings mark the larger |charge| at Δt = 0.005. Window centers are selected independently at each sample.",
        color=grey,
    )
    fig.savefig(folder / "collision-readout.png", dpi=144)
    plt.close(fig)


if __name__ == "__main__":
    plot(Path(__file__).resolve().parents[3] / "results/followup")

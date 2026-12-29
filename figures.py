"""Recreate the paired-product vector figure from the distributed tables."""

import csv
import sys
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent


def read(name):
    with open(ROOT / (name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


ink, teal, red, gold = "#172e46", "#006e66", "#ac4525", "#a07918"
plt.rcParams.update(
    {
        "font.size": 9,
        "text.color": ink,
        "axes.labelcolor": ink,
        "xtick.color": ink,
        "ytick.color": ink,
        "axes.titleweight": "bold",
        "axes.edgecolor": "#b8ced6",
        "pdf.fonttype": 42,
    }
)


def pair():
    fig, axes = plt.subplots(1, 2, figsize=(9.25, 2.98))
    fig.subplots_adjust(left=0.08, right=0.982, bottom=0.2, top=0.836, wspace=0.35)
    for ax in axes:
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", color="#d9e5eb", lw=0.6)
        ax.set_axisbelow(True)
        ax.tick_params(length=2.5)
    return fig, *axes


def save(fig, name):
    fig.savefig(ROOT / (name + ".pdf"), metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)


def cdf(ax):
    rows = read("empirical")
    for m, color in zip((1, 2, 3, 4), (teal, red, ink, gold)):
        r = [row for row in rows if int(row["m"]) == m]
        z = [float(d["z"]) for d in r]
        y = [100 * (float(d["ecdf"]) - float(d["standard_normal"])) for d in r]
        ax.plot(z, y, lw=1.2, color=color, label=f"m = {m}")
    ax.set(xlim=(-3, 3), ylim=(-4.0, 5.1), yticks=[-4, -2, 0, 2, 4])
    ax.set_xlabel("Standardized log convolution")
    ax.set_ylabel("CDF difference (pp)")
    ax.legend(loc="upper right", ncol=2, frameon=False, fontsize=8, columnspacing=1)
    ax.axhline(0, linewidth=0.6, color=ink)


def period():
    fig, a, b = pair()
    rows = read("temporal")
    for m, color in zip((1, 2, 3, 4), (teal, red, ink, gold)):
        r = [row for row in rows if int(row["m"]) == m]
        a.plot(
            [int(row["h"]) for row in r],
            [float(row["variance_per_pair"]) for row in r],
            "o-",
            lw=1.3,
            ms=3.5,
            color=color,
            label=f"m = {m}",
        )
    a.set(xlim=(1.75, 10.25), ylim=(0, 0.066), xticks=range(2, 11))
    a.set_title("A   Variance per pair", loc="left", fontsize=11, pad=10)
    a.set_xlabel("Number of digit pairs")
    a.set_ylabel("Variance divided by h")
    b.set_title("B   Empirical CDF minus normal CDF", loc="left", fontsize=11, pad=10)
    cdf(b)
    save(fig, "period")


if __name__ == "__main__":
    period()

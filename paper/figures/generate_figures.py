from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
import numpy as np


OUT = Path(__file__).resolve().parent
BLUE = "#0072B2"
VERMILION = "#D55E00"
GREEN = "#009E73"
DARK = "#222222"
MID = "#5B6573"
PALE = "#F3F6F8"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.labelsize": 11,
        "axes.titlesize": 12,
        "legend.fontsize": 9,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    }
)


def box(ax, xy, width, height, title, lines, edge=BLUE):
    x, y = xy
    patch = FancyBboxPatch(
        (x, y),
        width,
        height,
        boxstyle="round,pad=0.018,rounding_size=0.025",
        linewidth=1.4,
        edgecolor=edge,
        facecolor=PALE,
    )
    ax.add_patch(patch)
    ax.text(x + width / 2, y + height - 0.12, title, ha="center", va="top", weight="bold", color=DARK)
    ax.text(x + width / 2, y + height / 2 - 0.035, lines, ha="center", va="center", linespacing=1.45, color=DARK)


def arrow(ax, start, end, label=None):
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            arrowstyle="-|>",
            mutation_scale=13,
            linewidth=1.35,
            color=MID,
            shrinkA=5,
            shrinkB=5,
        )
    )
    if label:
        x = (start[0] + end[0]) / 2
        y = (start[1] + end[1]) / 2 + 0.09
        ax.text(x, y, label, ha="center", va="bottom", fontsize=8.5, color=MID)


def make_setup():
    fig, ax = plt.subplots(figsize=(7.4, 3.05))
    ax.set_xlim(0, 7.4)
    ax.set_ylim(0, 3.05)
    ax.axis("off")

    box(ax, (0.10, 0.88), 2.05, 1.22, "Model class", "finite reciprocal channels\nbounded, even DOS\npositive centered branch", BLUE)
    box(ax, (2.67, 0.88), 2.05, 1.22, "Pairwise reserve", "\n".join((r"$B_r+\frac{1}{2}I_{xy}$", r"$\geq d_3 B_r$", r"$d_3=3189/10000$")), VERMILION)
    box(ax, (5.24, 0.88), 2.05, 1.22, "Moment-norm ceiling", "\n".join((r"$\rho=\|\mathcal{M}\|$", r"$k_{\mathrm{B}}T_{\mathrm{lin}}<C_*\sqrt{\rho}$", r"$S_{\mathrm{cent}}\leq C_3$")), BLUE)

    arrow(ax, (2.15, 1.49), (2.64, 1.49))
    arrow(ax, (4.72, 1.49), (5.21, 1.49))

    for x, label in ((0.50, "$x$"), (1.20, "$y$")):
        ax.add_patch(Circle((x, 2.58), 0.15, facecolor="white", edgecolor=BLUE, linewidth=1.5))
        ax.text(x, 2.58, label, ha="center", va="center", color=BLUE, weight="bold")
    ax.add_patch(FancyArrowPatch((0.68, 2.58), (1.02, 2.58), arrowstyle="<->", mutation_scale=11, linewidth=1.25, color=GREEN))
    ax.text(1.40, 2.58, "reciprocal retarded glue", ha="left", va="center", fontsize=9, color=MID)
    ax.text(
        3.70,
        0.31,
        "A positive-resolvent weighting combines the pairwise bounds across the full channel set.",
        ha="center",
        va="center",
        fontsize=8.7,
        color=MID,
    )
    fig.tight_layout(pad=0.3)
    fig.savefig(OUT / "channel-to-ceiling.pdf", bbox_inches="tight")
    fig.savefig(OUT / "channel-to-ceiling.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


def make_bound():
    c3 = np.sqrt(6811 / 5000) / (2 * np.pi)
    cstar = np.sqrt(341 / 250) / (2 * np.pi)
    x = np.linspace(0.01, 1.0, 250)
    fig, ax = plt.subplots(figsize=(7.0, 4.0))
    ax.plot(x, c3 * np.sqrt(x), color=BLUE, linewidth=2.4, label=r"Supremum ceiling $C_3$")
    ax.plot(x, cstar * np.sqrt(x), color=VERMILION, linewidth=2.0, linestyle="--", label=r"Per-model strict bound $C_*$")
    ax.fill_between(x, c3 * np.sqrt(x), cstar * np.sqrt(x), color=VERMILION, alpha=0.12, linewidth=0)
    ax.set_xlim(0, 1.02)
    ax.set_ylim(0, 0.20)
    ax.set_xlabel(r"Normalized glue moment norm, $\rho/\rho_0$")
    ax.set_ylabel(r"Normalized onset bound, $k_{\mathrm{B}} T_{\mathrm{lin}}/\sqrt{\rho_0}$")
    ax.grid(True, color="#D8DEE5", linewidth=0.7)
    ax.set_axisbelow(True)
    ax.legend(loc="upper left", frameon=True)
    zoom = ax.inset_axes([0.57, 0.18, 0.38, 0.32])
    x_zoom = np.linspace(0.999, 1.0, 80)
    zoom.plot(x_zoom, c3 * np.sqrt(x_zoom), color=BLUE, linewidth=2.2)
    zoom.plot(x_zoom, cstar * np.sqrt(x_zoom), color=VERMILION, linewidth=1.8, linestyle="--")
    zoom.set_xlim(0.999, 1.0)
    zoom.set_ylim(0.1856, 0.18595)
    zoom.set_xticks([0.999, 1.0])
    zoom.set_yticks([0.1856, 0.1858])
    zoom.tick_params(labelsize=6.5, pad=1)
    zoom.grid(True, color="#D8DEE5", linewidth=0.5)
    zoom.set_title("Near $\\rho/\\rho_0=1$", fontsize=7.5, pad=1)
    zoom.text(0.99916, 0.18570, r"$C_3$", color=BLUE, fontsize=6.5, ha="left", va="bottom")
    zoom.text(0.99916, 0.18582, r"$C_*$", color=VERMILION, fontsize=6.5, ha="left", va="bottom")
    ax.text(0.99, 0.015, "Bound from the theorem; not a measurement", transform=ax.transAxes, ha="right", va="bottom", fontsize=8.5, color=MID)
    fig.tight_layout(pad=0.8)
    fig.savefig(OUT / "bound-vs-rho.pdf")
    fig.savefig(OUT / "bound-vs-rho.png", dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    make_setup()
    make_bound()

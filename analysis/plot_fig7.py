"""Figure 7: anticipated power of the MMN measurement over the episode (Anticipated Results).

Reads results/mmn_power_curves.csv, written by mmn_power.py.
Output: frontiers/Figure7.jpg (300 dpi JPG, 10.7 cm wide, for Frontiers)
Usage: python -I analysis/plot_fig7.py
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

REPO = Path(__file__).resolve().parents[1]
OUT = REPO / "frontiers" / "Figure7.jpg"

INK2, MUTED, GRID, AXIS = "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
TARGET = 0.8

plt.rcParams.update({
    "font.family": "sans-serif", "font.size": 8, "axes.labelsize": 8,
    "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "legend.fontsize": 7, "axes.edgecolor": AXIS,
    "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "axes.linewidth": 0.6,
    "xtick.major.width": 0.6, "ytick.major.width": 0.6, "legend.frameon": False,
})


def main():
    with open(REPO / "results" / "mmn_power_curves.csv", encoding="utf-8", newline="") as f:
        power = list(csv.DictReader(f))
    fig, a = plt.subplots(figsize=(4.2, 2.7), dpi=300)

    for key, col, label in (("wake calibration", BLUE, "Wake MMN, pooled calibrations"),
                            ("stable N2, N2 noise", AQUA, "MMN in stable N2, N2 noise"),
                            ("stable N2, N3 noise", ORANGE, "MMN in stable N2, N3 noise")):
        pts = [(int(r["nights"]), float(r["power"])) for r in power if r["analysis"] == key]
        a.plot([p[0] for p in pts], [p[1] for p in pts], color=col, linewidth=1.4, label=label)
    a.axhline(TARGET, color=AXIS, linewidth=0.6)
    a.text(12, TARGET, "80%", color=MUTED, fontsize=6.5, ha="center", va="bottom")
    a.set_xlabel("Recording nights after Day 1")
    a.set_ylabel("Power")
    a.set_xlim(0, 20)
    a.set_xticks(range(0, 21, 5))
    a.set_ylim(0, 1)
    a.grid(True, color=GRID, linewidth=0.5)
    a.set_axisbelow(True)
    for side in ("top", "right"):
        a.spines[side].set_visible(False)
    a.legend(loc="lower right", fontsize=6.5, handlelength=2.0, borderaxespad=0.6, labelspacing=0.3)

    fig.subplots_adjust(left=0.13, right=0.98, bottom=0.16, top=0.96)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=300, facecolor="white", pil_kwargs={"quality": 95, "subsampling": 0})
    print("->", OUT.relative_to(REPO))


if __name__ == "__main__":
    main()

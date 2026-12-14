"""Regenerate the two-consumer figure from the chapter's growth functions."""
from pathlib import Path

import sys

import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "compendium"))
from models import species1, species2

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                     "svg.fonttype": "none", "svg.hashsalt": "growth"})

resource = np.linspace(0, 2.8, 421)
fig, ax = plt.subplots(figsize=(5.2, 3.8))
curves = [(species1, "Species 1", "-", "o", "black"),
          (species2, "Species 2", "--", "s", "white")]
for cell, name, style, marker, fill in curves:
    growth = cell.growth(resource)
    ax.plot(resource, growth, color="black", lw=1.8, ls=style, label=name)

ax.axhline(0, color="0.6", lw=0.8)
for loss, offsets in [(0.3, [(6, -15), (-24, 6)]), (0.6, [(-22, 7), (6, -15)])]:
    ax.axhline(loss, color="0.45", lw=1)
    ax.text(0.04, loss + 0.015, f"D = {loss}", ha="left", va="bottom",
            fontsize=9, backgroundcolor="white")
    for curve, offset in zip(curves, offsets):
        cell, _, _, marker, fill = curve
        threshold = cell.threshold(loss)
        ax.vlines(threshold, -0.12, loss, color="0.5", lw=0.8, ls=":")
        ax.plot(threshold, loss, marker=marker, ms=5.5, mfc=fill, mec="black", zorder=5)
        ax.annotate(f"{threshold:.2f}", (threshold, loss), xytext=offset,
                    textcoords="offset points", fontsize=9)

# Equate the two saturating curves with equal maintenance costs.
a, b = (cell.Y * cell.qmax for cell in (species1, species2))
cross = (b * species1.K - a * species2.K) / (a - b)
point = (cross, species1.growth(cross))
ax.plot(*point, marker="x", ms=7, mew=1.5, color="black", zorder=6)
ax.annotate("Equal growth", xy=point, xytext=(1.1, 0.1), fontsize=9,
            arrowprops={"arrowstyle": "-", "color": "0.35"})
ax.set(xlim=(0, 2.8), ylim=(-0.12, 0.9), xlabel="Sugar concentration (mg C per litre)",
       ylabel="Specific growth rate (per day)")
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, loc="upper left", ncol=2, bbox_to_anchor=(0, 1.07))
fig.tight_layout()
target = Path(__file__).resolve().parents[1] / "manuscript/figures/growth-thresholds.svg"
fig.savefig(target, metadata={"Date": None})
target.write_text("\n".join(line.rstrip() for line in target.read_text().splitlines()) + "\n")

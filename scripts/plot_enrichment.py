"""Regenerate the enrichment diagram from the notebook model."""
from pathlib import Path
import sys

import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / 'compendium'))
from enrichment_figure import plot_enrichment

plt.rcParams.update({'svg.fonttype': 'none', 'svg.hashsalt': 'enrichment'})
target = root / 'manuscript/figures/enrichment.svg'
plot_enrichment().savefig(target, metadata={'Date': None})
target.write_text('\n'.join(line.rstrip() for line in target.read_text().splitlines()) + '\n')

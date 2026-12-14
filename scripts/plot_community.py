"""Populate Figure 3 from both equilibria, rounding only at display time."""
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / 'compendium'))
from models import equilibrium, fluxes

template = Path(__file__).with_name('community-fluxes.svg.in').read_text()
svg = template.format(without=fluxes(equilibrium(False)),
                      with_grazer=fluxes(equilibrium(True)))
(root / 'manuscript/figures/community-fluxes.svg').write_text(svg)

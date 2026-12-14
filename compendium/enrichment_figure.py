"""Figure 4 for the chapter and the community notebook."""
import matplotlib.pyplot as plt
import numpy as np

from models import D, enrichment, entry_points


def plot_enrichment():
    boundaries = D*entry_points()
    x = np.unique(np.r_[np.linspace(0, 26, 1301), boundaries, boundaries[-1]+1e-6])
    stocks, respiration, rate = enrichment(x)
    fig, axes = plt.subplots(3, 1, figsize=(5.4, 5.3), sharex=True)
    fig.subplots_adjust(left=.16, right=.98, top=.98, bottom=.10, hspace=.27)
    for ax, letter in zip(axes, 'ABC'):
        ax.spines[['right', 'top']].set_visible(False)
        ax.set_xlim(0, 26)
        ax.text(.015, .84, letter, weight='bold', transform=ax.transAxes)
        for point in boundaries:
            ax.axvline(point, color='.72', lw=.8, ls=':', zorder=0)
        ax.tick_params(labelsize=9)
    ax, flow, recovery = axes
    for values, name, style in zip([stocks[:, 2]/10, stocks[:, 3], stocks[:, 4]],
                                   ['Producer ÷ 10', 'Specialist', 'Grazer'],
                                   ['-', '--', '-.']):
        ax.plot(x, np.where(values > 0, values, np.nan), style, color='.1', label=name)
    ax.set_ylabel('Biomass\n(mg C/litre)')
    ax.set_ylim(0, 3.5)
    ax.legend(loc='upper left', bbox_to_anchor=(.08, 1.02), fontsize=9, frameon=True, framealpha=1, edgecolor='none')
    flow.plot(x, D*stocks.sum(axis=1), '--', color='.1', label='Organic export')
    flow.plot(x, respiration, color='.1', label='Respiration')
    flow.legend(loc='upper left', bbox_to_anchor=(.08, 1.02), fontsize=9, frameon=True, framealpha=1, edgecolor='none')
    flow.set_ylabel('Carbon flux\n(mg C/litre/day)')
    flow.set_ylim(bottom=0)
    recovery.plot(x, rate, color='.1')
    recovery.set_ylim(0, .26)
    recovery.set_ylabel('Recovery rate\n(per day)')
    recovery.set_xlabel('Incoming sugar carbon (mg C/litre/day)')
    recovery.set_xticks([0, 2, 4, 6, 8, 10, 12, 16, 20, 24])
    for supply, tau in zip([12, 24], 1/enrichment([12, 24])[2]):
        recovery.plot(supply, 1/tau, 'ko', ms=4)
        recovery.annotate(f'{tau:.1f} days', (supply, 1/tau), xytext=(4 if supply==12 else -22, 7),
                          textcoords='offset points', fontsize=9)
    return fig

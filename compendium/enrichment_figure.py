"""Figures 4 and 5 for the chapter and the community notebook."""
import matplotlib.pyplot as plt
import numpy as np

from models import D, enrichment, entry_points, mode_crossing, pulse_response


def plot_enrichment():
    boundaries = D*entry_points()
    x = np.unique(np.r_[np.linspace(0, 26, 1301), boundaries, boundaries[-1]+1e-6])
    stocks, _, rate = enrichment(x)
    fig, axes = plt.subplots(3, 1, figsize=(5.4, 6.1))
    fig.subplots_adjust(left=.16, right=.98, top=.98, bottom=.10, hspace=.55)
    for ax, letter in zip(axes, 'ABC'):
        ax.spines[['right', 'top']].set_visible(False)
        ax.set_xlim(0, 26)
        ax.text(.015, .84, letter, weight='bold', transform=ax.transAxes)
        for point in (boundaries if letter != 'C' else []):
            ax.axvline(point, color='.72', lw=.8, ls=':', zorder=0)
        ax.tick_params(labelsize=9)
    ax, recovery, pulse = axes
    for values, name, style in zip([stocks[:, 2]/10, stocks[:, 3], stocks[:, 4]],
                                   ['Producer ÷ 10', 'Specialist', 'Grazer'],
                                   ['-', '--', '-.']):
        ax.plot(x, np.where(values > 0, values, np.nan), style, color='.1', label=name)
    ax.set_ylabel('Biomass\n(mg C/litre)')
    ax.set_ylim(0, 3.5)
    ax.set_xticks([0, 2, 4, 6, 8, 10, 12, 16, 20, 24])
    ax.legend(loc='upper left', bbox_to_anchor=(.08, 1.02), fontsize=9, frameon=True, framealpha=1, edgecolor='none')
    ax.set_xlabel('Incoming sugar carbon (mg C/litre/day)')
    recovery.plot(x, rate, color='.1')
    recovery.set_ylim(0, .26)
    recovery.set_ylabel('Recovery rate\n(per day)')
    recovery.set_xlabel('Incoming sugar carbon (mg C/litre/day)')
    recovery.set_xticks([0, 2, 4, 6, 8, 10, 12, 16, 20, 24])
    for supply, tau in zip([12, 24], 1/enrichment([12, 24])[2]):
        recovery.plot(supply, 1/tau, 'ko', ms=4)
        recovery.annotate(f'{tau:.1f} days', (supply, 1/tau), xytext=(4 if supply==12 else -22, 7),
                          textcoords='offset points', fontsize=9)
    for supply, style in [(12, '-'), (24, '--')]:
        t, _, deviation = pulse_response(supply, duration=30)
        pulse.plot(t, deviation, style, color='.1', label=f'Input {supply}')
    pulse.axhline(0, color='.55', lw=.7, zorder=0)
    pulse.set(xlim=(0, 30), ylim=(-1.05, .45), xlabel='Days since removal',
              ylabel='Grazer deviation')
    pulse.legend(loc='lower right', frameon=False, fontsize=9)
    return fig


def plot_phase():
    """Feasibility and contours of asymptotic recovery on the full-chain branch."""
    y = np.linspace(.05, .4, 101)
    edge = np.array([D*entry_points(v)[2] for v in y])
    ridge = np.array([mode_crossing(v) for v in y])
    # Follow the boundary exactly. Zero is the limit from the positive side.
    grid = np.linspace(edge, 26, 181).T
    rates = np.array([enrichment(row, v)[2] for row, v in zip(grid, y)])
    rates[:, 0] = 0.
    fig, (a, b) = plt.subplots(2, 1, figsize=(5.4, 6.1), sharex=True)
    fig.subplots_adjust(left=.14, right=.97, top=.97, bottom=.235, hspace=.17)
    for ax, letter in zip([a,b], 'AB'):
        ax.set(xlim=(0, 26), ylim=(.05, .4), ylabel='Grazer yield')
        ax.set_yticks([.05, .10, .20, .30, .40])
        ax.tick_params(labelsize=9)
        ax.text(-.145, 1., letter, transform=ax.transAxes, weight='bold')
        ax.plot(edge, y, color='black', lw=1.4)
    a.axvspan(0, 2, color='.94')
    a.axvspan(2, 4, color='.83')
    a.fill_betweenx(y, 4, edge, color='.7')
    for pos, label in [(1,'Washout'), (3,'Producer')]:
        a.text(pos, .225, label, rotation=90, ha='center', va='center')
    a.text(5.45,.157,'Both bacteria', rotation=90, ha='center', va='center', fontsize=9)
    a.text(17,.31,'Both bacteria and grazer',ha='center')
    Y = np.broadcast_to(y[:, None], grid.shape)
    levels = [.05,.10,.15,.20,.25]
    filled = b.contourf(grid, Y, rates, levels=[0]+levels+[.3], cmap='Greys', vmax=.43)
    b.contour(grid, Y, rates, levels=levels, colors='.25', linewidths=.55)
    scale = fig.colorbar(filled, cax=fig.add_axes([.2, .086, .72, .028]), orientation='horizontal')
    scale.set_label('Recovery rate (per day)')
    scale.ax.tick_params(labelsize=9)
    b.plot(ridge, y, '--', lw=1.5, color='black')
    for ax in (a,b):
        for v in [.10,.20]:
            ax.plot([12,24], [v,v], 'ko', ms=4.5, mec='white', mew=.6)
            for colour, width in [('white',3.5), ('black',1.1)]:
                ax.annotate('', (23.9,v), (12.1,v),
                            arrowprops=dict(arrowstyle='->', color=colour, lw=width))
    b.set_xticks([0,2,4,8,12,16,20,24])
    b.set_xlabel('Incoming sugar carbon (mg C/litre/day)')
    return fig

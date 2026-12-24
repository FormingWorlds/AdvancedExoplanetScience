"""Probability of each pair of water amount and cloud height, for the simulated data."""

from matplotlib.colors import LinearSegmentedColormap

from scripts.figures.common import BLUE, GREY, INK, SIDE, plt, save
from scripts.figures.week2._shared import MODELS, posterior


def make():
    """Return the figure."""
    lw, lc, p = posterior()
    fig, axes = plt.subplots(
        2, 2, figsize=(SIDE[0], 3.1), width_ratios=[4, 1], height_ratios=[1, 4], sharex='col', sharey='row'
    )
    (tx, off), (ax, rx) = axes
    off.axis('off')
    cmap = LinearSegmentedColormap.from_list('p', ['white', '#9CCBDD', BLUE])
    ax.pcolormesh(lw, lc, p, cmap=cmap, shading='gouraud', rasterized=True)
    for name, (x, y) in MODELS.items():
        ax.plot(x, y, 'o', ms=5, mfc='white', mec=INK, mew=1.1, zorder=5)
        dx, dy = {'A': (-0.12, -0.55), 'B': (-0.12, -0.55), 'C': (0.25, 0.0)}[name]
        ax.text(x + dx, y + dy, name, ha='center', va='center', fontsize=9.5, gid='on-fill')
    ax.set(
        xlim=(-5, -1), ylim=(0, -5), xlabel='Water in the gas (%)', ylabel='Pressure of the cloud top (bar)'
    )
    ax.set_xticks([-5, -4, -3, -2, -1], ['0.001', '0.01', '0.1', '1', '10'])
    ax.set_yticks([0, -1, -2, -3, -4, -5], ['1', '0.1', '0.01', '0.001', '0.0001', '0.00001'])
    ax.minorticks_off()
    ax.text(-4.88, -4.7, 'high cloud', color=GREY, va='center')
    ax.text(-1.12, -0.3, 'low cloud', color=GREY, ha='right', va='center')
    tx.fill_between(lw, p.sum(0), color=BLUE, alpha=0.5, lw=0)
    rx.fill_betweenx(lc, p.sum(1), color=BLUE, alpha=0.5, lw=0)
    for a in (tx, rx):
        a.set(xlim=(-5, -1)) if a is tx else a.set(xlim=(0, None))
        a.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False, which='both')
        for s in a.spines.values():
            s.set_visible(False)
    tx.set_ylim(0, None)
    return fig


if __name__ == '__main__':
    save(make)

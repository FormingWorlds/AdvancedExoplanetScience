"""Radius against age for a planet with hydrogen and a planet with water."""

from scripts.figures.common import BLUE, GREY, ORANGE, SIDE, np, plt, save
from scripts.figures.week3._shared import table


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=SIDE)
    rows = table('rogers_2025_fig2.csv')
    ax.axvspan(5, 40, color=GREY, alpha=0.15, lw=0)
    for model, c, ls in (('hydrogen', ORANGE, '-'), ('water', BLUE, (0, (6, 2)))):
        t, r = np.array([(float(q['age_myr']), float(q['radius'])) for q in rows if q['model'] == model]).T
        ax.plot(t, r, color=c, ls=ls, lw=1.8)
    ax.text(58, 4.0, 'rock with hydrogen', color=ORANGE, va='center')
    ax.text(58, 1.7, 'rock and water, with steam', color=BLUE, va='center')
    ax.text(14, 9.4, 'best ages\nfor the test', color=GREY, ha='center', va='center', fontsize=8)
    ax.set(xscale='log', xlim=(5, 5000), ylim=(0, 10.5))
    ax.set(xlabel='Age (million years)', ylabel='Radius (Earth radii)')
    ax.set_xticks([10, 100, 1000], ['10', '100', '1000'])
    return fig


if __name__ == '__main__':
    save(make)

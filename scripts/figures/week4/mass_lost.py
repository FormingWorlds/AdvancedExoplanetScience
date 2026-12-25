"""Part of the planet that the energy limit removes in 100 million years, for 2 planets in the same light."""

from scripts.figures.common import BLUE, INK, ORANGE, SIDE, plt, save
from scripts.figures.week4._shared import HOT_JUPITER, SUB_NEPTUNE, lost_percent


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=SIDE)
    for i, (planet, c) in enumerate(((SUB_NEPTUNE, BLUE), (HOT_JUPITER, ORANGE))):
        y = lost_percent(*planet)
        ax.bar(i, y, 0.5, color=c)
        ax.text(i + 0.29, y - 0.01, f'{y:.1f} %', color=c, va='top')
    # Assumed hydrogen of a sub-Neptune: 1 percent of the mass doubles the radius (Owen 2019, Sect. 4.2.2)
    ax.axhline(1, color=INK, lw=0.9, ls=(0, (4, 3)))
    ax.text(1.68, 1.03, 'assumed hydrogen of the sub-Neptune', ha='right', va='bottom')
    ax.set_xticks([0, 1], ['Sub-Neptune\n5 Earth masses', 'Hot Jupiter\n0.73 Jupiter masses'])
    ax.tick_params(axis='x', which='both', length=0)
    ax.set(xlim=(-0.5, 1.7), ylim=(0, 1.2), yticks=[0, 0.5, 1], ylabel='Lost part of the planet (%)')
    return fig


if __name__ == '__main__':
    save(make)

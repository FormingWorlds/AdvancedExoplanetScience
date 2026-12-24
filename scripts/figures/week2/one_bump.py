"""The bump near 4.05 micrometres in WASP-39 b, with sulfur dioxide or with silicon monoxide."""

from scripts.figures.common import BLUE, GREY, INK, ORANGE, SIDE, plt, save
from scripts.figures.week2._shared import table

CURVES = (
    ('without extra gas', 'no extra gas', GREY, (0, (4, 2)), 1.2),
    ('with sulfur dioxide', 'sulfur dioxide', ORANGE, '-', 1.5),
    ('with silicon monoxide', 'silicon monoxide', BLUE, (0, (1.2, 1)), 1.8),
)


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=(SIDE[0], 2.8))
    d, m = table('wasp39b_prism_points.csv'), table('wasp39b_bump_models.csv')
    ax.errorbar(d['wavelength'], d['depth'], d['error'], fmt='o', ms=3.4, color=INK, lw=0.8, zorder=2)
    for key, label, color, ls, lw in CURVES:
        k = m['model'] == key
        ax.plot(m['wavelength'][k], m['depth'][k], color=color, ls=ls, lw=lw, label=label, zorder=4)
    ax.set(xlim=(3.8, 4.4), ylim=(2.06, 2.30), xlabel='Wavelength (µm)', ylabel='Transit depth (%)')
    ax.legend(loc='upper left', handlelength=2.2)
    ax.text(4.395, 2.215, 'carbon\ndioxide', ha='right', va='center')
    ax.annotate(
        'the bump',
        (4.03, 2.158),
        (4.03, 2.185),
        ha='center',
        va='bottom',
        arrowprops=dict(arrowstyle='-', lw=0.7, shrinkA=1, shrinkB=0),
    )
    return fig


if __name__ == '__main__':
    save(make)

"""Three indirect tests of the interior of a rocky exoplanet."""

from scripts.figures.common import BLUE, GREEN, GREY, INK, OCHRE, RED, WIDE, arrow, save, sketch
from scripts.figures.week6._shared import IRON, ROCK, label, layers

ROWS = [
    (3.85, 'Gas from volcanoes', 'melt inside\nthe planet', 'the gas can have\nanother source', OCHRE),
    (2.35, 'Light of the bare surface', 'the type of rock', 'grain size changes\nthe light too', BLUE),
    (0.85, 'Exact mass and radius', 'the main\nmaterials', 'many mixtures fit', GREEN),
]


def make():
    """Return the figure."""
    fig, ax = sketch(WIDE)
    x, y, r = 1.2, 2.35, 0.9
    layers(ax, x, y, r, [(1, ROCK), (0.5, IRON)])
    label(ax, 'can tell us', (6.65, 4.7), color=GREY, fontsize=9, fontweight='bold')
    label(ax, 'can mislead us', (8.8, 4.7), color=GREY, fontsize=9, fontweight='bold')
    for ty, name, tells, wrong, c in ROWS:
        label(ax, name, (4.15, ty + 0.27), color=c, fontsize=9, fontweight='bold')
        ax.plot([x + 1.1, 2.75], [y + 0.45 * (ty - y), ty], color=c, lw=2)
        arrow(ax, (2.74, ty), (5.6, ty), c, lw=2)
        label(ax, tells, (6.65, ty), fontsize=8.5)
        label(ax, wrong, (8.8, ty), fontsize=8.5, color=RED)
    ax.plot([7.65, 7.65], [0.3, 4.85], color=INK, lw=0.4)
    return fig


if __name__ == '__main__':
    save(make)

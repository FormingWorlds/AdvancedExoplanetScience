"""Four steps from a giant impact to a solid surface (schematic, not to scale)."""

from matplotlib.patches import Wedge

from scripts.figures.common import GREY, INK, arrow, save, sketch
from scripts.figures.week5._shared import IRON, MAGMA, ROCK, STEAM, WATER, layers, note

TITLES = ['Giant impact', 'Magma ocean', 'Solid from below', 'Solid surface']
# Orders of magnitude: solid after 0.4 to 110 million years in the models of Nicholls et al. 2024
TIMES = ['start', 'thousands\nof years', 'about 1 million\nyears', 'about 1 to 100\nmillion years']


def make():
    """Return the figure."""
    fig, ax = sketch()
    xs, y, r = [1.3, 3.75, 6.2, 8.7], 3.0, 0.72
    for x, title, time in zip(xs, TITLES, TIMES, strict=True):
        note(ax, x, 4.62, title, fontweight='bold')
        note(ax, x, 0.5, time, color=GREY)
        ax.plot([x, x], [1.02, 1.18], color=INK, lw=0.8)
    arrow(ax, (0.3, 1.1), (9.8, 1.1), INK)
    # 1: 2 bodies
    layers(ax, xs[0] - 0.15, y - 0.1, [(0.62, ROCK), (0.33, IRON)])
    layers(ax, xs[0] + 0.72, y + 0.72, [(0.27, ROCK), (0.14, IRON)])
    arrow(ax, (xs[0] + 0.5, y + 0.5), (xs[0] + 0.26, y + 0.29), INK, lw=1.4)
    # 2: molten mantle
    layers(ax, xs[1], y, [(r + 0.12, STEAM), (r, MAGMA), (0.38, IRON)])
    # 3: solid below, molten above, thick atmosphere
    layers(ax, xs[2], y, [(r + 0.32, STEAM), (r, MAGMA), (0.58, ROCK), (0.38, IRON)])
    # 4: with or without an ocean, both below an atmosphere
    layers(ax, xs[3], y, [(r + 0.21, STEAM), (r, ROCK), (0.38, IRON)])
    ax.add_patch(Wedge((xs[3], y), r + 0.09, 90, 270, width=0.09, fc=WATER, lw=0, zorder=4))
    ax.plot([xs[3]] * 2, [y - r - 0.28, y + r + 0.28], color=INK, lw=0.7, ls=(0, (3, 2)), zorder=5)
    note(ax, xs[3] - 0.62, 1.76, 'with ocean', color='#0072A1')
    note(ax, xs[3] + 0.62, 1.76, 'dry')
    note(ax, xs[1], 1.76, 'molten rock', color='#B74B21')
    note(ax, xs[2], 1.62, 'thick atmosphere', color='#0072A1')
    return fig


if __name__ == '__main__':
    save(make)

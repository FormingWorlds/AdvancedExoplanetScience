"""Convection in the mantle of Earth: hot rock rises, cold plates sink."""

from matplotlib.patches import Wedge

from scripts.figures.common import INK, WIDE, np, plt, save, sketch
from scripts.figures.week6._shared import COLD, HOT, IRON, ROCK, bend, label, layers, polar

PLATE = '#2F4858'


def make():
    """Return the figure."""
    fig, ax = sketch(WIDE)
    x, y, r = 5.0, -3.55, 8.0
    layers(ax, x, y, r, [(1.0, '#EFC9B4'), (0.546, IRON)], start=0, end=180)
    # Plates: the cold outer shell, broken in 2 places
    for a, b in ((52, 73), (74.5, 107.5), (109.5, 130)):
        ax.add_patch(Wedge((x, y), r, a, b, width=0.3, fc=PLATE, lw=0, zorder=4))
    # The end of the middle plate bends by 62 degrees and sinks below its neighbour
    a0, dip, bow = np.radians(107.4), np.radians(62), 0.5
    along, down = np.array([-np.sin(a0), np.cos(a0)]), np.array([-np.cos(a0), -np.sin(a0)])
    phi = np.append(np.linspace(0, dip, 30), dip)[:, None]
    mid = np.array(polar(x, y, r - 0.15, 107.4)) + bow * (np.sin(phi) * along + (1 - np.cos(phi)) * down)
    mid[-1] += 1.25 * (np.cos(dip) * along + np.sin(dip) * down)
    side = 0.15 * (np.cos(phi) * down - np.sin(phi) * along)
    ax.add_patch(plt.Polygon(np.vstack([mid + side, (mid - side)[::-1]]), fc=PLATE, lw=0, zorder=5))
    (rim,) = ax.plot(*(mid - side)[6:].T, color='#EFC9B4', lw=3.2, zorder=4.5, solid_capstyle='butt')
    rim.set_clip_path(plt.Circle((x, y), r, transform=ax.transData))
    tip = mid[-1]
    bend(ax, tip + 0.12 * down, tip + 1.0 * down + 0.05 * along, -0.12, COLD, 2)
    bend(ax, polar(x, y, 0.58 * r, 72), polar(x, y, 0.93 * r, 74), 0.03, HOT, 2)
    bend(ax, polar(x, y, 0.92 * r, 77), polar(x, y, 0.92 * r, 102), 0.18, INK, 1.2)
    bend(ax, polar(x, y, 0.59 * r, 105), polar(x, y, 0.59 * r, 78), -0.18, INK, 1.2)
    # A white strip below the cut, so that a caption can follow
    ax.add_patch(plt.Rectangle((-1, -1), 12, 1.3, fc='white', lw=0, zorder=9, clip_on=False))
    label(ax, 'hot rock\nrises', (7.95, 2.2), color=HOT, fontsize=9)
    label(ax, 'cold plate\nsinks', (1.3, 1.95), color=COLD, fontsize=9)
    label(ax, 'a few cm per year', (5.02, 2.95), fontsize=9)
    label(ax, 'mantle: solid rock,\n2,900 km deep', (5.02, 1.95), fontsize=9, color=ROCK)
    label(ax, 'core: iron', (5.0, 0.55), color='white', gid='on-fill', fontsize=9)
    label(ax, 'plate', (5.4, 4.78), to=None, fontsize=9)
    label(ax, 'plate', (8.65, 4.12), fontsize=9)
    label(ax, 'plate', (1.35, 4.12), fontsize=9)
    return fig


if __name__ == '__main__':
    save(make)

"""The interior of the lava planet K2-141 b in models with a strong shell (sketch)."""

from matplotlib.patches import Wedge

from scripts.figures.common import GREY, INK, OCHRE, WIDE, arrow, save, sketch
from scripts.figures.week6._shared import COLD, HOT, IRON, MAGMA, bend, label, layers, polar

# Meier et al. (2026), abstract, Section 3.1 and Fig. 5. The magma ocean has 2 to 3 % of the
# radius (200 to 300 km); the sketch shows 7 %. The core radius is that of Earth (55 %).


def make():
    """Return the figure."""
    fig, ax = sketch(WIDE)
    x, y, r = 5.0, 2.5, 2.2
    layers(ax, x, y, r, [(1.0, '#EFC9B4'), (0.546, IRON)])
    ax.add_patch(Wedge((x, y), r, 95, 265, width=0.07 * r, fc=MAGMA, lw=0, zorder=3))
    ax.add_patch(Wedge((x, y), r, -85, 85, width=0.05 * r, fc='#2F4858', lw=0, zorder=3))
    ax.add_patch(Wedge((x, y), r * 0.95, -80, 80, width=0.035 * r, fc=MAGMA, alpha=0.55, lw=0, zorder=3))
    for a in (180, 0):
        arrow(ax, polar(x, y, 0.57 * r, a), polar(x, y, 0.89 * r, a), HOT, lw=2.4, zorder=6)
    for a in (90, 270):
        arrow(ax, polar(x, y, 0.93 * r, a), polar(x, y, 0.60 * r, a), COLD, lw=2.4, zorder=6)
    for s, a, b in ((1, 165, 104), (-1, 195, 256), (-1, 15, 76), (1, -15, -76)):
        bend(ax, polar(x, y, 0.84 * r, a), polar(x, y, 0.84 * r, b), -0.24 * s, INK, 0.9)
    for dy in (-0.9, -0.3, 0.3, 0.9):
        arrow(ax, (0.2, y + dy), (1.35, y + dy), OCHRE, lw=1.3)
    label(ax, 'starlight', (0.78, 3.85), color=OCHRE, fontsize=9)
    label(ax, 'day', (2.35, 4.45), fontsize=10, fontweight='bold')
    label(ax, 'night', (7.6, 4.45), fontsize=10, fontweight='bold')
    label(ax, 'core', (x, y), color='white', gid='on-fill', fontsize=9)
    label(ax, 'magma ocean,\n200 to 300 km deep', (1.55, 0.72))
    ax.plot([2.45, 3.27], [0.98, 1.4], color=INK, lw=0.6, zorder=7)
    label(ax, 'solid, cold surface', (8.75, 3.35))
    ax.plot([7.0, 7.72], [3.2, 3.35], color=INK, lw=0.6, zorder=7)
    label(ax, 'some melt\nbelow it', (8.55, 1.75))
    ax.plot([6.98, 7.98], [2.04, 1.8], color=INK, lw=0.6, zorder=7)
    label(ax, 'model result,\nnot observed', (8.55, 0.55), color=GREY)
    return fig


if __name__ == '__main__':
    save(make)

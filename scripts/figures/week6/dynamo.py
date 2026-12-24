"""How the dynamo of Earth works: a cut through Earth with the solid inner and the liquid outer core (sketch)."""

from scripts.figures.common import BLUE, GREY, INK, WIDE, arrow, np, plt, save, sketch
from scripts.figures.week6._shared import COLD, HOT, bend, label, layers, polar

IRON_SOLID = '#4A4F54'


def make():
    """Return the figure."""
    fig, ax = sketch(WIDE)
    x, y, r = 3.0, 2.5, 1.75
    # Field lines of a dipole outside the planet
    t = np.linspace(0, np.pi, 200)
    for q in (1.2, 1.4, 1.66):
        d = q * r * np.sin(t) ** 2
        for s in (-1, 1):
            keep = d > r
            ax.plot(np.where(keep, x + s * d * np.sin(t), np.nan), y + d * np.cos(t), color=BLUE, lw=0.9)
    layers(ax, x, y, r, [(1, '#EFC9B4'), (0.546, '#E08A3C'), (0.19, IRON_SOLID)])
    for a in (-24, 66, 156, 246):
        # One loop: iron rises, flows along the top of the core and sinks again
        bend(ax, polar(x, y, 0.22 * r, a), polar(x, y, 0.50 * r, a + 24), 0.4, HOT, 1.5, 8)
        bend(ax, polar(x, y, 0.50 * r, a + 32), polar(x, y, 0.22 * r, a + 56), 0.4, COLD, 1.5, 8)
        arrow(ax, polar(x, y, 0.60 * r, a + 24), polar(x, y, 0.86 * r, a + 24), HOT, lw=1.6, zorder=6)
    ax.plot([x, x], [y + 1.03 * r, y + 1.38 * r], color=INK, lw=1)
    bend(ax, (x - 0.24, y + 1.22 * r), (x + 0.26, y + 1.22 * r), 0.7, INK, 1)
    for text, at, start, to in (
        ('mantle', (0.75, 4.55), (1.1, 4.4), polar(x, y, 0.88 * r, 135)),
        ('liquid outer core', (0.98, 0.3), (1.4, 0.5), polar(x, y, 0.42 * r, 222)),
        ('solid inner core', (4.95, 0.3), (4.5, 0.5), polar(x, y, 0.12 * r, -45)),
    ):
        ax.plot([start[0], to[0]], [start[1], to[1]], color=INK, lw=0.6, zorder=7)
        label(ax, text, at)
    needs = [
        (4.0, 'A liquid that conducts', 'iron of the outer core'),
        (2.6, 'Motion', 'the mantle takes heat away,\nand the inner core grows'),
    ]
    for i, (ty, title, text) in enumerate(needs, 1):
        ax.add_patch(plt.Circle((6.45, ty), 0.2, fc=INK, lw=0))
        ax.text(6.45, ty, str(i), color='white', ha='center', va='center', gid='on-fill', fontsize=8.5)
        label(ax, title, (6.85, ty), ha='left', fontsize=9.5, fontweight='bold')
        label(ax, text, (6.85, ty - 0.2 - 0.2 * (1 + text.count('\n'))), ha='left', color=GREY, fontsize=8.5)
    label(ax, 'Rotation helps to order the field.', (6.25, 1.0), ha='left', fontsize=9)
    return fig


if __name__ == '__main__':
    save(make)

"""The loop that limits tidal heating, and the effect of an atmosphere (sketch)."""

from scripts.figures.common import GREY, INK, ORANGE, WIDE, plt, save, sketch
from scripts.figures.week6._shared import HOT, bend, label

# After the feedback in Nicholls et al. (2025)
BOX = dict(boxstyle='round,pad=0.5', fc='white', lw=1.1)


def make():
    """Return the figure."""
    fig, ax = sketch(WIDE)
    boxes = [
        (1.55, 3.95, 'tidal heat', HOT),
        (5.45, 3.95, 'mantle hotter\nand softer', ORANGE),
        (3.5, 0.85, 'less friction\nin the rock', INK),
    ]
    for x, y, t, c in boxes:
        ax.text(x, y, t, ha='center', va='center', color=c, fontsize=9.5, bbox=BOX | {'ec': c}, zorder=5)
    bend(ax, (2.45, 3.95), (4.35, 3.95), 0)
    bend(ax, (5.45, 3.3), (4.65, 0.95), -0.2)
    bend(ax, (2.35, 0.95), (1.55, 3.45), -0.2)
    label(ax, 'warms the rock', (3.4, 4.25), fontsize=8.5)
    label(ax, 'lowers\nthe heat', (1.0, 2.0), fontsize=8.5)
    label(ax, 'the brake', (3.45, 2.75), color=GREY, fontsize=11)
    label(ax, 'in a mantle that is\nalready partly molten', (3.45, 2.2), color=GREY, fontsize=8.5)
    ax.add_patch(plt.Rectangle((7.95, 3.07), 1.8, 1.76, fc='#DCE7EE', lw=0))
    label(ax, 'an atmosphere\nslows the loss\nof heat\nto space', (8.85, 3.95), fontsize=9)
    bend(ax, (7.87, 3.95), (6.55, 3.95), 0, INK, 1.6)
    return fig


if __name__ == '__main__':
    save(make)

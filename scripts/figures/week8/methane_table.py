"""Methane from life and from volcanoes: the gas CO makes the difference.

Idea: Thompson et al. (2022), PNAS 119, e2117933119. The size of the disks is schematic.
"""

from scripts.figures.common import BLUE, GREY, INK, MIST, ORANGE, PALE, plt, save, sketch

ROWS = [
    ('Life', 'microbes make methane\nand can use up CO', ('much', 'yes', 'little')),
    ('Volcanoes', 'only if they give\nmuch methane', ('much', 'yes', 'much')),
]
RADIUS = {'much': 0.42, 'yes': 0.32, 'little': 0.1}


def make():
    """Return the figure."""
    fig, ax = sketch()
    xs = (4.7, 6.7, 8.8)
    ax.add_patch(plt.Rectangle((7.8, 0.25), 2.0, 4.55, fc=MIST, lw=0, zorder=0))
    for x, name in zip(xs, ('CH$_4$', 'CO$_2$', 'CO'), strict=True):
        ax.text(x, 4.4, name, ha='center', va='center', fontweight='bold', color=INK, fontsize=10)
    for i, (name, note, cells) in enumerate(ROWS):
        y = 3.1 - 1.9 * i
        ax.plot([0.25, 9.75], [y + 0.95, y + 0.95], color=PALE, lw=0.9, zorder=1)
        ax.text(0.35, y + 0.4, name, ha='left', va='center', fontweight='bold', color=INK)
        ax.text(0.35, y - 0.25, note, ha='left', va='center', color=GREY)
        for x, amount in zip(xs, cells, strict=True):
            c = ORANGE if x == xs[2] else BLUE
            ax.add_patch(plt.Circle((x, y + 0.2), RADIUS[amount], fc=c, lw=0, zorder=3))
            ax.text(x, y - 0.52, amount, ha='center', va='center', color=c)
    return fig


if __name__ == '__main__':
    save(make)

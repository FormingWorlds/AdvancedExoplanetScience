"""Path of hydrogen from the ground of Earth to space, with the 2 narrow parts that set the rate.

The air is mixed up to about 100 km (Hunten 1973, Sect. 4), and hydrogen has to diffuse only above.
"""

from scripts.figures.common import BLUE, GREEN, GREY, INK, MIST, OCHRE, ORANGE, arrow, plt, save, sketch


def make():
    """Return the figure."""
    fig, ax = sketch()
    for y0, y1, c in ((0, 0.45, '#D9C7A5'), (0.45, 1.65, MIST), (1.65, 2.3, '#C5DDEA'), (2.3, 3.3, MIST), (3.3, 4.1, '#DCE6EA')):
        ax.axhspan(y0, y1, color=c, lw=0, zorder=0)
    for y, name in (
        (0.22, 'ground'),
        (1.05, 'lower air'),
        (1.97, 'cold layer,\nnear 16 km'),
        (2.8, 'mixed air'),
        (3.7, 'above about\n100 km'),
        (4.55, 'space'),
    ):
        ax.text(0.15, y, name, va='center', color=INK)
    # Water vapour: wide below the cold layer, narrow above it
    ax.add_patch(
        plt.Polygon(
            [
                (2.3, 0.45),
                (4.3, 0.45),
                (3.95, 1.65),
                (3.36, 2.3),
                (3.36, 2.75),
                (3.24, 2.75),
                (3.24, 2.3),
                (2.65, 1.65),
            ],
            fc=BLUE,
            lw=0,
            alpha=0.75,
        )
    )
    ax.text(3.3, 1.0, 'water\nvapour', color='white', ha='center', va='center', gid='on-fill')
    for x in (2.2, 4.4):
        arrow(ax, (x, 1.55), (x, 0.65), color=BLUE)
    ax.text(4.55, 1.2, 'most of it freezes\nand falls back', color=BLUE, va='center')
    # Methane passes the cold layer
    ax.add_patch(plt.Rectangle((7.14, 0.45), 0.12, 2.3, fc=GREEN, lw=0))
    ax.text(7.4, 1.2, 'methane', color=GREEN, va='center')
    # Light splits both molecules
    for x in (3.3, 7.2):
        ax.text(x, 2.88, 'light splits it', color=OCHRE, ha='center', va='center')
        side = 1 if x > 5.25 else -1
        arrow(ax, (x - side * 0.95, 2.93), (5.25 + side * 0.08, 3.22), color=ORANGE)
    arrow(ax, (5.25, 3.3), (5.25, 4.85), color=ORANGE, lw=1.6)
    ax.text(5.4, 3.72, 'hydrogen diffuses up', color=ORANGE, va='center')
    ax.text(5.4, 4.6, 'and leaves', color=ORANGE, va='center')
    # The 2 steps that set the rate
    for y0, y1 in ((1.7, 2.25), (3.35, 4.05)):
        ax.plot([8.55, 8.67, 8.67, 8.55], [y0, y0, y1, y1], color=INK, lw=0.9)
    ax.text(8.8, 2.8, 'narrow\nparts: set\nthe rate', va='center', color=INK, weight='medium')
    ax.text(8.4, 4.28, 'exobase', ha='right', va='center', color=INK)
    ax.plot([2.0, 8.4], [4.1, 4.1], color=GREY, lw=0.7, ls=(0, (4, 3)))
    return fig


if __name__ == '__main__':
    save(make)

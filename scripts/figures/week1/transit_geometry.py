"""Zones from which an observer sees the transit of a close and of a distant planet."""

from matplotlib.patches import Wedge

from scripts.figures.common import (
    BLUE,
    GREY,
    INK,
    ORANGE,
    ball,
    np,
    save,
    sketch,
    star,
)


def make():
    """Return the figure."""
    fig, ax = sketch()
    for x, a, c, name, chance in (
        (2.45, 0.95, ORANGE, 'Planet at 0.05 au', 'about 9 %'),
        (7.55, 1.75, BLUE, 'Planet at 1 au', 'about 0.5 %'),
    ):
        y, r = 2.65, 0.34
        half = np.degrees(np.arcsin(r / a)) * (1 if a < 1 else 0.45)
        for side in (0, 180):
            ax.add_patch(Wedge((x, y), 2.3, side - half, side + half, fc=c, alpha=0.18, lw=0))
        ax.plot([x - 2.3, x + 2.3], [y, y], color=GREY, lw=0.6, ls=(0, (4, 3)))
        star(ax, x, y, r)
        for s in (-1, 1):
            ball(ax, x + s * a, y, 0.1, c, light=180 if s > 0 else 0)
        ax.text(x, 4.62, name, ha='center', va='center', fontweight='bold', color=c)
        ax.text(x, 0.95, f'{chance} of all directions', ha='center', va='center', color=c)
    ax.text(
        5,
        0.35,
        'The coloured zone holds all observers that see a transit. Not to scale.',
        ha='center',
        va='center',
        color=GREY,
    )
    ax.plot([5, 5], [0.8, 4.7], color=INK, lw=0.4)
    return fig


if __name__ == '__main__':
    save(make)

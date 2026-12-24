"""Star and planet on their orbits around the common centre of mass at 4 times."""

from scripts.figures.common import (
    BLUE,
    GREY,
    INK,
    PALE,
    RED,
    arrow,
    ball,
    np,
    plt,
    save,
    sketch,
    star,
)

TIMES = [
    (0, 'toward us:\nshift to blue', BLUE),
    (90, 'across:\nno shift', GREY),
    (180, 'away from us:\nshift to red', RED),
    (270, 'across:\nno shift', GREY),
]


def make():
    """Return the figure."""
    fig, ax = sketch()
    big, small = 1.0, 0.27
    for i, (angle, text, c) in enumerate(TIMES):
        x, y, a = 1.3 + 2.47 * i, 3.2, np.radians(angle)
        ax.add_patch(plt.Circle((x, y), big, fc='none', ec=PALE, lw=0.9))
        ax.add_patch(plt.Circle((x, y), small, fc='none', ec=GREY, lw=0.7, zorder=5))
        sx, sy = x - small * np.cos(a), y - small * np.sin(a)
        star(ax, sx, sy, 0.2)
        ball(ax, x + big * np.cos(a), y + big * np.sin(a), 0.1, BLUE, light=angle + 180)
        ax.plot(x, y, '+', ms=6, color=INK, zorder=6)
        vx, vy = np.sin(a), -np.cos(a)
        arrow(ax, (sx, sy), (sx + 0.62 * vx, sy + 0.62 * vy), c, lw=1.6, zorder=7)
        ax.text(x, 4.72, f'time {i + 1}', ha='center', va='center', fontweight='bold')
        ax.text(x, 1.45, text, ha='center', va='center', color=c)
    ax.text(
        5,
        0.42,
        'We look from below. The cross marks the common centre of mass.',
        ha='center',
        va='center',
        color=GREY,
    )
    return fig


if __name__ == '__main__':
    save(make)

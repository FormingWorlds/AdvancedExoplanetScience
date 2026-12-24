"""A planet that does not rotate, and a planet that rotates once per orbit."""

from scripts.figures.common import (
    BLUE,
    GREY,
    INK,
    ORANGE,
    PALE,
    arrow,
    ball,
    np,
    plt,
    save,
    sketch,
    star,
)


def make():
    """Return the figure."""
    fig, ax = sketch()
    for x, spin, title, note in (
        (2.4, 0, 'No rotation', 'The mark sees the star\nonly for a part of the orbit.'),
        (7.6, 1, 'One rotation per orbit', 'The mark always\nsees the star.'),
    ):
        y, r = 2.75, 1.35
        ax.add_patch(plt.Circle((x, y), r, fc='none', ec=PALE, lw=0.9))
        star(ax, x, y, 0.36)
        for angle in range(0, 360, 60):
            a = np.radians(angle)
            px, py = x + r * np.cos(a), y + r * np.sin(a)
            ball(ax, px, py, 0.25, BLUE, light=angle + 180)
            m = np.radians(180 + spin * angle)
            ax.plot(
                [px, px + 0.25 * np.cos(m)],
                [py, py + 0.25 * np.sin(m)],
                color=ORANGE,
                lw=1.6,
                zorder=6,
                solid_capstyle='butt',
            )
            ax.plot(px + 0.25 * np.cos(m), py + 0.25 * np.sin(m), 'o', ms=3.4, color=ORANGE, zorder=7)
        ax.text(x, 4.72, title, ha='center', va='center', fontweight='bold', color=INK)
        ax.text(x, 0.52, note, ha='center', va='center', color=GREY)
        arrow(
            ax,
            (x + 1.72 * np.cos(0.32), y + 1.72 * np.sin(0.32)),
            (x + 1.72 * np.cos(0.72), y + 1.72 * np.sin(0.72)),
            GREY,
        )
    return fig


if __name__ == '__main__':
    save(make)

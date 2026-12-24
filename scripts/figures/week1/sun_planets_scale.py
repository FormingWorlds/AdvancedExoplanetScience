"""The Sun, Jupiter, Neptune, Earth and Mars at 1 scale."""

from scripts.figures.common import (
    BLUE,
    INK,
    ORANGE,
    RSUN,
    ball,
    save,
    sketch,
    solar_system,
    star,
)


def make():
    """Return the figure."""
    s = solar_system()
    unit = 0.032
    fig, ax = sketch()
    r_sun = RSUN / 6.371e6
    star(ax, -1.1, 2.5, r_sun * unit)
    ax.text(0.15, 2.5, f'Sun\n{r_sun:.0f} Earth radii', va='center', color=INK, gid='on-fill')
    for n, x, c in (
        ('Jupiter', 3.9, ORANGE),
        ('Neptune', 5.7, BLUE),
        ('Earth', 7.3, BLUE),
        ('Mars', 8.8, ORANGE),
    ):
        ball(ax, x, 2.5, s[n]['r'] * unit, c, light=180)
        r = s[n]['r']
        ax.text(x, 1.72, f'{n}\n{r:.1f}' if n != 'Earth' else 'Earth\n1', ha='center', va='center', color=INK)
    return fig


if __name__ == '__main__':
    save(make)

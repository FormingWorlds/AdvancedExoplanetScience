"""Energy that a planet absorbs, reflects and emits."""

from scripts.figures.common import INK, OCHRE, RED, arrow, ball, np, save, sketch, star


def make():
    """Return the figure."""
    fig, ax = sketch()
    star(ax, -0.55, 2.5, 1.35)
    x, y, r = 6.1, 2.5, 1.0
    ball(ax, x, y, r, '#0072A1', light=180)
    for dy in (-0.66, -0.22, 0.22, 0.66):
        arrow(ax, (1.2, y + dy), (x - np.sqrt(r**2 - dy**2) - 0.05, y + dy), OCHRE, lw=1.3)
    ax.text(2.9, 3.55, 'light of the star', color=OCHRE, ha='center', va='center')
    ax.text(2.9, 1.42, 'It meets the area of a disk, $\\pi R^2$.', color=INK, ha='center', va='center')
    arrow(ax, (x - 0.72, y + 0.78), (x - 1.75, y + 2.05), OCHRE, lw=1.3)
    ax.text(x - 1.95, y + 2.1, 'reflected part: albedo', color=OCHRE, ha='right', va='center')
    for a in np.radians([-132, -104, -72, -40, -8, 24, 56, 84, 110]):
        c, s = np.cos(a), np.sin(a)
        arrow(ax, (x + 1.08 * c, y + 1.08 * s), (x + 1.75 * c, y + 1.75 * s), RED, lw=1.1)
    ax.text(8.15, 2.5, 'heat leaves\nthe whole\nsurface, $4 \\pi R^2$', color=RED, ha='left', va='center')
    return fig


if __name__ == '__main__':
    save(make)

"""Two planets with the same radius and a different inside and birth place."""

from scripts.figures.common import BLUE, GREY, INK, OCHRE, ORANGE, arrow, save, sketch, star
from scripts.figures.week3._shared import cut_planet

# R stands for 2.4 Earth radii. At the same mass, a planet with half its mass in water has
# half the rock, so its rocky core is smaller (0.55 against 0.66)
R = 1.0


def make():
    """Return the figure."""
    fig, ax = sketch()
    y = 3.3
    for x, title, layers, names in (
        (
            2.5,
            'Rock with hydrogen',
            [(R, '#F2E3B3'), (0.66, ORANGE)],
            [('hydrogen', 0.83), ('rock and iron', 0.2)],
        ),
        (
            7.5,
            'Rock with much water',
            [(R, '#7FBEDB'), (0.55, ORANGE)],
            [('water', 0.85), ('rock and iron', 0.2)],
        ),
    ):
        cut_planet(ax, x, y, layers)
        ax.text(x, 4.68, title, ha='center', va='center', fontweight='bold')
        for (n, r), dy in zip(names, (0.45, -0.35), strict=True):
            px = x + (max(r * r - dy * dy, 0.01)) ** 0.5
            ax.plot([px, x + 1.25], [y + dy, y + dy], color=INK, lw=0.7, zorder=8)
            ax.text(x + 1.32, y + dy, n, va='center', fontsize=8)
        ax.annotate(
            '',
            (x - R - 0.2, y + R),
            (x - R - 0.2, y - R),
            arrowprops=dict(arrowstyle='<->', color=GREY, lw=0.8),
        )
        ax.text(x - R - 0.32, y, 'same\nsize', ha='right', va='center', color=GREY, fontsize=8)
        # Disk from the side: star, snow line and birth place
        ax.plot([x - 1.75, x + 1.9], [1.1, 1.1], color=OCHRE, lw=5, alpha=0.35, solid_capstyle='round')
        star(ax, x - 1.9, 1.1, 0.2)
        ax.plot([x + 0.35, x + 0.35], [0.72, 1.48], color=BLUE, lw=1, ls=(0, (3, 2)))
        ax.text(x + 0.35, 1.68, 'snow line', color=BLUE, ha='center', va='center', fontsize=8)
    ax.plot(1.55, 1.1, 'o', color=ORANGE, ms=6)
    ax.text(1.75, 0.42, 'born inside,\nwithout ice', ha='center', va='center', fontsize=8)
    ax.plot(8.9, 1.1, 'o', color=BLUE, ms=6)
    arrow(ax, (8.75, 1.1), (6.5, 1.1), color=INK)
    ax.text(8.3, 0.42, 'born outside with ice,\nthen moved inward', ha='center', va='center', fontsize=8)
    return fig


if __name__ == '__main__':
    save(make)

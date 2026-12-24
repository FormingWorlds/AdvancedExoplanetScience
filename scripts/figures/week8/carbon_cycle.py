"""The carbon cycle between volcanoes, air, rock, ocean and mantle, and its feedback.

Idea: Walker, Hays and Kasting (1981), JGR 86, 9776.
"""

from scripts.figures.common import BLUE, GREY, INK, ORANGE, RED, arrow, np, plt, save, sketch
from scripts.figures.week8._shared import drop

ROCK, SEA, MANTLE, CHALK, PLATE = '#C9B79C', '#7FC1E3', '#E3A183', '#F3C451', '#6B5A48'


def make():
    """Return the figure."""
    fig, ax = sketch()
    # Mantle, crust, sea and land
    ax.add_patch(plt.Rectangle((0.15, 0.2), 6.2, 1.15, fc=MANTLE, lw=0))
    ax.add_patch(
        plt.Polygon(
            [(0.15, 1.35), (0.15, 1.75), (2.35, 1.75), (3.0, 2.45), (6.35, 2.45), (6.35, 1.35)], fc=ROCK, lw=0
        )
    )
    ax.add_patch(plt.Polygon([(0.15, 1.75), (2.35, 1.75), (2.85, 2.28), (0.15, 2.28)], fc=SEA, lw=0))
    ax.add_patch(plt.Polygon([(4.75, 2.45), (5.3, 3.3), (5.6, 3.3), (6.15, 2.45)], fc='#8C7355', lw=0))
    ax.plot([5.45, 5.45], [1.35, 3.3], color=RED, lw=2.0, zorder=3)
    # Path of the carbon
    ax.text(2.6, 4.62, 'CO$_2$ in the air', ha='center', va='center', fontweight='bold', color=INK)
    arrow(ax, (5.4, 3.45), (3.75, 4.55), RED, lw=1.3)
    ax.text(5.65, 3.65, 'volcano', ha='left', va='center', color=RED)
    for dx in (0, 0.35, 0.7):
        drop(ax, 3.35 + dx, 3.62 - 0.12 * (dx == 0.35), 0.075, BLUE)
    arrow(ax, (3.0, 4.35), (3.4, 2.6), BLUE, lw=1.3)
    ax.text(3.6, 3.15, 'rain', ha='left', va='center', color=BLUE)
    ax.text(3.6, 2.05, 'reacts with rock', ha='center', va='center', color=INK, fontsize=8, gid='on-fill')
    arrow(ax, (3.2, 2.62), (2.1, 2.42), INK, lw=1.3)
    ax.text(1.0, 2.05, 'ocean', ha='center', va='center', color=INK, fontsize=8, gid='on-fill')
    # The sea floor bends and sinks into the mantle, with carbonate on top
    s = np.linspace(0, 1, 40)
    px, py = 0.15 + 3.5 * s, 1.72 - 1.05 * np.clip((s - 0.45) / 0.55, 0, 1) ** 1.6
    ax.fill_between(px, py - 0.3, py, color=PLATE, lw=0, zorder=2)
    ax.plot(px, py, color=CHALK, lw=3.4, solid_capstyle='butt', zorder=3)
    ax.text(
        0.95, 1.56, 'carbonate', ha='center', va='center', color=CHALK, fontsize=8, zorder=4, gid='on-fill'
    )
    ax.text(1.55, 0.72, 'sinking plate', ha='center', va='center', color=INK, fontsize=8, gid='on-fill')
    arrow(ax, (2.1, 1.3), (3.2, 0.62), 'white', lw=1.3)
    ax.text(4.95, 0.45, 'mantle', ha='center', va='center', color=INK, fontsize=8, gid='on-fill')
    arrow(ax, (3.95, 0.72), (5.4, 1.33), INK, lw=1.3)
    # The feedback
    x, y, r = 8.25, 2.35, 1.35
    ax.text(x, 4.62, 'The thermostat', ha='center', va='center', fontweight='bold', color=INK)
    nodes = (
        ('warmer', ORANGE),
        ('faster\nreaction', INK),
        ('less CO$_2$', INK),
        ('cooler', BLUE),
        ('slower\nreaction', INK),
        ('more CO$_2$', INK),
    )
    for i, (name, c) in enumerate(nodes):
        mid = 90 - 60 * i
        b = np.radians(mid)
        ax.text(
            x + r * np.cos(b),
            y + r * np.sin(b),
            name,
            ha='center',
            va='center',
            color=c,
            linespacing=1.1,
            fontsize=8,
        )
        a = np.radians(np.linspace(mid - 22, mid - 38, 20))
        px, py = x + r * np.cos(a), y + r * np.sin(a)
        ax.plot(px[:-2], py[:-2], color=GREY, lw=1.2)
        arrow(ax, (px[-4], py[-4]), (px[-1], py[-1]), GREY, lw=1.2)
    return fig


if __name__ == '__main__':
    save(make)

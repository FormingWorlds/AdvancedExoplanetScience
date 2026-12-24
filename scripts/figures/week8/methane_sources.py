"""Three sources of methane without life: volcanoes, water with rock, and impacts.

Idea: Fig. 2 of Thompson et al. (2022), PNAS 119, e2117933119. Schematic, not to scale.
"""

from scripts.figures.common import BLUE, GREY, INK, MIST, OCHRE, ORANGE, PALE, arrow, np, plt, save, sketch
from scripts.figures.week8._shared import drop

ROCK, DARK = '#C9B79C', '#8E7455'


def cloud(ax, x, y):
    """Draw a cloud of methane with its name."""
    for dx, dy, r in ((-0.34, 0.0, 0.26), (0.0, 0.08, 0.36), (0.36, 0.0, 0.26)):
        ax.add_patch(plt.Circle((x + dx, y + dy), r, fc=BLUE, lw=0, zorder=5))
    ax.text(
        x,
        y + 0.04,
        'CH$_4$',
        ha='center',
        va='center',
        color='white',
        fontweight='bold',
        zorder=6,
        gid='on-fill',
    )


def make():
    """Return the figure."""
    fig, ax = sketch()
    names = ('Volcanoes', 'Water with rock', 'Impacts')
    notes = ('gas from molten rock', 'iron in the rock reacts', 'iron from asteroids')
    for i, (name, note) in enumerate(zip(names, notes, strict=True)):
        x = 1.75 + 3.25 * i
        ax.add_patch(plt.Rectangle((x - 1.5, 1.95), 3.0, 0.45, fc=ROCK, lw=0))
        ax.add_patch(plt.Rectangle((x - 1.5, 1.2), 3.0, 3.6, fc='none', ec=PALE, lw=0.9))
        ax.text(x, 4.54, name, ha='center', va='center', fontweight='bold', color=INK)
        ax.text(x, 1.55, note, ha='center', va='center', color=GREY)
    # Volcano
    ax.add_patch(plt.Polygon([(0.75, 2.4), (1.5, 3.2), (1.8, 3.2), (2.55, 2.4)], fc=DARK, lw=0))
    ax.plot([1.65, 1.65], [1.98, 3.2], color=ORANGE, lw=3, solid_capstyle='butt')
    arrow(ax, (1.65, 3.25), (1.65, 3.52), INK, lw=1.1)
    cloud(ax, 1.65, 3.85)
    # Water in cracks of the rock
    ax.add_patch(plt.Rectangle((3.5, 2.4), 3.0, 0.42, fc=BLUE, alpha=0.35, lw=0))
    for x in (4.2, 5.0, 5.8):
        ax.plot([x, x + 0.1, x - 0.02, x + 0.06], [2.4, 2.27, 2.15, 2.0], color=BLUE, lw=1.4)
    drop(ax, 4.1, 3.3, 0.15, BLUE)
    arrow(ax, (5.0, 2.9), (5.0, 3.42), INK, lw=1.1)
    cloud(ax, 5.0, 3.85)
    # Asteroid
    a = np.radians(np.arange(0, 360, 45))
    r = 0.24 * np.array([1, 0.85, 1.1, 0.9, 1, 1.12, 0.88, 1.05])
    ax.add_patch(plt.Polygon(np.c_[7.45 + r * np.cos(a), 3.45 + r * np.sin(a)], fc=DARK, lw=0, zorder=4))
    arrow(ax, (7.6, 3.2), (7.98, 2.55), OCHRE, lw=1.8)
    arrow(ax, (8.6, 2.55), (8.75, 3.42), INK, lw=1.1)
    cloud(ax, 8.8, 3.85)
    ax.add_patch(plt.Rectangle((0.25, 0.25), 9.5, 0.65, fc=MIST, lw=0))
    ax.text(5.0, 0.57, 'On Earth today, life releases far more methane.', ha='center', va='center', color=INK)
    return fig


if __name__ == '__main__':
    save(make)

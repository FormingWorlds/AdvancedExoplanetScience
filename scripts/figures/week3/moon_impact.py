"""Four steps from a giant impact to the Moon."""

from matplotlib.patches import Ellipse

from scripts.figures.common import BLUE, GREY, ORANGE, RED, arrow, ball, np, plt, save, sketch

EARTH = 0.72
MARS, MOON = 0.53 * EARTH, 0.27 * EARTH  # radii in units of Earth


def make():
    """Return the figure."""
    fig, ax = sketch(size=(5.9, 2.4), ylim=(0, 4.07))
    y, x = 2.15, [1.15, 3.8, 6.3, 8.75]
    ball(ax, x[0] - 0.05, y - 0.35, EARTH, BLUE, light=None)
    ball(ax, x[0] + 0.95, y + 0.95, MARS, ORANGE, light=None)
    arrow(ax, (x[0] + 0.98, y + 0.5), (x[0] + 0.88, y - 0.15), color=RED)
    ball(ax, x[1] - 0.1, y - 0.2, EARTH, BLUE, light=None)
    ax.add_patch(Ellipse((x[1] + 0.55, y + 0.35), 0.95, 0.5, angle=-50, fc=ORANGE, lw=0, zorder=4))
    rng = np.random.default_rng(3)
    a, d = rng.uniform(-0.6, 1.5, 60), rng.uniform(0.85, 1.35, 60)
    ax.scatter(x[1] - 0.1 + d * np.cos(a), y - 0.2 + d * np.sin(a), s=rng.uniform(1, 7, 60), color=RED, lw=0)
    for w, s in zip(np.linspace(2.35, 1.55, 14), np.linspace(0.15, 0.7, 14), strict=True):
        ax.add_patch(Ellipse((x[2], y), w, w * 0.3, fc='none', ec=ORANGE, lw=1.6, alpha=s, zorder=2))
    ax.add_patch(plt.Circle((x[2], y), EARTH, fc=RED, lw=0, zorder=3))
    for w, s in zip(np.linspace(2.35, 1.55, 14), np.linspace(0.15, 0.7, 14), strict=True):
        t = np.linspace(np.pi, 2 * np.pi, 60)
        ax.plot(x[2] + w / 2 * np.cos(t), y + w * 0.15 * np.sin(t), color=ORANGE, lw=1.6, alpha=s, zorder=4)
    ball(ax, x[3] - 0.25, y, EARTH, BLUE, light=None)
    ball(ax, x[3] + 0.95, y + 0.35, MOON, GREY, light=None)
    heads = ['before', 'the impact', 'about one day later', 'later']
    notes = [
        'young Earth and a body\nwith the mass of Mars',
        'most of the iron\nstays in Earth',
        'hot material\norbits Earth',
        'the material\nforms the Moon',
    ]
    for xi, h, n in zip(x, heads, notes, strict=True):
        ax.text(xi, 3.82, h, ha='center', va='center', fontweight='bold')
        ax.text(xi, 0.38, n, ha='center', va='center', fontsize=8)
    return fig


if __name__ == '__main__':
    save(make)

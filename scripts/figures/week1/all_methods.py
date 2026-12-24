"""Five methods to find a planet and the quantity that each one measures."""

from matplotlib.patches import Ellipse

from scripts.figures.common import (
    BLUE,
    GREEN,
    GREY,
    INK,
    OCHRE,
    ORANGE,
    PALE,
    VIOLET,
    arrow,
    ball,
    np,
    plt,
    save,
    sketch,
    star,
    transit_curve,
)

METHODS = [
    ('Transit', 'radius', BLUE),
    ('Radial\nvelocity', 'minimum\nmass', ORANGE),
    ('Motion on\nthe sky', 'true mass', OCHRE),
    ('Microlensing', 'mass compared\nwith the star', VIOLET),
    ('Direct\nimage', 'light of\nthe planet', GREEN),
]


def make():
    """Return the figure."""
    fig, ax = sketch()
    y, xs = 3.75, [1.03 + 1.985 * i for i in range(5)]
    for x, (name, what, c) in zip(xs, METHODS, strict=True):
        ax.add_patch(plt.Rectangle((x - 0.92, 0.12), 1.84, 4.76, fc='none', ec=PALE, lw=0.9))
        ax.text(x, 1.62, name, ha='center', va='center', color=c, fontweight='bold')
        ax.text(x, 0.68, what, ha='center', va='center', color=INK)
        del name
    t = np.linspace(-1, 1, 200)
    # Transit
    star(ax, xs[0], y + 0.2, 0.5)
    ax.add_patch(plt.Circle((xs[0] + 0.12, y + 0.25), 0.09, fc=INK, lw=0, zorder=5))
    ax.plot(xs[0] + 0.75 * t, 2.62 + 22 * (transit_curve(t, 0.12) - 1), color=BLUE)
    # Radial velocity
    star(ax, xs[1], y + 0.2, 0.32)
    arrow(ax, (xs[1] - 0.36, y + 0.2), (xs[1] - 0.8, y + 0.2), BLUE, lw=1.3)
    arrow(ax, (xs[1] + 0.36, y + 0.2), (xs[1] + 0.8, y + 0.2), ORANGE, lw=1.3)
    ax.plot(xs[1] + 0.75 * t, 2.5 + 0.22 * np.sin(2 * np.pi * t), color=ORANGE)
    # Motion on the sky
    ax.add_patch(Ellipse((xs[2], y - 0.25), 1.2, 0.8, angle=20, fc='none', ec=OCHRE, lw=1.1))
    a = np.radians([10, 80, 150, 220, 290])
    c, s = np.cos(np.radians(20)), np.sin(np.radians(20))
    px, py = 0.6 * np.cos(a), 0.4 * np.sin(a)
    for u, v in zip(xs[2] + c * px - s * py, y - 0.25 + s * px + c * py, strict=True):
        star(ax, u, v, 0.1)
    # Microlensing: a smooth peak with a short extra peak
    u = np.sqrt(0.12 + (1.6 * t) ** 2)
    bright = (u**2 + 2) / (u * np.sqrt(u**2 + 4)) + 0.75 * np.exp(-(((t - 0.42) / 0.035) ** 2))
    ax.plot(xs[3] + 0.78 * t, 2.35 + 0.62 * (bright - 1), color=VIOLET)
    # Direct image: the star behind a mask
    ax.add_patch(plt.Rectangle((xs[4] - 0.72, 2.35), 1.44, 2.1, fc='#0B1C26', lw=0))
    ax.add_patch(plt.Circle((xs[4], 3.4), 0.27, fc=GREY, lw=0))
    ball(ax, xs[4] + 0.45, 3.95, 0.08, '#8FE0C0', light=None)
    ax.text(xs[4] + 0.36, 4.2, 'planet', color='#8FE0C0', ha='center', va='center', fontsize=7)
    ax.text(xs[4], 2.68, 'star, covered', color='#CBD2D7', ha='center', va='center', fontsize=7)
    return fig


if __name__ == '__main__':
    save(make)

"""The exobase of Earth: particles that collide below it and fly free above it, and the temperature.

Temperature of the U.S. Standard Atmosphere, 1976 (Tables 4 and 5, Eqs. 27 to 32).
"""

from scripts.figures.common import BLUE, GREY, INK, ORANGE, RED, WIDE, np, plt, save


def temperature(z):
    """Return the temperature of the standard atmosphere in K at the height ``z`` in km."""
    z = np.asarray(z, float)
    low = np.interp(
        z, [0, 11, 20, 32, 47, 51, 71, 86], [288.15, 216.65, 216.65, 228.65, 270.65, 270.65, 214.65, 186.87]
    )
    oval = 263.19 - 76.32 * np.sqrt(np.clip(1 - ((z - 91) / 19.943) ** 2, 0, None))
    xi = (z - 120) * (6356.77 + 120) / (6356.77 + z)
    top = 1000 - 640 * np.exp(-0.01875 * xi)
    return np.select([z <= 86, z <= 91, z <= 110, z <= 120], [low, 186.87, oval, 240 + 12 * (z - 110)], top)


def make():
    """Return the figure."""
    rng = np.random.default_rng(4)
    fig, (ax, t) = plt.subplots(1, 2, figsize=WIDE, sharey=True, width_ratios=[1.9, 1])
    # Dots: many near the ground, few near the exobase
    z = rng.exponential(150, 900)
    z = z[(z > 4) & (z < 1000)]
    x = rng.uniform(0.1, 9.9, z.size)
    ax.scatter(x, z, s=3, c=BLUE, alpha=0.45, lw=0)
    ax.axhline(500, color=INK, lw=0.9, ls=(0, (4, 3)))
    ax.text(
        9.9,
        520,
        'exobase, at about 500 km',
        ha='right',
        va='bottom',
        bbox=dict(fc='white', ec='none', pad=1.0),
    )
    # A particle that collides again and again
    px, pz = [6.9, 7.7, 7.2, 8.3, 7.8, 8.9, 8.2], [110, 160, 215, 235, 300, 330, 400]
    ax.plot(px, pz, color=ORANGE, lw=1.2)
    ax.plot(px, pz, 'o', ms=3, color=ORANGE)
    ax.text(
        3.3,
        170,
        'below: many collisions',
        color=ORANGE,
        ha='center',
        va='center',
        bbox=dict(fc='white', ec='none', pad=1.5),
    )
    # Free paths above the exobase: 1 falls back, 1 leaves
    s = np.linspace(0, 1, 60)
    ax.plot(0.5 + 2.6 * s, 500 + 4 * 330 * s * (1 - s), color=BLUE, lw=1.2)
    ax.annotate(
        '', (3.1, 500), (3.06, 520), arrowprops=dict(arrowstyle='-|>', color=BLUE, mutation_scale=9, lw=1.2)
    )
    ax.annotate(
        '', (5.6, 985), (4.4, 500), arrowprops=dict(arrowstyle='-|>', color=RED, mutation_scale=9, lw=1.3)
    )
    ax.text(0.2, 860, 'too slow: falls back', color=BLUE)
    ax.text(5.6, 800, 'fast enough:\nleaves', color=RED, va='center')
    ax.set(xlim=(0, 10), ylim=(0, 1000), ylabel='Height above the ground (km)', xticks=[])
    ax.spines['bottom'].set_visible(True)
    h = np.linspace(0, 1000, 2000)
    t.plot(temperature(h), h, color=RED)
    t.plot([255, 255], [0, 1000], color=GREY, lw=0.9, ls=(0, (4, 3)))
    t.text(300, 760, 'equilibrium\ntemperature,\n255 K', color=GREY, va='center')
    t.text(740, 320, 'air of\nEarth', color=RED, ha='right', va='center')
    t.set(xlim=(100, 1100), xticks=[200, 600, 1000], xlabel='Temperature (K)')
    return fig


if __name__ == '__main__':
    save(make)

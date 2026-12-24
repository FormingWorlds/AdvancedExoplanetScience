"""Pressure against height for Earth, Jupiter and WASP-39 b, with 1 scale height marked."""

from scripts.figures.common import BLUE, GREY, OCHRE, ORANGE, WIDE, G, np, plt, save, solar_system
from scripts.figures.week2._shared import W39_G, scale_height

# Temperature (K) and mean particle mass (in hydrogen masses)
EARTH, JUPITER, WASP39 = (288, 28.97), (165, 2.2), (1100, 2.3)


def heights():
    """Return the scale heights in km."""
    s = solar_system()
    g = {n: G * s[n]['mass_kg'] / (s[n]['radius_km'] * 1e3) ** 2 for n in ('Earth', 'Jupiter')}
    return {
        'Earth': scale_height(*EARTH, g['Earth']) / 1e3,
        'Jupiter': scale_height(*JUPITER, g['Jupiter']) / 1e3,
        'WASP-39 b': scale_height(*WASP39, W39_G) / 1e3,
    }


def bar(ax, h, p, color, text, dx):
    """Mark the height over which the pressure falls by a factor of 2.7."""
    z = h * np.log(1 / p)
    q = p / np.e
    ax.plot([q, q], [z, z + h], color=color, lw=3.2, solid_capstyle='butt', zorder=4)
    ax.plot([q, p], [z, z], color=color, lw=0.7, zorder=4)
    ax.text(q / dx, z + h * 0.35, text, color=color, ha='right', va='center')


def make():
    """Return the figure."""
    h, p = heights(), np.logspace(0, -4, 200)
    fig, axes = plt.subplots(1, 2, figsize=WIDE)
    colors = {'Earth': BLUE, 'Jupiter': OCHRE, 'WASP-39 b': ORANGE}
    for ax, top in zip(axes, (120, 4500), strict=True):
        for n, c in colors.items():
            ax.plot(p, h[n] * np.log(1 / p), color=c)
        ax.set(xscale='log', xlim=(1e-4, 1.15), ylim=(0, top), xlabel='Pressure (bar)')
        ax.set_xticks([1e-4, 1e-3, 1e-2, 1e-1, 1], ['0.0001', '0.001', '0.01', '0.1', '1'])
    ax, bx = axes
    ax.set(ylabel='Height (km)', title='The lowest 120 km')
    bx.set(title='The lowest 4,500 km')
    bar(ax, h['Earth'], 0.05, BLUE, 'about 8 km', 1.3)
    bar(ax, h['Jupiter'], 0.1, OCHRE, 'about 24 km', 1.3)
    bar(bx, h['WASP-39 b'], 0.1, ORANGE, 'about 900 km', 1.3)
    ax.text(3.2e-4, 78, 'Earth', color=BLUE, ha='center', va='center')
    ax.text(0.0026, 112, 'Jupiter', color=OCHRE, ha='right', va='center')
    ax.text(0.7, 112, 'WASP-39 b', color=ORANGE, ha='right', va='center')
    bx.text(0.006, 3900, 'WASP-39 b', color=ORANGE, ha='right', va='center')
    bx.text(3e-4, 480, 'Earth and Jupiter', color=GREY, ha='left', va='center')
    return fig


if __name__ == '__main__':
    save(make)

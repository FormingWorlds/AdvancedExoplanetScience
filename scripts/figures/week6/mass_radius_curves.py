"""Mass-radius diagram with curves for iron, rock, water and an Earth-like mixture, and TRAPPIST-1."""

from scripts.figures.common import GREY, INK, np, plt, save, solar_system
from scripts.figures.week6._shared import IRON, ROCK, WATER, planet

# Mass and radius with errors: Agol et al. (2021), Table 6
TRAPPIST1 = {
    'b': (1.374, 0.069, 1.116, 0.014),
    'c': (1.308, 0.056, 1.097, 0.014),
    'd': (0.388, 0.012, 0.788, 0.011),
    'e': (0.692, 0.022, 0.920, 0.013),
    'f': (1.039, 0.031, 1.045, 0.013),
    'g': (1.321, 0.038, 1.129, 0.015),
    'h': (0.326, 0.020, 0.755, 0.014),
}
CURVES = [
    ('water', 0, 1, WATER, '-', 1.4),
    ('rock', 0, 0, ROCK, '-', 1.4),
    ('Earth-like', 0.325, 0, INK, '--', 1.2),
    ('iron', 1, 0, IRON, '-', 1.4),
]


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=(4.2, 2.86))
    x = np.logspace(np.log10(0.26), np.log10(2.2), 24)
    for name, core, water, c, ls, lw in CURVES:
        y = [planet(m, core, water)['r'] for m in x]
        ax.plot(x, y, color=c, ls=ls, lw=lw)
        ax.text(2.28, y[-1], name, color=c, va='center')
    for m, dm, r, dr in TRAPPIST1.values():
        ax.errorbar(m, r, dr, dm, fmt='o', ms=3.6, color='#4E2585', elinewidth=0.9)
    s = solar_system()
    for n in ('Earth', 'Venus'):
        ax.plot(s[n]['m'], s[n]['r'], 'D', ms=4.2, mfc='white', mec=INK, mew=1.1, zorder=5)
    for text, x, y, to in (('Earth', 1.12, 0.66, (1.01, 0.965)), ('Venus', 0.78, 0.60, (0.812, 0.915))):
        ax.plot([x, to[0]], [y + 0.045, to[1]], color=GREY, lw=0.5, zorder=1)
        ax.text(x, y, text, ha='center', va='center')
    ax.text(0.42, 0.965, 'TRAPPIST-1', color='#4E2585', ha='center', va='center')
    ax.set(xscale='log', xlim=(0.25, 3.6), ylim=(0.48, 1.8))
    ax.set(xlabel='Mass (Earth masses)', ylabel='Radius (Earth radii)')
    ax.set_xticks([0.3, 0.5, 1, 2], ['0.3', '0.5', '1', '2'])
    ax.minorticks_off()
    return fig


if __name__ == '__main__':
    save(make)

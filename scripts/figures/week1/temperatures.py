"""Equilibrium temperature and measured surface temperature of Venus, Earth and Mars."""

from scripts.figures.common import BLUE, GREY, ORANGE, SIDE, np, plt, save, solar_system


def make():
    """Return the figure."""
    s = solar_system()
    fig, ax = plt.subplots(figsize=SIDE)
    a = np.linspace(0.55, 1.75, 200)
    ax.plot(a, 278.3 * 0.7**0.25 / np.sqrt(a), color=GREY, lw=0.8, ls=(0, (4, 3)))
    ax.text(1.72, 165, 'balance of energy, 30 % reflected', color=GREY, ha='right', va='center')
    for n, dx in (('Venus', 0.04), ('Earth', 0.04), ('Mars', 0.04)):
        x, lo, hi = s[n]['a_au'], s[n]['teq'], s[n]['temp']
        ax.plot([x, x], [lo, hi], color=GREY, lw=1, zorder=1)
        ax.plot(x, lo, 'o', ms=5, mfc='white', mec=BLUE, mew=1.2)
        ax.plot(x, hi, 'o', ms=5, color=ORANGE)
        ax.text(x + dx, hi + (0 if n == 'Venus' else 42), f'{n}: {hi:.0f} K', color=ORANGE, va='center')
    ax.plot([], [], 'o', ms=5, color=ORANGE, label='measured surface')
    ax.plot([], [], 'o', ms=5, mfc='white', mec=BLUE, mew=1.2, label='equilibrium temperature')
    ax.legend(loc='upper right', bbox_to_anchor=(1.0, 0.86))
    ax.set(xlim=(0.55, 1.75), ylim=(100, 800), xlabel='Distance from the Sun (au)', ylabel='Temperature (K)')
    return fig


if __name__ == '__main__':
    save(make)

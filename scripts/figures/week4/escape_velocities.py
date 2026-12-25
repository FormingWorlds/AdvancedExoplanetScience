"""Escape velocity of 4 worlds of the solar system and of the sub-Neptune of the example."""

from scripts.figures.common import BLUE, GREY, ORANGE, SIDE, plt, save, solar_system
from scripts.figures.week4._shared import SUB_NEPTUNE, escape_velocity

MOON = (7.346e22, 1.7374e6)  # kg and m, NASA Moon Fact Sheet


def make():
    """Return the figure."""
    s = solar_system()
    worlds = [('Moon', *MOON)] + [(n, s[n]['mass_kg'], s[n]['radius_km'] * 1e3) for n in ('Mars', 'Earth')]
    worlds += [
        ('Sub-Neptune', *SUB_NEPTUNE),
        ('Jupiter', s['Jupiter']['mass_kg'], s['Jupiter']['radius_km'] * 1e3),
    ]
    fig, ax = plt.subplots(figsize=SIDE)
    for i, (name, m, r) in enumerate(worlds):
        v = escape_velocity(m, r)
        c = ORANGE if name == 'Sub-Neptune' else BLUE
        ax.plot([1, v], [i, i], color=GREY, lw=0.6, zorder=1)
        ax.plot(v, i, 'o', ms=6, color=c)
        ax.text(v * 1.17, i, f'{v:.0f}' if v > 20 else f'{v:.1f}', color=c, va='center')
    ax.set_yticks(range(5), ['Moon', 'Mars', 'Earth', 'Sub-Neptune\n(example)', 'Jupiter'])
    ax.set_xscale('log')
    ax.set_xticks([1, 3, 10, 30, 100], ['1', '3', '10', '30', '100'])
    ax.tick_params(axis='y', which='both', length=0)
    ax.set(xlim=(1, 130), ylim=(4.5, -0.5), xlabel='Escape velocity (km/s)')
    ax.minorticks_off()
    return fig


if __name__ == '__main__':
    save(make)

"""Sunlight that Earth and Venus absorb under the young Sun, against the steam limit."""

from scripts.figures.common import BLUE, INK, ORANGE, RED, SIDE, plt, save
from scripts.figures.week5._shared import STEAM_LIMIT, YOUNG_SUN, absorbed

# An albedo of 0.7 for thick clouds is the value of Lebrun et al. 2013, Section 3.4
BARS = [('Earth', 0.3, BLUE), ('Venus', 0.3, ORANGE), ('Venus', 0.7, ORANGE)]
NOTES = ['reflects 30 %', 'reflects 30 %', 'bright clouds:\nreflects 70 %']


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=SIDE)
    for i, (planet, albedo, c) in enumerate(BARS):
        f = absorbed(planet, albedo, YOUNG_SUN)
        ax.bar(i, f, width=0.6, fc=c, ec=c, lw=1, alpha=1 if i < 2 else 0.45)
        ax.text(i, f + 7, f'{f:.0f}', ha='center', va='bottom', color=INK)
    ax.axhline(STEAM_LIMIT, color=RED, lw=1.1, ls=(0, (5, 2)), zorder=0)
    ax.text(-0.42, STEAM_LIMIT + 9, 'limit of thick steam', color=RED, ha='left', va='bottom')
    ax.set(xlim=(-0.5, 2.5), ylim=(0, 370), ylabel='Absorbed sunlight (W/m²)')
    ax.set_xticks(range(3), [f'{b[0]}\n{n}' for b, n in zip(BARS, NOTES, strict=True)])
    ax.minorticks_off()
    ax.tick_params(axis='x', length=0)
    return fig


if __name__ == '__main__':
    save(make)

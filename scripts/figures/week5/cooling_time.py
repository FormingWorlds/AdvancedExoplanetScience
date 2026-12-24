"""Cooling time of a molten mantle against its heat loss, for a fixed heat content."""

from scripts.figures.common import BLUE, GREY, INK, ORANGE, SIDE, SIGMA, YEAR, np, plt, save
from scripts.figures.week5._shared import AREA, HEAT, STEAM_LIMIT, YOUNG_SUN, absorbed


def years(flux):
    """Return the cooling time in years for a heat loss in W/m2."""
    return HEAT / (AREA * flux) / YEAR


def make():
    """Return the figure."""
    bare = SIGMA * 2000.0**4
    steam = STEAM_LIMIT - absorbed('Earth', 0.3, YOUNG_SUN)
    f = np.logspace(1, 6.6, 50)
    fig, ax = plt.subplots(figsize=SIDE)
    ax.loglog(f, years(f), color=GREY, zorder=1)
    ax.plot(steam, years(steam), 'o', ms=8, color=BLUE)
    ax.plot(bare, years(bare), 'o', ms=8, color=ORANGE)
    ax.text(steam * 2.2, years(steam) * 1.4, 'steam atmosphere:\n3.5 million years', color=BLUE, va='center')
    ax.text(bare / 3, years(bare) / 1.6, 'bare magma:\n440 years', color=ORANGE, va='center', ha='right')
    ax.set(xlim=(10, 4e6), ylim=(50, 1e8), xlabel='Net heat loss (W/m²)', ylabel='Cooling time (years)')
    ax.set_xticks([10, 1e3, 1e5], ['10', '1000', '100,000'])
    ax.set_yticks([1e2, 1e4, 1e6, 1e8], ['100', '10,000', '1 million', '100 million'])
    ax.tick_params(colors=INK)
    ax.minorticks_off()
    return fig


if __name__ == '__main__':
    save(make)

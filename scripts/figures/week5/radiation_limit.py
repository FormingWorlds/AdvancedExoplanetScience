"""Heat loss of a planet against surface temperature: black body and steam (schematic)."""

from scripts.figures.common import BLUE, GREY, ORANGE, SIDE, SIGMA, np, plt, save
from scripts.figures.week5._shared import STEAM_LIMIT


def steam(t):
    """Return a sketch of the heat loss under steam in W/m2.

    Flat at the limit, with a new rise above 1600 K that follows Goldblatt et al. 2013,
    Fig. 2b. The shape of the first bend is drawn by hand.
    """
    body = SIGMA * t**4
    flat = (body**-8 + STEAM_LIMIT**-8) ** (-1 / 8)
    return flat + 66 * (np.clip(t - 1600, 0, None) / 400) ** 2


def make():
    """Return the figure."""
    t = np.linspace(250, 2000, 1500)
    fig, ax = plt.subplots(figsize=SIDE)
    ax.plot(t, SIGMA * t**4, color=GREY, ls=(0, (5, 2)))
    ax.plot(t, steam(t), color=BLUE, lw=1.8)
    ax.text(395, 470, 'black body:\nno atmosphere', color=GREY, va='center')
    ax.text(950, 235, 'thick steam: about 280 W/m²', color=BLUE, ha='center', va='center')
    ax.text(1640, 375, 'very hot\nsurface', color=ORANGE, ha='center', va='center')
    ax.set(
        xlim=(250, 2000),
        ylim=(0, 540),
        xlabel='Surface temperature (K)',
        ylabel='Heat loss to space (W/m²)',
    )
    ax.set_xticks([250, 500, 1000, 1500, 2000])
    ax.minorticks_off()
    return fig


if __name__ == '__main__':
    save(make)

"""Calculated rate of false signals of Kepler by planet size (Fressin et al. 2013, Table 1)."""

from scripts.figures.common import BLUE, GREY, ORANGE, SIDE, plt, save

RATES = [
    ('Earth size\n0.8 to 1.25', 12.3),
    ('super-Earths\n1.25 to 2', 8.8),
    ('small Neptunes\n2 to 4', 6.7),
    ('large Neptunes\n4 to 6', 15.9),
    ('giant planets\n6 to 22', 17.7),
]
ALL_SIZES = 9.4


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=SIDE)
    for i, (_, v) in enumerate(RATES):
        ax.barh(i, v, height=0.62, color=BLUE)
        ax.text(v - 0.3, i, f'{v}', va='center', ha='right', color='white')
    ax.axvline(ALL_SIZES, color=ORANGE, lw=1, ls=(0, (4, 3)), zorder=0)
    ax.text(ALL_SIZES, 4.62, f'all sizes: {ALL_SIZES} %', color=ORANGE, ha='center', va='bottom')
    ax.set(xlim=(0, 20), ylim=(-0.6, 4.55), xlabel='False signals among the candidates (%)')
    ax.set_yticks(range(5), [n for n, _ in RATES])
    ax.tick_params(axis='y', length=0)
    ax.minorticks_off()
    ax.text(-0.02, 1.03, 'radius in Earth radii', transform=ax.transAxes, ha='right', color=GREY, fontsize=8)
    return fig


if __name__ == '__main__':
    save(make)

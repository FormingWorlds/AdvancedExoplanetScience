"""Mass and orbital period of the known planets, with the 2 borders of the Neptune desert.

Borders: Eqs. 9 and 10 of Mazeh et al. 2016, converted from Jupiter masses to Earth masses.
"""

from scripts.figures.common import BLUE, GREY, INK, MEARTH, ORANGE, SIDE, archive, mass_measured, np, plt, save
from scripts.figures.week4._shared import MJUP


def border(period, slope, zero):
    """Return the mass of a border in Earth masses; the paper gives log10 of the mass in Jupiter masses."""
    return 10 ** (slope * np.log10(period) + zero) * MJUP / MEARTH


def make():
    """Return the figure."""
    a = archive()
    ok = mass_measured(a)
    fig, ax = plt.subplots(figsize=SIDE)
    ax.scatter(a['pl_orbper'][ok], a['pl_bmasse'][ok], s=3, c=GREY, alpha=0.5, lw=0)
    p = np.geomspace(0.35, 5, 50)
    up, low = border(p, -1.14, 0.230), border(p, 0.98, -1.85)
    ax.fill_between(p, low, up, color=BLUE, alpha=0.1, lw=0)
    ax.plot(p, up, color=ORANGE)
    ax.plot(p, low, color=BLUE, ls=(0, (4, 2)))
    ax.text(0.375, 130, 'Neptune\ndesert', color=INK, va='center', linespacing=1.05)
    ax.text(0.33, 35000, 'upper border: probably not\nmade by X-ray and UV light', color=ORANGE, va='center')
    ax.text(0.33, 0.62, 'lower border', color=BLUE, va='center')
    ax.set_xscale('log')
    ax.set_yscale('log')
    ax.set_xticks([1, 10, 100], ['1', '10', '100'])
    ax.set_yticks([1, 10, 100, 1000, 10000], ['1', '10', '100', '1000', '10,000'])
    ax.set(xlim=(0.3, 300), ylim=(0.35, 100000), xlabel='Orbital period (days)', ylabel='Mass (Earth masses)')
    return fig


if __name__ == '__main__':
    save(make)

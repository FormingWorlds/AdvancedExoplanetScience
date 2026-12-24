"""Radius against period for 117 planets, with the slope of the radius valley."""

from scripts.figures.common import BLUE, GREY, INK, ORANGE, RED, SIDE, np, plt, save
from scripts.figures.week3._shared import table

# Van Eylen et al. 2018, Sect. 5: log R = -0.09 log P + 0.37; Sect. 4: planets that form late
# without gas give a slope between +0.07 and +0.10 (Lopez & Rice 2016)
SLOPE, OFFSET, RISING = -0.09, 0.37, 0.085


def valley(p):
    """Return the radius of the valley in Earth radii at the period p in days."""
    return 10**OFFSET * p**SLOPE


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=SIDE)
    rows = table('van_eylen_2018_table1.csv')
    p = np.array([float(r['period']) for r in rows])
    rp = np.array([float(r['radius']) for r in rows])
    up = rp > valley(p)
    ax.plot(p[up], rp[up], 'o', color=BLUE, ms=3, alpha=0.8, mew=0)
    ax.plot(p[~up], rp[~up], '^', color=RED, ms=3.4, alpha=0.8, mew=0)
    x = np.array([0.7, 290])
    ax.plot(x, valley(x), color=INK, lw=1.6)
    # Only the slope is the prediction; the line crosses the valley at 10 days on purpose
    ax.plot(x, valley(10) * (x / 10) ** RISING, color=ORANGE, lw=1.4, ls=(0, (5, 2)))
    ax.text(330, valley(290), 'measured\nvalley', color=INK, va='center', fontsize=8)
    ax.text(330, valley(10) * 29**RISING, 'formed late,\nwithout gas', color=ORANGE, va='center', fontsize=8)
    ax.text(0.75, 5.6, 'sub-Neptunes', color=BLUE, va='center')
    ax.text(32, 0.6, 'super-Earths\nand smaller', color=RED, va='center')
    ax.set(xscale='log', yscale='log', xlim=(0.6, 1700), ylim=(0.32, 6.5))
    ax.set(xlabel='Orbital period (days)', ylabel='Radius (Earth radii)')
    ax.set_xticks([1, 10, 100], ['1', '10', '100'])
    ax.set_yticks([0.5, 1, 2, 4], ['0.5', '1', '2', '4'])
    ax.minorticks_off()
    ax.spines['bottom'].set_color(GREY)
    return fig


if __name__ == '__main__':
    save(make)

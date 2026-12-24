"""Pressure inside Earth and inside a super-Earth, and what laser experiments reach."""

from scripts.figures.common import BLUE, GREY, INK, ORANGE, plt, save
from scripts.figures.week6._shared import planet

# Pressures in GPa. Inside Earth: own calculation with a core of 32.5 percent of the mass.
# 5 Earth masses and lasers: Millot et al. (2015). The own calculation gives 670 for 5 Earth masses
EARTH = planet(1, 0.325, n=2000)
PLANETS = [
    (EARTH['pb'], 'Earth: base of the mantle'),
    (EARTH['pc'], 'Earth: centre'),
    (500, '5 Earth masses:\nbase of the mantle'),
]
LASER = [(500, 'silica melts\nat 8,300 K'), (2500, 'silica compressed,\ndensity measured')]


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=(3.7, 2.9))
    ax.set(yscale='log', ylim=(8000, 60), xlim=(0, 10))
    ax.spines['bottom'].set_visible(False)
    ax.spines['left'].set_position(('data', 5))
    ax.set_xticks([])
    ax.set_yticks([100, 1000], ['100', '1,000'])
    ax.yaxis.set_tick_params(which='both', direction='inout')
    ax.tick_params(axis='y', labelleft=False)
    for p, t in ((100, '100'), (1000, '1,000')):
        ax.text(5.18, p, t, va='center', color=GREY, fontsize=8)
    ax.text(5, 7600, 'Pressure (GPa)', ha='center', va='center', bbox=dict(fc='white', ec='none', pad=1.5))
    for (p, t), dy in zip(PLANETS, (1, 0.93, 1.16), strict=True):
        ax.plot([4.2, 5], [p, p], color=ORANGE, lw=1.6)
        ax.text(4.0, p * dy, t, ha='right', va='center', color=INK, fontsize=8)
    for p, t in LASER:
        ax.plot([5, 5.8], [p, p], color=BLUE, lw=1.6)
        ax.text(6.0, p, t, ha='left', va='center', color=INK, fontsize=8)
    ax.text(2.6, 72, 'inside planets', ha='center', va='center', color=ORANGE, fontweight='bold')
    ax.text(7.7, 72, 'laser experiments', ha='center', va='center', color=BLUE, fontweight='bold')
    return fig


if __name__ == '__main__':
    save(make)

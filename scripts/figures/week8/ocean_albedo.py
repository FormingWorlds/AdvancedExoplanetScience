"""Part of the starlight that K2-18 b must reflect to have an ocean of water.

Limit 0.5 to 0.6: abstract and Fig. 7 of Leconte et al. (2024), A&A 686, A131.
Albedo of Earth: NASA Planetary Fact Sheet.
"""

from scripts.figures.common import BLUE, GREY, INK, ORANGE, SIDE, plt, save, sketch


def make():
    """Return the figure."""
    fig, ax = sketch(SIDE, (-0.6, 10.6), (0, 7.28))
    y, h = 3.0, 1.1
    ax.add_patch(plt.Rectangle((0, y), 5, h, fc=ORANGE, lw=0))
    ax.add_patch(plt.Rectangle((5, y), 1, h, fc='white', ec=GREY, lw=0, hatch='////'))
    ax.add_patch(plt.Rectangle((6, y), 4, h, fc=BLUE, lw=0))
    ax.text(
        2.5, y + h / 2, 'too hot', ha='center', va='center', color='white', fontweight='bold', gid='on-fill'
    )
    ax.text(
        8.0,
        y + h / 2,
        'cool enough',
        ha='center',
        va='center',
        color='white',
        fontweight='bold',
        gid='on-fill',
    )
    ax.text(
        6.6, 5.35, 'limit in one model with\n1 bar of gas: 0.5 to 0.6', ha='center', va='center', color=INK
    )
    ax.plot([5.5, 5.5], [y + h + 0.08, 4.72], color=INK, lw=0.7)
    ax.plot(3, y + h + 0.28, 'v', ms=6, color=INK)
    ax.text(3, 4.95, 'Earth\n0.3', ha='center', va='center', color=INK)
    for v in (0, 0.2, 0.4, 0.6, 0.8, 1):
        ax.plot([10 * v] * 2, [y - 0.05, y - 0.25], color=GREY, lw=0.8)
        ax.text(10 * v, y - 0.62, f'{v:g}', ha='center', va='center', color=INK, fontsize=8)
    ax.text(
        5,
        1.45,
        'Part of the starlight that\nthe planet reflects (albedo)',
        ha='center',
        va='center',
        color=INK,
    )
    return fig


if __name__ == '__main__':
    save(make)

"""Two possible histories of Venus that end with the same planet."""

from scripts.figures.common import GREY, INK, RED, WIDE, plt, save
from scripts.figures.week5._shared import MAGMA, WATER, fade

DRY = '#E9DCC3'


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=WIDE)
    # x: billion years before today; the borders are model results and not data.
    # Top: magma ocean and steam for up to about 0.1 (Hamano et al. 2013)
    fade(ax, 4.5, 4.33, 2.0, 2.7, [MAGMA, MAGMA, DRY], vertical=False)
    ax.add_patch(plt.Rectangle((0, 2.0), 4.33, 0.7, fc=DRY, lw=0))
    # Bottom: ocean that still exists at 1 to 0.7 in the longest cases
    # (Krissansen-Totton et al. 2021; Way et al. 2016)
    fade(ax, 4.5, 4.4, 0.5, 1.2, [MAGMA, WATER], vertical=False)
    ax.add_patch(plt.Rectangle((0.72, 0.5), 3.68, 0.7, fc=WATER, lw=0))
    fade(ax, 0.72, 0.42, 0.5, 1.2, [WATER, DRY], vertical=False)
    ax.add_patch(plt.Rectangle((0, 0.5), 0.42, 0.7, fc=DRY, lw=0))
    ax.text(4.5, 2.83, 'History 1: never an ocean', fontweight='bold', va='bottom')
    ax.text(4.5, 1.33, 'History 2: first an ocean, then dry', fontweight='bold', va='bottom')
    ax.text(2.1, 2.35, 'dry surface under a thick atmosphere', ha='center', va='center', gid='on-fill')
    ax.text(2.7, 0.85, 'ocean and moderate temperatures', ha='center', va='center', gid='on-fill')
    ax.annotate(
        'steam, then loss of\nthe water to space',
        (4.42, 2.02),
        (4.0, 1.72),
        color=GREY,
        va='center',
        fontsize=8,
        arrowprops=dict(arrowstyle='-', color=GREY, lw=0.6),
    )
    ax.plot([-0.06, -0.12, -0.12, -0.06], [0.5, 0.5, 2.7, 2.7], color=INK, lw=0.8, clip_on=False)
    ax.text(
        -0.2,
        1.6,
        'Venus today:\ndry, with a high\nratio of deuterium\nto hydrogen\n(measured)',
        color=RED,
        va='center',
        clip_on=False,
    )
    ax.set(xlim=(4.5, -1.05), ylim=(0.3, 3.15))
    ax.set_xticks([4.5, 4, 3, 2, 1, 0], ['4.5', '4', '3', '2', '1', 'today'])
    ax.set_xlabel('Billion years ago', x=0.4)
    ax.spines['bottom'].set_bounds(4.5, 0)
    ax.spines['left'].set_visible(False)
    ax.set_yticks([])
    ax.minorticks_off()
    ax.set_aspect('auto')
    return fig


if __name__ == '__main__':
    save(make)

"""Three stages of planet formation on 1 time line."""

from scripts.figures.common import BLUE, GREEN, GREY, ORANGE, WIDE, plt, save
from scripts.figures.week3._shared import ALL_GONE, HALF_GONE, fade_bar


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=(WIDE[0], 2.5))
    # The start and the end of the 2 lower bars are a sketch
    fade_bar(ax, 2, 0.1, HALF_GONE, 2 * ALL_GONE, BLUE)
    fade_bar(ax, 1, 0.6, HALF_GONE, ALL_GONE, GREEN)
    fade_bar(ax, 0, 5, 50, 200, ORANGE)
    kw = dict(va='center', color='white', gid='on-fill', fontweight='bold')
    ax.text(0.13, 2, 'gas disk around the star', **kw)
    ax.text(0.66, 1, 'giant planets grow', **kw)
    ax.text(5.6, 0, 'giant impacts', **kw)
    for x, t in ((HALF_GONE, 'half of the\ndisks gone'), (ALL_GONE, 'almost\nall gone')):
        ax.plot([x, x], [-0.35, 2.4], color=GREY, lw=0.7, ls=(0, (4, 3)), zorder=0)
        ax.text(x, 2.85, t, color=GREY, ha='center', va='center', fontsize=7.5)
    ax.set(xscale='log', xlim=(0.1, 200), ylim=(-0.45, 3.2), yticks=[], xlabel='Time (million years)')
    ax.set_xticks([0.1, 1, 10, 100], ['0.1', '1', '10', '100'])
    ax.spines['left'].set_visible(False)
    return fig


if __name__ == '__main__':
    save(make)

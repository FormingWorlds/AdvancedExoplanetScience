"""What we know about a planet when we only know that it is in the habitable zone."""

from scripts.figures.common import BLUE, GREEN, GREY, INK, PALE, SIDE, ball, plt, save, sketch

ROWS = ['Distance from the star', 'Air', 'Water', 'Surface temperature', 'Life']


def make():
    """Return the figure."""
    fig, ax = sketch(SIDE, (0, 8), (0, 5.2))
    ball(ax, 1.05, 2.6, 0.72, BLUE, light=180)
    ax.text(1.05, 1.45, 'a planet in\nthe zone', ha='center', va='center', color=GREY)
    ax.add_patch(plt.Rectangle((2.25, 0.35), 5.5, 4.5, fc='none', ec=PALE, lw=0.9))
    for i, name in enumerate(ROWS):
        y = 4.3 - 0.85 * i
        known = i == 0
        ax.plot(
            2.75,
            y,
            'o' if known else 's',
            ms=6,
            mfc=GREEN if known else 'white',
            mec=GREEN if known else GREY,
            mew=1.1,
        )
        ax.text(3.1, y, name, ha='left', va='center', color=INK)
        ax.text(
            7.55,
            y,
            'known' if known else '?',
            ha='right',
            va='center',
            color=GREEN if known else GREY,
            fontweight='bold',
        )
    return fig


if __name__ == '__main__':
    save(make)

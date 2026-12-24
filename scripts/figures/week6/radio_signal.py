"""Radio observations of tau Bootis b along its orbit: a possible signal in 2017, none in 2020."""

from scripts.figures.common import BLUE, INK, ORANGE, PALE, WIDE, plt, save
from scripts.figures.week6._shared import label

# Turner et al. (2024): positions of 2020 from Table 1; those of 2017 read from Fig. 1
# without the round ends of the bars (error 0.005)
Y2020 = [
    (0.73, 0.83),
    (0.93, 1.03),
    (0.34, 0.44),
    (0.64, 0.74),
    (0.85, 0.95),
    (0.15, 0.25),
    (0.75, 0.85),
    (0.05, 0.15),
]
Y2017 = [(0.125, 0.155), (0.241, 0.279), (0.335, 0.373), (0.483, 0.520), (0.919, 0.957)]
SIGNAL = [(0.637, 0.668), (0.748, 0.784)]


def bars(ax, y, parts, color, hatch=None, z=2):
    """Draw the observed parts of the orbit; a part that crosses the end continues at the start."""
    for a, b in parts:
        for s, e in ((a, min(b, 1)), (0, b - 1)):
            if e > s:
                ax.add_patch(
                    plt.Rectangle(
                        (s, y - 0.17),
                        e - s,
                        0.34,
                        fc=color,
                        ec=INK if hatch else 'none',
                        hatch=hatch,
                        lw=0.6 if hatch else 0,
                        zorder=z,
                    )
                )


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=(WIDE[0], 2.6))
    for y in (2, 1):
        ax.add_patch(plt.Rectangle((0, y - 0.17), 1, 0.34, fc=PALE, alpha=0.45, lw=0))
    bars(ax, 2, Y2017, BLUE)
    bars(ax, 2, SIGNAL, ORANGE, '////', 3)
    bars(ax, 1, Y2020, BLUE)
    label(ax, 'possible signals', (0.71, 2.38), color=ORANGE, fontsize=9)
    label(ax, 'no signal, 70 % of the orbit observed', (0.5, 0.62), color=BLUE, fontsize=9)
    ax.set(xlim=(0, 1), ylim=(0.4, 2.6), xlabel='Position of the planet on its orbit (1 = full orbit)')
    ax.set_yticks([2, 1], ['2017', '2020'])
    ax.tick_params(axis='y', length=0, labelsize=10)
    ax.yaxis.set_minor_locator(plt.NullLocator())
    ax.spines['left'].set_visible(False)
    return fig


if __name__ == '__main__':
    save(make)

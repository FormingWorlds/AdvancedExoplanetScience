"""A hydrogen wind carries light neon away more easily than heavy neon (after Zahnle et al. 1990)."""

from scripts.figures.common import BLUE, GREY, INK, MIST, ORANGE, PALE, arrow, plt, save, sketch

LIGHT, HEAVY = 0.12, 0.2  # radii in the sketch


def atoms(ax, x0, light, heavy, y0=0.75):
    """Draw rows of light and heavy atoms in a box."""
    spots = [(x0 + 0.35 + 0.5 * (i % 4), y0 + 0.35 + 0.5 * (i // 4)) for i in range(12)]
    kinds = 'LHLLHLLHLLHL'
    n = {'L': 0, 'H': 0}
    for (x, y), k in zip(spots, kinds, strict=True):
        n[k] += 1
        if n[k] <= (light if k == 'L' else heavy):
            r, c = (LIGHT, BLUE) if k == 'L' else (HEAVY, ORANGE)
            ax.add_patch(plt.Circle((x, y), r, fc=c, lw=0, zorder=3))


def make():
    """Return the figure."""
    fig, ax = sketch()
    for x0, title in ((0.25, 'before'), (7.55, 'after')):
        ax.add_patch(plt.Rectangle((x0, 0.65), 2.2, 1.8, fc=MIST, ec=PALE))
        ax.text(x0 + 1.1, 2.75, title, ha='center', va='center', weight='medium')
    atoms(ax, 0.25, 8, 4)
    atoms(ax, 7.55, 3, 3)
    ax.text(1.35, 0.32, 'early neon', ha='center', va='center')
    ax.text(8.65, 0.27, 'neon that stays:\nheavier on average', ha='center', va='center')
    for x in (3.45, 4.15, 4.85, 5.55, 6.25):
        arrow(ax, (x, 0.65), (x, 4.75), color=PALE, lw=2.4)
    ax.text(6.45, 4.35, 'hydrogen wind', color=GREY, va='center')
    for x, y0, y1, r, c in (
        (3.8, 0.95, 4.1, LIGHT, BLUE),
        (5.2, 0.95, 4.1, LIGHT, BLUE),
        (4.5, 0.95, 1.9, HEAVY, ORANGE),
        (5.9, 0.95, 1.9, HEAVY, ORANGE),
    ):
        ax.add_patch(plt.Circle((x, y0), r, fc=c, lw=0, zorder=3))
        arrow(ax, (x, y0 + r), (x, y1), color=c, lw=1.6)
    ax.text(3.2, 3.9, 'light neon:\neasily carried away', color=BLUE, ha='right', va='center')
    ax.text(6.45, 1.55, 'heavy\nneon', color=ORANGE, va='center')
    ax.text(5, 0.3, 'the wind drags atoms with it', color=INK, ha='center', va='center')
    return fig


if __name__ == '__main__':
    save(make)

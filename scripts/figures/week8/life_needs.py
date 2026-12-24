"""What life needs, and whether we can test it from far away today."""

from scripts.figures.common import BLUE, GREY, INK, PALE, np, plt, save, sketch, star
from scripts.figures.week8._shared import drop, verdict

BOXES = [
    ('Liquid water', 'as a solvent', 'no', 'not yet'),
    ('Energy', 'for example light', 'yes', 'yes: we know the star'),
    ('Elements', 'for example C, N, P', 'part', 'in part: gases only'),
]


def make():
    """Return the figure."""
    fig, ax = sketch()
    for i, (title, note, kind, text) in enumerate(BOXES):
        x = 1.75 + 3.25 * i
        ax.add_patch(plt.Rectangle((x - 1.5, 0.95), 3.0, 3.85, fc='none', ec=PALE, lw=0.9))
        ax.text(x, 4.4, title, ha='center', va='center', fontweight='bold', color=INK)
        ax.text(x, 1.75, note, ha='center', va='center', color=GREY)
        verdict(ax, x - 1.2, 1.28, kind, text)
    y = 3.0
    drop(ax, 1.75, y - 0.25, 0.45, BLUE)
    star(ax, 5.0, y, 0.42)
    for a in np.radians(np.arange(0, 360, 45)):
        c, s = np.cos(a), np.sin(a)
        ax.plot([5.0 + 0.55 * c, 5.0 + 0.8 * c], [y + 0.55 * s, y + 0.8 * s], color='#BC8D03', lw=1.4)
    # A small molecule: 3 atoms with their symbols
    x = 8.25
    ax.plot([x - 0.75, x, x + 0.75], [y - 0.25, y + 0.3, y - 0.25], color=GREY, lw=2.0, zorder=1)
    for dx, dy, s, c in (
        (-0.75, -0.25, 'C', '#124F54'),
        (0, 0.3, 'N', '#4E2585'),
        (0.75, -0.25, 'P', '#B74B21'),
    ):
        ax.add_patch(plt.Circle((x + dx, y + dy), 0.33, fc=c, lw=0, zorder=3))
        ax.text(
            x + dx,
            y + dy,
            s,
            ha='center',
            va='center',
            color='white',
            fontweight='bold',
            zorder=4,
            gid='on-fill',
        )
    ax.text(
        5.0, 0.5, 'Last row: can we test it on a rocky exoplanet today?', ha='center', va='center', color=GREY
    )
    return fig


if __name__ == '__main__':
    save(make)

"""The morning edge and the evening edge of a planet in front of its star."""

import matplotlib

from scripts.figures.common import (
    BLUE,
    INK,
    ORANGE,
    STAR,
    WIDE,
    arrow,
    plt,
    save,
    sketch,
)


def make():
    """Return the figure; the view is that of an observer on Earth, with north up."""
    fig, ax = sketch(WIDE, (0, 10), (0, 5))
    ax.add_patch(plt.Circle((5, 2.5), 4.6, fc=STAR, lw=0, alpha=0.45, zorder=0))
    x, y, r = 5, 2.5, 1.15
    for start, c in ((90, ORANGE), (-90, BLUE)):
        ax.add_patch(
            matplotlib.patches.Wedge(
                (x, y), r + 0.24, start, start + 180, fc=c, lw=0, zorder=2
            )
        )
    ax.add_patch(plt.Circle((x, y), r, fc=INK, lw=0, zorder=3))
    ax.annotate(
        "",
        (x + 0.95, y),
        (x - 0.95, y),
        arrowprops=dict(
            arrowstyle="simple,head_width=0.9,head_length=0.7,tail_width=0.3",
            color="white",
            lw=0,
        ),
        zorder=5,
    )
    ax.text(
        x,
        y + 0.42,
        "jet",
        color="white",
        ha="center",
        va="center",
        zorder=6,
        gid="on-fill",
    )
    ax.text(
        x,
        y - 0.5,
        "night side",
        color="white",
        ha="center",
        va="center",
        zorder=6,
        gid="on-fill",
    )
    ax.text(
        3.35,
        2.95,
        "Evening edge",
        color=INK,
        ha="right",
        va="center",
        fontweight="bold",
    )
    ax.text(3.35, 2.3, "air from the\nhot day side", ha="right", va="center")
    ax.text(
        6.65, 2.95, "Morning edge", color=INK, ha="left", va="center", fontweight="bold"
    )
    ax.text(6.65, 2.3, "air from the\ncold night side", ha="left", va="center")
    arrow(ax, (3.9, 0.62), (6.1, 0.62), INK, lw=1.2)
    ax.text(5, 0.3, "motion of the planet", ha="center", va="center")
    ax.text(5, 4.62, "star", ha="center", va="center")
    return fig


if __name__ == "__main__":
    save(make)

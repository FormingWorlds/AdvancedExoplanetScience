"""Hot gas on a planet with locked rotation, for 3 ratios of cooling time and wind time."""

import matplotlib

from scripts.figures.common import GREY, INK, WIDE, arrow, np, plt, save
from scripts.figures.week7._shared import ring

HOT = matplotlib.colormaps["cmc.lajolla"]


def make():
    """Return the figure; the view is from above the north pole and the star is on the left."""
    fig = plt.figure(figsize=WIDE, layout="none")
    for i, (x, title, note) in enumerate(
        (
            (0.02, "Cooling is much faster", "hot spot stays,\ncold night side"),
            (1.5, "Both times are similar", "hot spot moves\nto the east"),
            (40, "Wind is much faster", "almost the same\ntemperature everywhere"),
        )
    ):
        ax = fig.add_axes([0.012 + 0.31 * i, 0.0, 0.31, 1])
        ax.set(xlim=(-2.0, 1.55), ylim=(-2.55, 3.2), aspect="equal")
        ax.axis("off")
        lon, t = ring(x)
        # Longitude counts from the point below the star to the east, against the clock
        angle = np.pi + np.append(lon, 2 * np.pi)
        r = np.linspace(0.62, 1, 40)  # only a ring, because it shows the equator
        a, rr = np.meshgrid(angle, r)
        c = np.tile(np.append(t, t[0]), (40, 1))
        im = ax.pcolormesh(
            rr * np.cos(a),
            rr * np.sin(a),
            c,
            cmap=HOT,
            vmin=0,
            vmax=1,
            shading="gouraud",
        )
        for edge in (0.62, 1):
            ax.add_patch(plt.Circle((0, 0), edge, fc="none", ec=GREY, lw=0.5))
        ax.plot(0, 0, "o", ms=2.5, color=INK)
        ax.text(0, -0.24, "pole", ha="center", va="center")
        for y in (-0.5, 0, 0.5):
            arrow(ax, (-1.98, y), (-1.3, y), "#BC8D03")
        # Wind to the east
        q = np.radians(np.linspace(215, 300, 40))
        ax.plot(1.22 * np.cos(q), 1.22 * np.sin(q), color=INK, lw=1)
        arrow(
            ax,
            (1.22 * np.cos(q[-2]), 1.22 * np.sin(q[-2])),
            (1.22 * np.cos(q[-1] + 0.12), 1.22 * np.sin(q[-1] + 0.12)),
        )
        if i == 0:
            ax.text(-0.05, -1.5, "wind to the east", ha="center", va="center")
        ax.text(-0.2, 2.35, title, ha="center", va="center", fontweight="bold")
        ax.text(-0.2, 1.65, note, ha="center", va="center")
    cx = fig.add_axes([0.952, 0.3, 0.014, 0.3])
    bar = fig.colorbar(im, cax=cx, ticks=[])
    bar.outline.set_visible(False)
    fig.text(0.959, 0.65, "hot", ha="center", va="center")
    fig.text(0.959, 0.25, "cold", ha="center", va="center")
    return fig


if __name__ == "__main__":
    save(make)

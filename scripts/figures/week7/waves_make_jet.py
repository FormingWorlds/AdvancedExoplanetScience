"""Tilted waves bring momentum to the equator, and a jet to the east forms."""

import matplotlib

from scripts.figures.common import BLUE, GREY, INK, VIOLET, WIDE, arrow, np, plt, save


def make():
    """Return the figure, a sketch after Fig. 1 of Showman & Polvani 2011."""
    fig, ax = plt.subplots(figsize=WIDE)
    lon, lat = np.meshgrid(np.linspace(-180, 180, 361), np.linspace(-90, 90, 181))
    sun = np.clip(np.cos(np.radians(lon)) * np.cos(np.radians(lat)), 0, None)
    fade = matplotlib.colors.LinearSegmentedColormap.from_list(
        "sun", ["#FFFFFF", "#F6D27A"]
    )
    ax.imshow(
        sun,
        extent=(-180, 180, -90, 90),
        origin="lower",
        cmap=fade,
        vmin=0,
        vmax=1,
        aspect="auto",
    )
    ax.text(0, 77, "heated side", ha="center", va="center")
    # 1 crest and 1 trough around the planet; the trough continues at the left edge.
    # Long axis from northwest to southeast in the north, and the mirror image in the south.
    for x, name in ((-25, "crest"), (155, "trough"), (-205, "")):
        for s in (1, -1):
            e = matplotlib.patches.Ellipse(
                (x, s * 41),
                128,
                36,
                angle=-s * 15,
                fc="white" if name == "crest" else "#E9E3F2",
                ec=VIOLET,
                lw=1.4,
            )
            ax.add_patch(e)
            ax.text(min(x, 140), s * 41, name, color=VIOLET, ha="center", va="center")
    for x in (-122, 48):
        for s in (1, -1):
            arrow(ax, (x, s * 60), (x + 30, s * 13), BLUE, lw=1.4, ls="--")
    ax.text(88, 77, "eastward momentum", color=BLUE, ha="center", va="center")
    ax.annotate(
        "",
        (172, 0),
        (-172, 0),
        arrowprops=dict(
            arrowstyle="simple,head_width=1.5,head_length=1.3,tail_width=0.55",
            color=INK,
            lw=0,
        ),
    )
    ax.text(118, -12, "jet to the east", ha="center", va="center", fontweight="bold")
    ax.set(
        xlim=(-180, 180),
        ylim=(-90, 90),
        xlabel="Longitude (degrees), east to the right",
        ylabel="Latitude (degrees)",
    )
    ax.set_xticks([-180, -90, 0, 90, 180], ["−180", "−90", "0", "90", "180"])
    ax.set_yticks([-90, -45, 0, 45, 90], ["−90", "−45", "0", "45", "90"])
    ax.tick_params(which="minor", length=0)
    ax.spines[["left", "bottom"]].set_color(GREY)
    return fig


if __name__ == "__main__":
    save(make)

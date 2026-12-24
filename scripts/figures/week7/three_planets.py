"""3 planets with no air, medium air and thick air, and their phase curves."""

import matplotlib

from scripts.figures.common import BLUE, GREY, INK, WIDE, arrow, np, plt, save
from scripts.figures.week7._shared import heat, phase_light

HOT = matplotlib.colormaps["cmc.lajolla"]


def globe(ax, h):
    """Draw a planet seen from the side; the star is on the left."""
    g = np.linspace(-1, 1, 301)
    x, y = np.meshgrid(g, g)
    t = heat(-x, h) ** 0.25
    im = ax.imshow(t, extent=(-1, 1, -1, 1), cmap=HOT, vmin=0, vmax=1, origin="lower")
    im.set_clip_path(plt.Circle((0, 0), 1, transform=ax.transData))
    return im


def make():
    """Return the figure."""
    fig = plt.figure(figsize=(WIDE[0], 3.1), layout="none")
    p = np.linspace(0, 1, 801)
    for i, (h, name) in enumerate(
        ((0, "No air"), (0.5, "Medium air"), (0.95, "Thick air"))
    ):
        x0 = 0.09 + 0.285 * i
        ax = fig.add_axes([x0, 0.5, 0.25, 0.4])
        ax.set(xlim=(-1.9, 1.25), ylim=(-1.1, 1.1), aspect="equal")
        ax.axis("off")
        im = globe(ax, h)
        ax.add_patch(plt.Circle((0, 0), 1, fc="none", ec=GREY, lw=0.5))
        for y in (-0.5, 0, 0.5):
            arrow(ax, (-1.85, y), (-1.15, y), "#BC8D03")
        fig.text(x0 + 0.151, 0.945, name, ha="center", va="center", fontweight="bold")
        bx = fig.add_axes([x0, 0.16, 0.25, 0.29])
        eclipse = np.abs(p - 0.5) < 0.03
        bx.plot(p, np.where(eclipse, 0, phase_light(p, h)), color=BLUE)
        bx.set(xlim=(0, 1), ylim=(-0.04, 0.72), yticks=[])
        bx.set_xticks([0, 0.5, 1], ["0", "0.5", "1"])
        if i == 0:
            bx.set_ylabel("Planet light")
        if i == 1:
            bx.set_xlabel("Orbital phase")
    cx = fig.add_axes([0.945, 0.54, 0.014, 0.32])
    bar = fig.colorbar(im, cax=cx, ticks=[])
    bar.outline.set_visible(False)
    fig.text(0.952, 0.9, "hot", ha="center", va="center", color=INK)
    fig.text(0.952, 0.5, "cold", ha="center", va="center", color=INK)
    return fig


if __name__ == "__main__":
    save(make)

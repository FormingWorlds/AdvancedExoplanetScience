"""A planet at 4 positions of its orbit, and the light of star and planet together."""

from scripts.figures.common import (
    BLUE,
    GREY,
    INK,
    ORANGE,
    PALE,
    WIDE,
    arrow,
    ball,
    np,
    plt,
    save,
    star,
)
from scripts.figures.week7._shared import phase_light


def make():
    """Return the figure; the depths of transit and eclipse are not to scale."""
    fig = plt.figure(figsize=WIDE, layout="none")
    ax = fig.add_axes([0.0, 0.0, 0.44, 1])
    ax.set(xlim=(-2.6, 2.6), ylim=(-3.05, 2.86), aspect="equal")
    ax.axis("off")
    r = 1.6
    ax.add_patch(plt.Circle((0, 0), r, fc="none", ec=PALE, lw=0.9))
    star(ax, 0, 0, 0.5)
    for angle, n, name, dx, dy, ha in (
        (270, "1", "transit", 0.42, -0.1, "left"),
        (0, "2", "", 0.42, 0, "left"),
        (90, "3", "eclipse", 0, 0.5, "center"),
        (180, "4", "", -0.42, 0, "right"),
    ):
        x, y = r * np.cos(np.radians(angle)), r * np.sin(np.radians(angle))
        ball(ax, x, y, 0.27, ORANGE, light=angle + 180)
        ax.text(
            x + dx, y + dy, f"{n} {name}".strip(), ha=ha, va="center", fontweight="bold"
        )
    arrow(ax, (1.98, -1.02), (2.2, -0.42), GREY)
    arrow(ax, (0, -2.02), (0, -2.55), INK)
    ax.text(0, -2.78, "to us", ha="center", va="center")

    bx = fig.add_axes([0.52, 0.17, 0.45, 0.66])
    p = np.linspace(-0.06, 1.06, 2400)
    light = phase_light(p, 0.25)
    light = np.where(np.abs(p - 0.5) < 0.035, 0, light)
    light = np.where(np.abs(p - np.round(p)) < 0.035, -0.62, light)
    bx.plot(p, light, color=BLUE)
    bx.axhline(0, color=GREY, lw=0.6, ls=(0, (4, 3)), zorder=0)
    bx.text(0.075, -0.09, "light of the star alone", color=GREY, ha="left", va="center")
    for x, n in ((0, "1"), (0.25, "2"), (0.5, "3"), (0.75, "4")):
        y = {"1": -0.62, "3": 0.0}.get(n, phase_light(x, 0.25))
        bx.plot(x, y, "o", ms=4, color=INK, zorder=5)
        bx.text(
            x + (0.05 if n == "1" else 0),
            y + (0 if n == "1" else 0.09),
            n,
            fontweight="bold",
            ha="center",
            va="center",
        )
    # The face that we see: bright right half, full disk, bright left half
    for x, light_angle in ((0.25, 180), (0.42, None), (0.75, 0)):
        inset = bx.inset_axes([(x + 0.06) / 1.12 - 0.06, 1.0, 0.12, 0.17])
        inset.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1), aspect="equal")
        inset.axis("off")
        ball(inset, 0, 0, 1, ORANGE, light=light_angle)
    bx.set(xlim=(-0.06, 1.06), ylim=(-0.72, 0.68), yticks=[])
    bx.set(xlabel="Orbital phase", ylabel="Light of star and planet")
    bx.set_xticks([0, 0.25, 0.5, 0.75, 1], ["0", "0.25", "0.5", "0.75", "1"])
    return fig


if __name__ == "__main__":
    save(make)

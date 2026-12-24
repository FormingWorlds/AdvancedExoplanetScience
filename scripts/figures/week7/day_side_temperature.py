"""Day side temperature of 5 rocky planets against the energy that they receive."""

from scripts.figures.common import BLUE, GREY, INK, ORANGE, TEAL, np, plt, save
from scripts.figures.week7._shared import DAY_SIDES, day_temperature


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=(4.4, 2.86))
    s = np.logspace(-0.6, 4.2, 200)
    ax.plot(s, day_temperature(s, 2 / 3), color=INK)
    ax.plot(s, day_temperature(s, 1 / 4), color=GREY, ls=(0, (4, 3)))
    ax.text(420, 2080, "dark rock,\nno air", color=INK, ha="right", va="center")
    ax.text(
        300, 850, "dark planet,\nheat spread evenly", color=GREY, ha="left", va="center"
    )
    place = {
        "TRAPPIST-1 c": (6, -9, "left"),
        "TRAPPIST-1 b": (-5, 9, "right"),
        "LHS 3844 b": (-7, 6, "right"),
        "55 Cancri e": (3, -13, "left"),
        "TOI-561 b": (7, 3, "left"),
    }
    for name, (x, t, up, down) in DAY_SIDES.items():
        c, m = (
            (BLUE, "o")
            if x > 1000
            else (TEAL, "D")
            if name.endswith("c")
            else (ORANGE, "s")
        )
        ax.errorbar(
            x, t, yerr=[[down], [up]], fmt=m, ms=4.5, color=c, elinewidth=1.1, zorder=5
        )
        dx, dy, ha = place[name]
        ax.annotate(
            name,
            (x, t),
            (dx, dy),
            textcoords="offset points",
            color=c,
            ha=ha,
            va="center",
        )
    ax.set(xscale="log", xlim=(0.25, 60000), ylim=(0, 3100))
    ax.set_xticks([1, 10, 100, 1000, 10000], ["1", "10", "100", "1000", "10 000"])
    ax.set(xlabel="Received energy (Earth = 1)", ylabel="Day side temperature (K)")
    return fig


if __name__ == "__main__":
    save(make)

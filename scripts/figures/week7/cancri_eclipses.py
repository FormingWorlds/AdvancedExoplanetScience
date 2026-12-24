"""Eclipse depths of 55 Cancri e in 5 visits of JWST."""

from scripts.figures.common import BLUE, GREY, ORANGE, SIDE, plt, save

# Patel et al. 2024, Table 1, column 'Occultation depth at 4.5 um (ppm)': value, upper, lower error
VISITS = (
    ("18 Nov\n2022", 7.0, 8.8, 8.8),
    ("20 Nov\n2022", 65.2, 22.3, 42.2),
    ("23 Nov\n2022", 101.4, 17.1, 32.4),
    ("24 Nov\n2022", 119.2, 34.0, 19.0),
    ("24 Apr\n2023", 95.4, 13.5, 16.8),
)


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=SIDE)
    for i, (_, d, up, down) in enumerate(VISITS):
        c = ORANGE if i == 0 else BLUE
        ax.errorbar(i, d, yerr=[[down], [up]], fmt="o", ms=5, color=c, elinewidth=1.2)
        ax.text(i + 0.14, d, f"{d:.0f}", color=c, ha="left", va="center")
    ax.axhline(0, color=GREY, lw=0.6, ls=(0, (4, 3)), zorder=0)
    ax.set(xlim=(-0.5, 4.6), ylim=(-12, 165), ylabel="Eclipse depth (ppm)")
    ax.set_xticks(range(5), [v[0] for v in VISITS])
    ax.tick_params(axis="x", which="minor", length=0)
    return fig


if __name__ == "__main__":
    save(make)

"""A phase curve with the 4 quantities that we read from it."""

from scripts.figures.common import BLUE, GREY, INK, ORANGE, np, plt, save


def make():
    """Return the figure; the curve is a cosine with a peak at phase 0.41."""
    fig, ax = plt.subplots(figsize=(4.4, 2.86))
    peak, mean, half = 0.41, 0.6, 0.3
    p = np.linspace(0, 1.06, 2121)
    y = mean + half * np.cos(2 * np.pi * (p - peak))
    seen = np.where(np.abs(p - 0.5) < 0.03, 0, y)
    ax.plot(p, seen, color=BLUE, zorder=3)
    ax.axhline(0, color=GREY, lw=0.6, ls=(0, (4, 3)), zorder=0)
    top, low = mean + half, mean - half

    def both(a, b, c):
        ax.annotate(
            "",
            b,
            a,
            arrowprops=dict(
                arrowstyle="<|-|>",
                color=c,
                lw=1,
                shrinkA=0,
                shrinkB=0,
                mutation_scale=7,
            ),
        )

    day = mean + half * np.cos(2 * np.pi * (0.5 - peak))
    both((0.45, 0.01), (0.45, day), ORANGE)
    ax.text(
        0.43, 0.145, "eclipse depth:\nday side", color=ORANGE, ha="right", va="center"
    )
    # The night side faces us at phase 1, a little after the minimum
    night = mean + half * np.cos(2 * np.pi * (1 - peak))
    both((1, 0.01), (1, night - 0.015), INK)
    ax.text(0.98, 0.13, "night side", ha="right", va="center")
    ax.plot([0, peak + 0.53], [low, low], color=GREY, lw=0.6)
    both((0.2, low + 0.01), (0.2, top - 0.01), "#4E2585")
    ax.plot([0.17, peak], [top, top], color=GREY, lw=0.6)
    ax.text(0.18, 0.79, "amplitude", color="#4E2585", ha="right", va="center")
    ax.plot([peak, peak], [top, 1.09], color=GREY, lw=0.6)
    ax.plot([0.5, 0.5], [0.86, 1.09], color=GREY, lw=0.6)
    both((peak, 1.05), (0.5, 1.05), "#741721")
    ax.text(0.52, 1.05, "shift of the peak", color="#741721", ha="left", va="center")
    ax.set(xlim=(0, 1.06), ylim=(-0.05, 1.13), yticks=[0])
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1], ["0", "0.25", "0.5", "0.75", "1"])
    ax.set(xlabel="Orbital phase", ylabel="Light of the planet")
    return fig


if __name__ == "__main__":
    save(make)

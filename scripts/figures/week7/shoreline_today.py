"""The cosmic shoreline with the solar system and the 5 rocky planets of the chapter."""

from scripts.figures.common import (
    BLUE,
    GREY,
    INK,
    ORANGE,
    TEAL,
    archive,
    np,
    plt,
    save,
    solar_system,
)

# Line I = (v / V1)^4 through the middle of the shoreline in Fig. 1 of Zahnle & Catling 2017,
# read from the vector path of the figure. V1 in km/s for the energy that Earth receives.
V1 = 5.6
EARTH_V = 11.19  # km/s, NASA Earth Fact Sheet
# Escape velocity (km/s) and received energy (Earth = 1): NASA Moon Fact Sheet; Fig. 1 of the paper
MOONS = {"Moon": (2.38, 1.0), "Titan": (2.64, 0.011)}
STATE = {
    "LHS 3844 b": 0,
    "TRAPPIST-1 b": 0,
    "TRAPPIST-1 c": 1,
    "55 Cnc e": 2,
    "TOI-561 b": 2,
}
STYLE = (
    ("s", ORANGE, "white", "probably no thick air"),
    ("D", TEAL, "white", "unclear"),
    ("o", BLUE, BLUE, "evidence for air"),
)


def make():
    """Return the figure."""
    a, s = archive(), solar_system()
    fig, ax = plt.subplots(figsize=(4.6, 3.05))
    v = np.array([1, 100])
    ax.plot(v, (v / V1) ** 4, color=GREY, lw=1.2, ls=(0, (4, 3)), zorder=1)
    ax.fill_between(v, 1e-3, (v / V1) ** 4, color=BLUE, alpha=0.08, lw=0, zorder=0)
    world = {
        n: (EARTH_V * np.sqrt(p["m"] / p["r"]), p["a_au"] ** -2) for n, p in s.items()
    } | MOONS
    place = {
        "Mercury": (-5, 0, "right"),
        "Moon": (-5, 0, "right"),
        "Mars": (4, -5, "left"),
        "Venus": (-1, -35, "center"),
        "Earth": (6, -4, "left"),
        "Titan": (5, 0, "left"),
        "Jupiter": (0, 8, "center"),
        "Saturn": (0, 8, "center"),
    }
    for n, (dx, dy, ha) in place.items():
        x, y = world[n]
        air = n not in ("Mercury", "Moon")
        ax.plot(
            x, y, "o", ms=4, mec=INK, mfc=INK if air else "white", mew=0.8, zorder=4
        )
        ax.annotate(
            n,
            (x, y),
            (dx, dy),
            textcoords="offset points",
            fontsize=7.5,
            ha=ha,
            va="center",
            # The dot of Venus lies between others, so a thin line joins it to its name
            arrowprops=dict(arrowstyle="-", color=INK, lw=0.5, shrinkA=0, shrinkB=2)
            if n == "Venus"
            else None,
        )
    near = {
        "LHS 3844 b": (-7, 2, "right"),
        "TRAPPIST-1 b": (7, 4, "left"),
        "TRAPPIST-1 c": (7, 0, "left"),
        "55 Cnc e": (-6, -7, "right"),
        "TOI-561 b": (-7, 2, "right"),
    }
    names = list(a["pl_name"])
    for n, k in STATE.items():
        i = names.index(n)
        x, y = EARTH_V * np.sqrt(a["pl_bmasse"][i] / a["pl_rade"][i]), a["pl_insol"][i]
        m, c, face, _ = STYLE[k]
        ax.plot(x, y, m, ms=5.5, mec=c, mfc=face, mew=1.2, zorder=5)
        dx, dy, ha = near[n]
        label = n.replace("Cnc", "Cancri")
        ax.annotate(
            label,
            (x, y),
            (dx, dy),
            textcoords="offset points",
            color=c,
            ha=ha,
            va="center",
        )
    for m, c, face, text in STYLE:
        ax.plot([], [], m, ms=5.5, mec=c, mfc=face, mew=1.2, label=text)
    ax.plot([], [], "o", ms=4, mec=INK, mfc=INK, mew=0.8, label="solar system, air")
    ax.plot(
        [], [], "o", ms=4, mec=INK, mfc="white", mew=0.8, label="solar system, no air"
    )
    ax.legend(loc="upper left", bbox_to_anchor=(1.0, 1.0), handletextpad=0.3)
    ax.set(xscale="log", yscale="log", xlim=(1, 100), ylim=(3e-3, 2e4))
    ax.set_xticks([1, 3, 10, 30, 100], ["1", "3", "10", "30", "100"])
    ax.set_yticks([0.01, 1, 100, 10000], ["0.01", "1", "100", "10 000"])
    ax.minorticks_off()
    ax.set(xlabel="Escape velocity (km/s)", ylabel="Received energy (Earth = 1)")
    return fig


if __name__ == "__main__":
    save(make)

"""A core that meets planetesimals, and a core that captures pebbles from the gas."""

from scripts.figures.common import BLUE, GREY, ORANGE, TEAL, np, plt, save, sketch

GM, CORE = 0.42, 0.16  # strength of the gravity and radius of the core, in units of the sketch
FAST = 1.8  # speed of the planetesimals; scattering keeps them faster than the gas


def path(b, stop, dt=0.004):
    """Return the path of a body that starts at height b, and whether it hits the core.

    ``stop`` is the time in which the gas slows the body; None means no gas drag.
    """
    p, v, out = np.array([-2.0, b]), np.array([1.0 if stop else FAST, 0.0]), []
    for _ in range(1400):
        r = np.hypot(*p)
        acc = -GM * p / r**3
        if stop:
            acc = acc - (v - np.array([1.0, 0.0])) / stop
        v = v + acc * dt
        p = p + v * dt
        out.append(p.copy())
        if r < CORE:
            return np.array(out), True
        if abs(p[0]) > 2.0 or abs(p[1]) > 1.5:
            break
    return np.array(out), False


def make():
    """Return the figure."""
    fig, ax = sketch()
    for x0, stop, color, lw in ((2.5, None, BLUE, 0.9), (7.5, 0.5, ORANGE, 0.9)):
        heights = np.linspace(-1.12, 1.12, 5) + 0.12 if stop is None else np.linspace(-1.2, 1.2, 17)
        for b in heights:
            xy, hit = path(b, stop)
            ax.plot(x0 + xy[:, 0], 2.55 + xy[:, 1], color=color if hit else GREY, lw=lw, alpha=0.9)
            if stop is None:
                ax.add_patch(plt.Circle((x0 - 2.05, 2.55 + b), 0.11, fc=BLUE, lw=0, zorder=4))
            else:
                ax.plot(x0 - 2.05, 2.55 + b, 'o', color=ORANGE, ms=1.8)
        ax.add_patch(plt.Circle((x0, 2.55), CORE * 1.15, fc=TEAL, lw=0, zorder=5))
    ax.text(2.5, 4.6, 'Planetesimals', color=BLUE, ha='center', va='center', fontweight='bold')
    ax.text(7.5, 4.6, 'Pebbles in gas', color=ORANGE, ha='center', va='center', fontweight='bold')
    ax.text(2.5, 0.55, 'large and few:\nmost of them fly past', ha='center', va='center')
    ax.text(
        7.5,
        0.55,
        'small and many: the gas slows them,\nand they fall onto the core',
        ha='center',
        va='center',
    )
    ax.plot([5, 5], [0.4, 4.7], color=GREY, lw=0.6)
    return fig


if __name__ == '__main__':
    save(make)

"""Speeds of hydrogen and oxygen atoms at 1000 K, and the escape velocity at the exobase of Earth."""

from scripts.figures.common import BLUE, INK, MEARTH, ORANGE, SIDE, np, plt, save
from scripts.figures.week4._shared import R_EXO, escape_velocity, thermal_speed


def maxwell(v, vp):
    """Return the fraction of particles per km/s for the most probable speed ``vp``."""
    return 4 / np.sqrt(np.pi) * v**2 / vp**3 * np.exp(-((v / vp) ** 2))


def make():
    """Return the figure."""
    v = np.linspace(0, 14, 1200)
    vh, vo = thermal_speed('H'), thermal_speed('O')
    ve = escape_velocity(MEARTH, R_EXO)
    fig, ax = plt.subplots(figsize=SIDE)
    ax.plot(v, maxwell(v, vo), color=ORANGE)
    ax.plot(v, maxwell(v, vh), color=BLUE)
    ax.plot([ve, ve], [0, 0.27], color=INK, lw=0.9, ls=(0, (4, 3)))
    ax.text(1.75, 0.62, 'oxygen', color=ORANGE)
    ax.text(4.6, 0.225, 'hydrogen', color=BLUE)
    ax.text(ve - 0.25, 0.2, 'escape\nvelocity', ha='right', va='center')
    ax.set(
        xlim=(0, 14),
        ylim=(0, 0.9),
        xlabel='Speed (km/s)',
        ylabel='Fraction per km/s',
        yticks=[0, 0.2, 0.4, 0.6, 0.8],
    )
    zoom = ax.inset_axes([0.55, 0.5, 0.45, 0.42])
    zoom.plot(v, maxwell(v, vh) * 1e3, color=BLUE)
    tail = v >= ve
    zoom.fill_between(v[tail], maxwell(v[tail], vh) * 1e3, color=BLUE, alpha=0.35, lw=0)
    zoom.axvline(ve, color=INK, lw=0.9, ls=(0, (4, 3)))
    zoom.set(xlim=(9.5, 14), ylim=(0, 10), xticks=[10, 12, 14])
    zoom.set_yticks([0, 5, 10], ['0', '0.005', '0.01'])
    zoom.text(11.2, 6.6, 'fast tail,\nenlarged', color=BLUE, va='center')
    return fig


if __name__ == '__main__':
    save(make)

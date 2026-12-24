"""A star with cool spots changes the transit depth of a planet without an atmosphere."""

from scripts.figures.common import GREY, INK, ORANGE, REARTH, RSUN, STAR, WIDE, np, plt, save, star
from scripts.figures.week2._shared import K_B

# GJ 486 b: radii from the NASA Exoplanet Archive; spots from the model of Moran et al. 2023, Fig. 4
RADIUS, RSTAR = 1.289 * REARTH, 0.3243 * RSUN
SPOTS, T_SPOT, T_STAR = 0.11, 2700.0, 3343.0


def apparent_depth(wl):
    """Return the depth in parts per million that we would measure, and the true depth.

    Notes
    -----
    The factor is 1 / (1 - f (1 - B_spot / B_star)) (Rackham et al. 2018), here with
    black bodies in place of real spectra of stars.
    """
    c2 = 6.62607015e-34 * 2.99792458e8 / K_B * 1e6  # micrometres times K
    ratio = np.expm1(c2 / (wl * T_STAR)) / np.expm1(c2 / (wl * T_SPOT))
    true = 1e6 * (RADIUS / RSTAR) ** 2
    return true / (1 - SPOTS * (1 - ratio)), true


def make():
    """Return the figure."""
    fig, (ax, bx) = plt.subplots(1, 2, figsize=WIDE, width_ratios=[1, 1.45])
    ax.set(xlim=(-1.25, 1.25), ylim=(-1.25, 1.35), aspect='equal')
    ax.axis('off')
    star(ax, 0, 0, 1, color='#E8895A')
    for x, y, w, h in ((-0.35, 0.55, 0.42, 0.22), (0.45, 0.62, 0.3, 0.16), (0.35, -0.62, 0.46, 0.2)):
        spot = plt.matplotlib.patches.Ellipse((x, y), w, h, fc='#6E2A12', lw=0, zorder=5)
        ax.add_patch(spot)
    ax.axhspan(-0.13, 0.13, xmin=0, xmax=1, color=STAR, alpha=0.55, lw=0, zorder=4)
    ax.add_patch(plt.Circle((-0.15, 0), 0.13, fc=INK, lw=0, zorder=6))
    ax.text(0, 1.22, 'cool spots on the star', ha='center', va='center')
    ax.text(0, -1.17, 'pale: path of the planet', ha='center', va='center')
    wl = np.linspace(0.5, 5.3, 200)
    seen, true = apparent_depth(wl)
    bx.plot(wl, seen, color=ORANGE)
    bx.axhline(true, color=GREY, lw=0.9, ls=(0, (4, 3)))
    bx.set(xlim=(0.5, 5.3), ylim=(1300, 1470), xlabel='Wavelength (µm)')
    bx.set_ylabel('Transit depth (parts per million)')
    bx.text(1.55, 1425, 'star with spots', color=ORANGE, va='center')
    bx.text(5.25, 1314, 'star without spots', color=GREY, ha='right', va='center')
    return fig


if __name__ == '__main__':
    save(make)

"""Heat flux of a convecting layer relative to conduction, against the Rayleigh number."""

from scripts.figures.common import BLUE, GREY, ORANGE, SIDE, np, plt, save

RA_C = 1000.0
# Mantle of Earth: density, gravity, expansion, temperature difference, depth, diffusivity, viscosity
EARTH = (4000.0, 10.0, 3e-5, 2500.0, 2.9e6, 1e-6, 1e22)


def rayleigh(rho, g, alpha, dt, d, kappa, eta):
    """Return the Rayleigh number."""
    return rho * g * alpha * dt * d**3 / (kappa * eta)


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=SIDE)
    ra = np.logspace(1, 9, 300)
    ax.plot(ra, np.maximum(1, (ra / RA_C) ** (1 / 3)), color=BLUE)
    e = rayleigh(*EARTH)
    f = (e / RA_C) ** (1 / 3)
    ax.plot(e, f, 'o', ms=6, color=ORANGE)
    ax.text(e / 2.2, f * 1.28, f'mantle of Earth:\n{f:.0f} times', color=ORANGE, ha='right', va='center')
    ax.plot([RA_C, RA_C], [0.6, 1], color=GREY, ls=(0, (4, 3)), lw=0.8)
    ax.text(100, 1.5, 'conduction', ha='center', va='center')
    ax.text(3e6, 2.2, 'convection', ha='center', va='center')
    ax.set(xscale='log', yscale='log', xlim=(10, 1e9), ylim=(0.6, 150))
    ax.set(xlabel='Rayleigh number', ylabel='Heat flux (conduction = 1)')
    ax.set_xticks([10, 1e3, 1e5, 1e7, 1e9])
    ax.set_yticks([1, 10, 100], ['1', '10', '100'])
    ax.xaxis.set_minor_locator(plt.NullLocator())
    return fig


if __name__ == '__main__':
    save(make)

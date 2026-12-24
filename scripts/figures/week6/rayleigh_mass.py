"""Rayleigh number against planet mass, with and without the effect of pressure (sketch)."""

from scripts.figures.common import BLUE, GREY, ORANGE, SIDE, np, plt, save


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=SIDE)
    m = np.linspace(1, 8, 200)
    top = m**1.54  # Korenaga (2010), Eq. 10, for constant viscosity and temperature
    # Noack & Breuer (2014), Section 4: a stiff layer in half of the mantle divides Ra by 8.
    # The factor belongs to no mass there. This sketch lets it grow to 8 at 8 Earth masses.
    low = top / m
    ax.fill_between(m, low, top, color=BLUE, alpha=0.14, lw=0)
    ax.plot(m, top, color=BLUE)
    ax.plot(m, low, color=ORANGE, ls='--')
    ax.plot(5, 5**1.54, 'o', color=BLUE, ms=5)
    ax.text(4.75, 14.2, '12 times', color=BLUE, ha='right', va='center')
    ax.text(5.5, 21.5, 'constant viscosity', color=BLUE, ha='right', va='center')
    ax.text(6.0, 7.2, 'pressure makes\nrock stiffer', color=ORANGE, ha='center', va='center')
    ax.plot([1, 8], [1, 1], color=GREY, lw=0.7, ls=(0, (4, 3)))
    ax.set(xlim=(1, 8), ylim=(0, 25), xlabel='Mass (Earth masses)', ylabel='Rayleigh number (Earth = 1)')
    ax.set_xticks(range(1, 9))
    ax.minorticks_off()
    return fig


if __name__ == '__main__':
    save(make)

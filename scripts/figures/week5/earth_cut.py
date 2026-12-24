"""The layers of the Earth to scale, with a zoom on the crust and the atmosphere."""

from matplotlib.patches import Wedge

from scripts.figures.common import GREY, INK, PALE, np, plt, save, sketch
from scripts.figures.week5._shared import IRON, ROCK, fade, note

# Radius of the core and of the base of the crust, and mean radius, in km:
# Preliminary Reference Earth Model, Dziewonski & Anderson 1981, Table I
CORE, MOHO, SURFACE = 3480.0, 6346.6, 6371.0
GROUND, LAPSE = 288.0, 6.5  # K at the ground (NASA Planetary Fact Sheet) and K per km up to 11 km


def pressure(z):
    """Return the pressure of the air at a height in km, relative to the ground.

    The air becomes colder by 6.5 K per km up to 11 km and has one temperature above (216.5 K,
    scale height 6.34 km). The value 0.25 is reached at 10.3 km, so 3/4 of the air lie below.
    """
    low = (1 - LAPSE * np.minimum(z, 11) / GROUND) ** 5.256
    return low * np.exp(-np.maximum(np.asarray(z) - 11, 0) / 6.34)


def density(z):
    """Return the density of the air at a height in km, relative to the ground."""
    return pressure(z) / (1 - LAPSE * np.minimum(z, 11) / GROUND)


def make():
    """Return the figure."""
    fig, ax = sketch()
    x0, y0, k = 0.45, 0.62, 4.0 / SURFACE
    for r, c in ((SURFACE, ROCK), (CORE, IRON)):
        ax.add_patch(Wedge((x0, y0), r * k, 0, 90, fc=c, lw=0))
    note(ax, 1.25, 1.55, 'Core\niron', color='white', gid='on-fill')
    note(ax, 2.35, 2.95, 'Mantle\nsilicate rock', color='white', gid='on-fill')
    for r in (0, CORE, SURFACE):
        ax.plot([x0 + r * k] * 2, [y0 - 0.02, y0 - 0.12], color=INK, lw=0.7)
        note(ax, x0 + r * k + (0.05 if r == 0 else 0), y0 - 0.3, f'{r:,.0f}' + (' km' if r else ''))
    # Zoom: 100 km of height at the surface
    a = np.radians(33)
    px, py = x0 + SURFACE * k * np.cos(a), y0 + SURFACE * k * np.sin(a)
    ax.add_patch(plt.Rectangle((px - 0.07, py - 0.07), 0.14, 0.14, fc='none', ec=INK, lw=0.8, zorder=5))
    left, right, low, high = 5.55, 7.6, 0.62, 4.62
    q = (high - low) / 100.0  # sketch units per km; the zoom shows from -50 to +50 km
    zero = low + 50 * q
    for (xa, ya), (xb, yb) in (
        ((px + 0.07, py + 0.07), (left, high)),
        ((px + 0.07, py - 0.07), (left, low)),
    ):
        ax.plot([xa, xb], [ya, yb], color=PALE, lw=0.8, zorder=0)
    crust = (SURFACE - MOHO) * q
    ax.add_patch(plt.Rectangle((left, low), right - left, zero - low - crust, fc=ROCK, lw=0))
    ax.add_patch(plt.Rectangle((left, zero - crust), right - left, crust, fc='#C9A98F', lw=0))
    h = np.linspace(0, 50, 60)
    rgb = plt.matplotlib.colors.to_rgb('#4DAAD8')
    fade(
        ax,
        left,
        right,
        zero,
        high,
        [tuple(1 - (1 - v) * density(z) for v in rgb) for z in h],
    )
    ax.add_patch(plt.Rectangle((left, low), right - left, high - low, fc='none', ec=GREY, lw=0.7, zorder=4))
    ax.set(xlim=(0, 10), ylim=(0, 5))
    tx = right + 0.2
    ax.text(tx, zero + 0.52, 'Atmosphere:\n3/4 of the air\nbelow 10 km', va='center', color=INK)
    ax.text(tx, zero - 0.5 * crust, 'Crust and ocean:\n24 km (mean)', va='center', color=INK)
    ax.text(tx, low + 0.5, 'Mantle', va='center', color=INK)
    ax.annotate(
        '', (left - 0.14, low), (left - 0.14, high), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=0.7)
    )
    note(ax, left - 0.3, zero, '100 km', rotation=90, bbox=dict(fc='white', ec='none', pad=1))
    note(ax, (left + right) / 2, 0.32, 'zoom on the surface', color=GREY)
    return fig


if __name__ == '__main__':
    save(make)

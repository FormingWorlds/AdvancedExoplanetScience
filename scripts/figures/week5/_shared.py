"""Colours, constants and drawing helpers for the figures of week 5."""

from matplotlib.colors import LinearSegmentedColormap

from scripts.figures.common import AU, INK, LSUN, REARTH, np, plt, solar_system

IRON, ROCK, MAGMA, WATER, STEAM = '#6E747A', '#8A5A44', '#E2702D', '#4DAAD8', '#BFDCEB'

# Heat of a molten mantle: 4.0e24 kg that cool by 1000 K and become solid
# Mass: density of PREM between 3480 and 6346.6 km (Dziewonski & Anderson 1981, Table I)
# Heat capacity and latent heat: Krissansen-Totton et al. 2021, Appendix A
M_MANTLE, C_P, DT, LATENT = 4.0e24, 1200.0, 1000.0, 4.0e5
HEAT = M_MANTLE * (C_P * DT + LATENT)
AREA = 4 * np.pi * REARTH**2
YOUNG_SUN = 0.7  # brightness of the young Sun relative to today (Hamano et al. 2013, Eq. 1)
STEAM_LIMIT = 280.0  # W/m2, rounded from 282 (Goldblatt et al. 2013, abstract)


def absorbed(planet: str, albedo: float, sun: float = 1.0) -> float:
    """Return the sunlight that a planet absorbs, as a mean over its surface, in W/m2."""
    a = solar_system()[planet]['a_au'] * AU
    return sun * LSUN / (4 * np.pi * a**2) / 4 * (1 - albedo)


def fade(ax, x0, x1, y0, y1, colors, vertical=True, z=1):
    """Fill a rectangle with a smooth change from the first to the last colour."""
    g = np.linspace(0, 1, 256)
    cmap = LinearSegmentedColormap.from_list('fade', colors)
    im = g[:, None] if vertical else g[None, :]
    ax.imshow(im, cmap=cmap, extent=(x0, x1, y0, y1), origin='lower', aspect='auto', zorder=z)


def layers(ax, x, y, parts, z=3):
    """Draw a planet that is cut in the middle: a list of radius and colour, from outside to inside."""
    for r, c in parts:
        ax.add_patch(plt.Circle((x, y), r, fc=c, lw=0, zorder=z))


def note(ax, x, y, s, **kw):
    """Write centred text."""
    kw = dict(ha='center', va='center', color=INK) | kw
    return ax.text(x, y, s, **kw)

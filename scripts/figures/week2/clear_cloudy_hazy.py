"""Transit spectra of 1 planet with a clear, a cloudy and a hazy atmosphere."""

from scripts.figures.common import BLUE, GREY, INK, ORANGE, WIDE, np, plt, save
from scripts.figures.week2._shared import W39, W39_G, h2_scattering, scale_height, table, transit_depth

WATER, CO2 = 4e-3, 1e-5  # part of all particles
CLOUD, HAZE = 1e-3, 1e4  # cloud top in bar; scattering relative to pure hydrogen


def spectra():
    """Return the wavelength and the 3 transit depths in percent."""
    t = table('gas_cross_sections.csv')
    keep = t['wavelength'] <= 5.2
    wl = t['wavelength'][keep]
    gas = WATER * t['H2O'][keep] + CO2 * t['CO2'][keep]
    h = scale_height(W39['temp'], 2.3, W39_G)
    # The model starts at 10 bar; the radius of 1.27 Jupiter radii belongs to about 0.01 bar
    planet = W39 | {'radius': W39['radius'] - h * np.log(10 / 0.01)}
    clear = transit_depth(gas + h2_scattering(wl), h, **planet)
    cloudy = transit_depth(gas + h2_scattering(wl), h, **planet, p_cloud=CLOUD)
    hazy = transit_depth(gas + HAZE * h2_scattering(wl), h, **planet)
    return wl, clear, cloudy, hazy


def limb(ax, kind, color):
    """Draw the edge of the planet with 3 rays of starlight."""
    ax.set(xlim=(-0.4, 4.4), ylim=(0, 2), aspect='equal')
    ax.axis('off')
    for r, a in ((4.55, 0.10), (4.2, 0.16), (3.85, 0.26)):
        ax.add_patch(plt.Circle((2, -3.2), r, fc=BLUE, alpha=a, lw=0))
    ax.add_patch(plt.Circle((2, -3.2), 3.5, fc=INK, lw=0, zorder=3))
    for y in (0.6, 0.85, 1.18):
        # Only the highest ray passes above a cloud or a haze; a cloud stops a ray at its edge
        edge = 2 - np.sqrt(max(4.2**2 - (y + 3.2) ** 2, 0))
        stop = 4.3 if kind == 'clear' or y > 1 else edge if kind == 'cloud' else 2.0
        style = '-|>' if stop > 3 else '-'
        ax.annotate(
            '',
            (stop, y),
            (-0.35, y),
            arrowprops=dict(arrowstyle=style, color=color, lw=1, shrinkA=0, shrinkB=0, mutation_scale=7),
            zorder=5,
        )
    if kind == 'cloud':
        ax.add_patch(plt.Circle((2, -3.2), 4.1, fc='#D3D8DB', lw=0, zorder=2))
        w = np.linspace(-0.6, 0.6, 13)
        ax.scatter(2 + 4.1 * np.sin(w), -3.2 + 4.1 * np.cos(w), s=60, color='#A9B2B8', lw=0, zorder=4)
    if kind == 'haze':
        rng = np.random.default_rng(1)
        a, r = rng.uniform(-0.52, 0.52, 110), rng.uniform(3.6, 4.5, 110)
        ax.scatter(2 + r * np.sin(a), -3.2 + r * np.cos(a), s=2.5, color=ORANGE, lw=0, zorder=4)


def make():
    """Return the figure."""
    fig = plt.figure(figsize=(WIDE[0], 3.2))
    grid = fig.add_gridspec(3, 2, width_ratios=[1, 2.7])
    wl, clear, cloudy, hazy = spectra()
    bx = fig.add_subplot(grid[:, 1])
    for i, (kind, name, y, color, ls) in enumerate(
        (
            ('clear', 'clear', clear, BLUE, '-'),
            ('cloud', 'high cloud', cloudy, GREY, (0, (1, 1.2))),
            ('haze', 'haze', hazy, ORANGE, (0, (5, 1.5))),
        )
    ):
        ax = fig.add_subplot(grid[i, 0])
        limb(ax, kind, color)
        ax.text(2, 1.75, name, color=color, ha='center', va='center')
        bx.plot(wl, y, color=color, ls=ls, lw=1.1)
    bx.set(xlim=(0.5, 5.2), xlabel='Wavelength (µm)', ylabel='Transit depth (%)')
    top = max(clear.max(), cloudy.max(), hazy.max())
    low = clear.min()
    bx.set_ylim(low - 0.02, top + 0.07)
    for lo, hi, name in ((2.4, 3.1, 'water'), (4.1, 4.5, 'carbon dioxide')):
        i = (wl > lo) & (wl < hi)
        bx.text((lo + hi) / 2, clear[i].max() + 0.035, name, ha='center', va='center')
    return fig


if __name__ == '__main__':
    save(make)

"""Period and radius of the Kepler planets, and the almost empty box around Earth.

Planets: NASA Exoplanet Archive, 24 December 2026 (names that begin with "Kepler-").
Box: 237 to 860 days and 0.5 to 1.5 Earth radii, the region "SAG13" in Fig. 3 of Bryson et
al. (2025), PASP 137, 124401.
"""

from scripts.figures.common import BLUE, GREY, INK, ORANGE, SIDE, archive, arrow, np, plt, save

BOX = (237, 860, 0.5, 1.5)


def planets():
    """Return the periods and the radii of the Kepler planets."""
    a = archive()
    k = np.array([n.startswith('Kepler-') for n in a['pl_name']])
    k &= np.isfinite(a['pl_orbper'] + a['pl_rade'])
    return a['pl_orbper'][k], a['pl_rade'][k]


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=SIDE)
    p, r = planets()
    ax.scatter(p, r, s=3, c=BLUE, alpha=0.4, lw=0, rasterized=True)
    x0, x1, y0, y1 = BOX
    ax.add_patch(plt.Rectangle((x0, y0), x1 - x0, y1 - y0, fc='none', ec=ORANGE, lw=1.4))
    inside = (p > x0) & (p < x1) & (r > y0) & (r < y1)
    assert inside.sum() == 1  # Kepler-62 f, 267 days, 1.41 Earth radii
    ax.plot(p[inside], r[inside], 'D', ms=5, color=BLUE, mec=INK, mew=0.8, zorder=5)
    ax.text(620, 1.78, 'Kepler-62 f', ha='center', va='center', color=BLUE)
    ax.plot(365.25, 1, 'o', ms=5, color=ORANGE)
    ax.text(365, 0.83, 'Earth', ha='center', va='center', color=ORANGE)
    arrow(ax, (60, 0.6), (225, 0.6), INK, lw=1.3)
    ax.text(55, 0.6, 'extrapolation', ha='right', va='center', color=INK)
    ax.set(xscale='log', yscale='log', xlim=(0.3, 1500), ylim=(0.28, 5))
    ax.set_xticks([1, 10, 100, 1000], ['1', '10', '100', '1000'])
    ax.set_yticks([0.5, 1, 2, 4], ['0.5', '1', '2', '4'])
    ax.minorticks_off()
    ax.set(xlabel='Orbital period (days)', ylabel='Planet radius (Earth radii)')
    ax.tick_params(colors=GREY, labelcolor=INK)
    return fig


if __name__ == '__main__':
    save(make)

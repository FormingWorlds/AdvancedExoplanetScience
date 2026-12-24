"""Earth as 1 point among all planets with a measured period and radius."""

from scripts.figures.common import GREY, ORANGE, SIDE, archive, np, plt, save


def make():
    """Return the figure."""
    a = archive()
    ok = np.isfinite(a['pl_orbper'] + a['pl_rade'] + a['pl_radeerr1']) & (a['discoverymethod'] != 'Imaging')
    fig, ax = plt.subplots(figsize=SIDE)
    ax.scatter(a['pl_orbper'][ok], a['pl_rade'][ok], s=2.5, rasterized=True, c=GREY, alpha=0.45, lw=0)
    ax.plot(365.25, 1, 'o', ms=5, c=ORANGE)
    ax.annotate(
        'Earth',
        (365.25, 1),
        (2500, 0.62),
        color=ORANGE,
        va='center',
        arrowprops=dict(arrowstyle='-', color=ORANGE, lw=0.7, shrinkB=3),
    )
    ax.set(xscale='log', yscale='log', xlim=(0.1, 2e4), ylim=(0.3, 30))
    ax.set(xlabel='Orbital period (days)', ylabel='Planet radius (Earth radii)')
    ax.set_xticks([1, 10, 100, 1000, 10000], ['1', '10', '100', '1000', '10,000'])
    ax.set_yticks([0.5, 1, 2, 5, 10, 20], ['0.5', '1', '2', '5', '10', '20'])
    ax.minorticks_off()
    return fig


if __name__ == '__main__':
    save(make)

"""Period-radius diagram with the names of the planet classes."""

from scripts.figures.common import (
    BLUE,
    GREY,
    INK,
    ORANGE,
    archive,
    np,
    plt,
    save,
    solar_system,
)


def make():
    """Return the figure."""
    a = archive()
    ok = np.isfinite(a['pl_orbper'] + a['pl_rade'] + a['pl_radeerr1']) & (a['discoverymethod'] != 'Imaging')
    fig, ax = plt.subplots(figsize=(4.4, 2.86))
    ax.scatter(a['pl_orbper'][ok], a['pl_rade'][ok], s=2.2, c=BLUE, alpha=0.35, lw=0)
    for y in (1.25, 1.75, 3.5, 8):
        ax.axhline(y, color=GREY, lw=0.6, ls=(0, (4, 3)), zorder=0)
    place = {
        'Mercury': (6, 0, 'left'),
        'Venus': (-5, -4, 'right'),
        'Earth': (7, 1, 'left'),
        'Mars': (5, 0, 'left'),
        'Jupiter': (-6, 1, 'right'),
        'Saturn': (6, 2, 'left'),
        'Uranus': (-5, 5, 'right'),
        'Neptune': (4, 8, 'center'),
    }
    for n, v in solar_system().items():
        dx, dy, ha = place[n]
        ax.plot(v['period_d'], v['r'], 'o', ms=4, color=ORANGE)
        ax.annotate(
            n,
            (v['period_d'], v['r']),
            (dx, dy),
            textcoords='offset points',
            color=ORANGE,
            ha=ha,
            va='center',
            fontsize=7.5,
        )
    ax.text(0.13, 24, 'hot Jupiters', color=INK, va='center')
    ax.text(2.4e5, 24, 'cold giants', color=INK, va='center', ha='right')
    for y, name in (
        (16, 'giant planets'),
        (5.2, 'Neptune size'),
        (2.5, 'sub-Neptunes'),
        (1.48, 'super-Earths'),
        (0.7, 'Earth size\nand smaller'),
    ):
        ax.text(1.02, y, name, transform=ax.get_yaxis_transform(), color=INK, va='center')
    ax.set(xscale='log', yscale='log', xlim=(0.1, 3e5), ylim=(0.28, 32))
    ax.set(xlabel='Orbital period (days)', ylabel='Planet radius (Earth radii)')
    ax.set_xticks([1, 10, 100, 1000, 1e4, 1e5], ['1', '10', '100', '1000', '10 000', '100 000'])
    ax.set_yticks([0.5, 1, 2, 4, 8, 16], ['0.5', '1', '2', '4', '8', '16'])
    ax.minorticks_off()
    return fig


if __name__ == '__main__':
    save(make)

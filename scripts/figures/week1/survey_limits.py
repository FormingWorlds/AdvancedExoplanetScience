"""Mass and distance of the known planets by method, with the signal limits of the velocity method."""

from scripts.figures.common import (
    BLUE,
    GREEN,
    GREY,
    INK,
    MEARTH,
    MSUN,
    ORANGE,
    VIOLET,
    YEAR,
    G,
    archive,
    np,
    plt,
    save,
    solar_system,
)

METHODS = [
    ('Transit', 'transit', BLUE),
    ('Radial Velocity', 'radial velocity', ORANGE),
    ('Microlensing', 'microlensing', VIOLET),
    ('Imaging', 'direct image', GREEN),
]


def mass_for_signal(a_au, k=1.0):
    """Return the mass in Earth masses that moves a star like the Sun with ``k`` m/s."""
    period = np.sqrt(a_au**3) * YEAR
    return k * MSUN ** (2 / 3) * (period / (2 * np.pi * G)) ** (1 / 3) / MEARTH


def make():
    """Return the figure."""
    a = archive()
    dist = np.where(
        np.isfinite(a['pl_orbsmax']), a['pl_orbsmax'], np.cbrt(a['st_mass'] * (a['pl_orbper'] / 365.25) ** 2)
    )
    measured = np.isin(a['pl_bmassprov'], ['Mass', 'Msini'])
    fig, ax = plt.subplots(figsize=(4.4, 2.86))
    for key, label, c in METHODS:
        shape = dict(marker='^', s=9) if key == 'Microlensing' else dict(s=3.2)
        sel = measured & (a['discoverymethod'] == key)
        ax.scatter(dist[sel], a['pl_bmasse'][sel], c=c, alpha=0.5, lw=0, label=label, **shape)
    x = np.array([0.01, 400])
    for k in (1.0, 0.1):
        ax.plot(x, mass_for_signal(x, k), color=GREY, lw=0.8, ls=(0, (4, 3)), zorder=0)
    ax.text(250, 75, '1 m/s', color=GREY, rotation=17, ha='center', va='center')
    ax.text(230, 6.0, '0.1 m/s', color=GREY, rotation=17, ha='center', va='center')
    for n, v in solar_system().items():
        ax.plot(v['a_au'], v['m'], 'o', ms=4, color=INK)
        if n in ('Earth', 'Jupiter', 'Neptune'):
            ax.annotate(
                n,
                (v['a_au'], v['m']),
                (7, 4 if n == 'Neptune' else 5 if n == 'Jupiter' else -6),
                textcoords='offset points',
                bbox=dict(fc='white', ec='none', pad=0.4, alpha=0.85),
                color=INK,
                fontsize=7.5,
                va='center',
            )
    leg = ax.legend(
        loc='lower center',
        bbox_to_anchor=(0.5, 1.0),
        ncol=4,
        handletextpad=0.1,
        columnspacing=0.8,
        markerscale=2,
    )
    for h in leg.legend_handles:
        h.set_alpha(1)
    ax.set(xscale='log', yscale='log', xlim=(0.008, 700), ylim=(0.03, 1.2e4))
    ax.set(xlabel='Distance from the star (au)', ylabel='Mass (Earth masses)')
    ax.set_xticks([0.01, 0.1, 1, 10, 100], ['0.01', '0.1', '1', '10', '100'])
    ax.set_yticks([0.1, 1, 10, 100, 1000, 10000], ['0.1', '1', '10', '100', '1000', '10,000'])
    ax.minorticks_off()
    return fig


if __name__ == '__main__':
    save(make)

"""Mass and distance of the known planets and of the likely planets among the candidates of Gaia DR4."""

import csv

from scripts.figures.common import (
    DATA,
    GREY,
    INK,
    MEARTH,
    OCHRE,
    archive,
    mass_measured,
    np,
    plt,
    save,
    solar_system,
)

MJUP = 1.89813e27  # kg


def gaia():
    """Return the distance in au and the mass in Earth masses of the candidates."""
    with open(DATA / 'gaia_dr4_candidates.csv') as f:
        rows = list(csv.DictReader(line for line in f if not line.startswith('#')))
    period, star, mass = (
        np.array([float(r[k]) for r in rows]) for k in ('period_d', 'star_mass_sun', 'mass_lower_jup')
    )
    return np.cbrt(star * (period / 365.25) ** 2), mass * MJUP / MEARTH


def make():
    """Return the figure."""
    a = archive()
    dist = np.where(
        np.isfinite(a['pl_orbsmax']), a['pl_orbsmax'], np.cbrt(a['st_mass'] * (a['pl_orbper'] / 365.25) ** 2)
    )
    ok = mass_measured(a)
    x, y = gaia()
    fig, ax = plt.subplots(figsize=(4.4, 2.86))
    m = a['pl_bmasse']
    ok &= (dist >= 0.008) & (dist <= 700) & (m >= 0.03) & (m <= 1.2e4)  # inside the axes
    ax.scatter(dist[ok], m[ok], s=3.2, c=GREY, alpha=0.4, lw=0, label=f'confirmed planets ({ok.sum():,})')
    ax.scatter(x, y, s=2.8, c=OCHRE, alpha=0.6, lw=0, label=f'candidates of Gaia ({len(x):,})')
    for n, v in solar_system().items():
        ax.plot(v['a_au'], v['m'], 'o', ms=4, color=INK)
        if n in ('Earth', 'Jupiter', 'Neptune'):
            ax.annotate(
                n,
                (v['a_au'], v['m']),
                (7, {'Earth': -6, 'Neptune': 4, 'Jupiter': 6}[n]),
                textcoords='offset points',
                bbox=dict(fc='white', ec='none', pad=0.4, alpha=0.85),
                color=INK,
                fontsize=7.5,
                va='center',
            )
    leg = ax.legend(
        loc='lower center',
        bbox_to_anchor=(0.5, 1.0),
        ncol=2,
        handletextpad=0.1,
        columnspacing=1.2,
        markerscale=2.2,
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

"""Mass-radius diagram with the curves of Seager et al. (2007), Eq. 23 and Table 4."""

from scripts.figures.common import BLUE, GREY, INK, archive, np, plt, save, solar_system

# Material: m1 (Earth masses), r1 (Earth radii), k1, k2, k3, colour
CURVES = {
    'water': (5.52, 4.43, -0.209396, 0.0807, 0.375, '#4DAAD8'),
    'rock': (10.55, 3.90, -0.209594, 0.0799, 0.413, '#B74B21'),
    'iron': (5.80, 2.52, -0.209490, 0.0804, 0.394, '#6E747A'),
}


def curve(m, name):
    """Return the radius in Earth radii of a cold planet of 1 material."""
    m1, r1, k1, k2, k3, _ = CURVES[name]
    x = m / m1
    return r1 * 10 ** (k1 + np.log10(x) / 3 - k2 * x**k3)


def make():
    """Return the figure."""
    a = archive()
    m, r = a['pl_bmasse'], a['pl_rade']
    em = np.maximum(a['pl_bmasseerr1'], -a['pl_bmasseerr2']) / m
    er = np.maximum(a['pl_radeerr1'], -a['pl_radeerr2']) / r
    ok = (a['pl_bmassprov'] == 'Mass') & (a['pl_bmasselim'] == 0) & (em < 0.25) & (er < 0.08)
    ok &= a['discoverymethod'] != 'Imaging'  # these radii come from models
    fig, ax = plt.subplots(figsize=(4.4, 2.86))
    ax.scatter(m[ok], r[ok], s=4, c=BLUE, alpha=0.4, lw=0)
    x = np.logspace(-1.15, 1.34, 100)
    for n in CURVES:
        ax.plot(x, curve(x, n), color=CURVES[n][5], lw=1.4)
    ax.text(0.05, 0.95, 'water', color=CURVES['water'][5], va='center')
    ax.text(26, 2.35, 'rock', color=CURVES['rock'][5], va='center')
    ax.text(26, 1.75, 'iron', color=CURVES['iron'][5], va='center')
    for n, v in solar_system().items():
        ax.plot(v['m'], v['r'], 'o', ms=4, color=INK)
    lab = {
        'Mercury': (0.12, 0.315, 'left'),
        'Earth': (1.15, 0.72, 'left'),
        'Venus': (0.45, 1.75, 'right'),
        'Mars': (0.33, 0.41, 'left'),
        'Jupiter': (420, 7.8, 'left'),
        'Saturn': (42, 15.5, 'right'),
        'Neptune': (60, 3.3, 'left'),
        'Uranus': (12.5, 5.2, 'right'),
    }
    s = solar_system()
    for n, (tx, ty, ha) in lab.items():
        ax.annotate(
            n,
            (s[n]['m'], s[n]['r']),
            (tx, ty),
            ha=ha,
            va='center',
            bbox=dict(fc='white', ec='none', pad=0.4, alpha=0.85),
            fontsize=7.5,
            color=INK,
            arrowprops=dict(arrowstyle='-', lw=0.5, color=GREY, shrinkB=2, shrinkA=1),
        )
    ax.set(xscale='log', yscale='log', xlim=(0.04, 1e4), ylim=(0.27, 28))
    ax.set(xlabel='Mass (Earth masses)', ylabel='Radius (Earth radii)')
    ax.set_xticks([0.1, 1, 10, 100, 1000], ['0.1', '1', '10', '100', '1000'])
    ax.set_yticks([0.5, 1, 2, 5, 10, 20], ['0.5', '1', '2', '5', '10', '20'])
    ax.minorticks_off()
    return fig


if __name__ == '__main__':
    save(make)

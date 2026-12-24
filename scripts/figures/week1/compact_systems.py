"""Orbits of the 7 planets of TRAPPIST-1, the moons of Jupiter and the inner solar system."""

from scripts.figures.common import (
    AU,
    BLUE,
    GREY,
    ORANGE,
    WIDE,
    archive,
    plt,
    save,
    solar_system,
)

# Semimajor axes in km, NASA Jovian Satellite Fact Sheet
MOONS = {'Io': 421.8e3, 'Europa': 671.1e3, 'Ganymede': 1070.4e3, 'Callisto': 1882.7e3}


def make():
    """Return the figure."""
    a = archive()
    t1 = {n[-1]: x for n, x in zip(a['pl_name'], a['pl_orbsmax'], strict=True) if n.startswith('TRAPPIST-1 ')}
    inner = {n: v['a_au'] for n, v in solar_system().items() if v['a_au'] < 2}
    rows = [
        ('Moons of Jupiter', {n: x * 1e3 / AU for n, x in MOONS.items()}, GREY),
        ('TRAPPIST-1', dict(sorted(t1.items())), ORANGE),
        ('Solar system', inner, BLUE),
    ]
    fig, ax = plt.subplots(figsize=(WIDE[0], 2.2))
    for i, (_, d, c) in enumerate(rows):
        y = 2 - i
        ax.plot([0.002, 2.4], [y, y], color=c, lw=0.7, zorder=0)
        for j, (n, x) in enumerate(d.items()):
            up = j % 2 == 0 or len(d) > 5
            ax.plot(x, y, 'o', ms=6, color=c)
            ax.text(
                x,
                y + (0.17 if up else -0.17),
                n,
                ha='center',
                va='bottom' if up else 'top',
                color=c,
                fontsize=8,
            )
    ax.set(
        xscale='log',
        xlim=(0.002, 2.4),
        ylim=(-0.55, 2.55),
        xlabel='Distance from the centre of the system (au)',
    )
    ax.set_yticks([2, 1, 0], [r[0] for r in rows])
    ax.set_xticks([0.01, 0.1, 1], ['0.01', '0.1', '1'])
    ax.tick_params(axis='y', length=0, which='both')
    ax.spines['left'].set_visible(False)
    ax.yaxis.set_minor_locator(plt.NullLocator())
    return fig


if __name__ == '__main__':
    save(make)

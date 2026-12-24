"""Known planets at the end of each year, by discovery method."""

from scripts.figures.common import (
    BLUE,
    GREEN,
    GREY,
    OCHRE,
    ORANGE,
    VIOLET,
    WIDE,
    archive,
    np,
    plt,
    save,
)

METHODS = [
    ('Transit', 'Transit', BLUE),
    ('Radial Velocity', 'Radial velocity', ORANGE),
    ('Microlensing', 'Microlensing', VIOLET),
    ('Imaging', 'Direct image', GREEN),
    ('Astrometry', 'Motion on the sky', OCHRE),
]


def make():
    """Return the figure."""
    a = archive()
    years = np.arange(1992, 2027)
    fig, ax = plt.subplots(figsize=WIDE)
    count = lambda sel: np.array([(sel & (a['disc_year'] <= y)).sum() for y in years])  # noqa: E731
    total = count(a['disc_year'] > 0)
    ax.step(years + 1, total, where='post', color=GREY, lw=2.2)
    ax.text(2027.4, total[-1] * 1.45, f'All: {total[-1]}', color=GREY, va='center')
    shift = {'Microlensing': 1.0, 'Imaging': 0.86, 'Astrometry': 1.0}
    for key, label, color in METHODS:
        n = count(a['discoverymethod'] == key)
        ax.step(years[n > 0] + 1, n[n > 0], where='post', color=color)
        ax.text(
            2027.4,
            n[-1] * shift.get(key, 0.95 if key != 'Transit' else 0.88),
            f'{label}: {n[-1]}',
            color=color,
            va='center',
        )
    for x, name in ((2009, 'Kepler'), (2018, 'TESS')):
        ax.axvline(x, color=GREY, lw=0.6, ls=(0, (4, 3)), zorder=0)
        ax.text(x - 0.3, 13000, name, color=GREY, ha='right', va='center')
    ax.set(yscale='log', xlim=(1992, 2027.2), ylim=(0.8, 2e4), xlabel='Year', ylabel='Known planets')
    ax.set_yticks([1, 10, 100, 1000, 10000], ['1', '10', '100', '1000', '10 000'])
    ax.set_xticks(range(1995, 2026, 5))
    return fig


if __name__ == '__main__':
    save(make)

"""Planets per star with periods below 50 days, for 3 groups of size."""

from scripts.figures.common import BLUE, SIDE, plt, save

# Howard et al. 2012, Table 4 and abstract: radius in Earth radii, planets per star, error
GROUPS = [('2 to 4', 0.130, 0.008), ('4 to 8', 0.023, 0.003), ('8 to 32', 0.013, 0.002)]


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=SIDE)
    names, rate, err = zip(*GROUPS, strict=True)
    ax.bar(names, rate, width=0.62, color=BLUE, yerr=err, error_kw=dict(lw=1))
    for i, (r, e) in enumerate(zip(rate, err, strict=True)):
        ax.text(i, r + e + 0.006, f'{r:.3f}', ha='center', va='center')
    ax.set(ylim=(0, 0.155), xlabel='Radius of the planet (Earth radii)', ylabel='Planets per star')
    ax.tick_params(axis='x', which='minor', length=0)
    return fig


if __name__ == '__main__':
    save(make)

"""From 2 detected planets to 50 existing planets in a field of 100 stars."""

from scripts.figures.common import BLUE, GREY, ORANGE, PALE, VIOLET, WIDE, np, plt, save

# Invented survey: 1 of 20 orbits transits, 4 of 5 stars are quiet enough to show the planet
FOUND, TRANSIT, VISIBLE = 2, 0.05, 0.8
TILTED = round(FOUND / TRANSIT)
ALL = round(TILTED / VISIBLE)


def make():
    """Return the figure."""
    fig, axes = plt.subplots(1, 3, figsize=(WIDE[0], 2.6))
    order = np.random.default_rng(4).permutation(100)
    x, y = order % 10, order // 10
    steps = [
        ('Found', FOUND, 'what the survey sees'),
        ('+ tilted orbits', TILTED, '1 of 20 orbits transits'),
        ('+ weak signals', ALL, 'detectable at 4 of 5 stars'),
    ]
    groups = [(0, FOUND, 'o', BLUE), (FOUND, TILTED, '^', ORANGE), (TILTED, ALL, 's', VIOLET)]
    for k, (ax, (title, n, why)) in enumerate(zip(axes, steps, strict=True)):
        ax.scatter(x[n:], y[n:], s=9, color=PALE, lw=0)
        for a, b, m, c in groups[: k + 1]:
            ax.scatter(x[a:b], y[a:b], s=26, marker=m, color=c, lw=0)
        ax.set(xlim=(-0.8, 9.8), ylim=(-0.8, 9.8), aspect='equal', xticks=[], yticks=[])
        ax.set_title(f'{title}: {n}', loc='center', color=groups[k][3])
        ax.set_xlabel(why, color=GREY, labelpad=5)
        for s in ax.spines.values():
            s.set_visible(True)
    return fig


if __name__ == '__main__':
    save(make)

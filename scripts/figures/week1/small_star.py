"""Earth in front of the Sun and in front of a star with 0.12 solar radii."""

from scripts.figures.common import (
    BLUE,
    INK,
    ORANGE,
    RSUN,
    WIDE,
    np,
    plt,
    save,
    star,
    transit_curve,
)

SMALL = 0.12  # radius of the small star in solar radii, close to that of TRAPPIST-1


def make():
    """Return the figure."""
    k_sun = 6.371e6 / RSUN
    fig, (ax, bx) = plt.subplots(1, 2, figsize=WIDE, width_ratios=[1.15, 1])
    ax.set(xlim=(-1.1, 1.75), ylim=(-1.25, 1.3), aspect='equal')
    ax.axis('off')
    star(ax, 0, 0, 1)
    star(ax, 1.42, 0, SMALL, color='#E58A4A')
    for x in (0, 1.42):
        ax.add_patch(plt.Circle((x, 0), k_sun, fc=INK, lw=0, zorder=5))
    ax.annotate(
        'Earth',
        (0, 0.012),
        (0, 0.35),
        ha='center',
        va='center',
        arrowprops=dict(arrowstyle='-', lw=0.6, shrinkB=1),
    )
    ax.text(0, -1.17, 'Sun', ha='center', va='center')
    ax.text(1.42, -0.35, '0.12 solar\nradii', ha='center', va='center')
    t = np.linspace(-1, 1, 300)
    for k, c in ((k_sun, BLUE), (k_sun / SMALL, ORANGE)):
        bx.plot(t, (transit_curve(t, k, u=(0, 0)) - 1) * 100, color=c)
    bx.text(0, -0.09, 'Sun: 0.0084 %', color=BLUE, ha='center', va='center')
    bx.text(
        0, -0.65, f'small star: {(k_sun / SMALL) ** 2 * 100:.2f} %', color=ORANGE, ha='center', va='center'
    )
    bx.set(
        ylim=(-0.72, 0.08),
        xticks=[-1, 0, 1],
        xlabel='Time, in units of the time to cross',
        ylabel='Change of brightness (%)',
    )
    return fig


if __name__ == '__main__':
    save(make)

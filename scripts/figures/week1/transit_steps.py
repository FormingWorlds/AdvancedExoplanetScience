"""A planet at 5 positions in front of its star, and the brightness at these times."""

from scripts.figures.common import (
    BLUE,
    GREY,
    INK,
    ORANGE,
    WIDE,
    np,
    plt,
    save,
    star,
    transit_curve,
)


def make():
    """Return the figure."""
    fig, (ax, bx) = plt.subplots(2, 1, figsize=(WIDE[0], 3.2), height_ratios=[1.25, 1])
    k, half = 0.12, 1.75
    ax.set(xlim=(-half * 1.6, half * 1.6), ylim=(-1.05, 1.2), aspect='equal')
    ax.axis('off')
    star(ax, 0, 0, 1)
    pos = [-1.5, -1.0, 0.0, 1.0, 1.5]
    ax.plot([-half, half], [0, 0], color=GREY, lw=0.7, ls=(0, (4, 3)), zorder=3)
    for i, x in enumerate(pos):
        ax.add_patch(plt.Circle((x, 0), k, fc=INK, lw=0, zorder=4))
        ax.text(
            x,
            -0.01,
            str(i + 1),
            ha='center',
            va='center',
            zorder=6,
            color='white',
            fontsize=7.5,
            gid='on-fill',
        )
    t = np.linspace(-0.75 * half, 0.75 * half, 400)
    y = (transit_curve(t, k) - 1) * 100
    bx.plot(2 * t, y, color=BLUE)
    for i, x in enumerate(pos):
        v = (transit_curve(x / 2, k)[0] - 1) * 100
        bx.plot(x, v, 'o', ms=4, color=INK)
        dx, dy = [(0, 0.3), (0.13, 0.05), (0, 0.3), (-0.13, 0.05), (0, 0.3)][i]
        bx.text(x + dx, v + dy, str(i + 1), ha='center', va='center')
    low = y.min()
    bx.annotate(
        '',
        (0.55, 0),
        (0.55, low * 0.97),
        arrowprops=dict(arrowstyle='<|-|>', color=ORANGE, lw=1, shrinkA=0, shrinkB=0, mutation_scale=7),
    )
    bx.text(0.5, low / 2, 'depth', color=ORANGE, ha='right', va='center')
    bx.annotate(
        '',
        (-1, 0.33),
        (1, 0.33),
        arrowprops=dict(arrowstyle='<|-|>', color=ORANGE, lw=1, shrinkA=0, shrinkB=0, mutation_scale=7),
    )
    bx.text(0, 0.58, 'duration', color=ORANGE, ha='center', va='center')
    bx.set(
        xlim=(-half * 2.155, half * 2.155),
        ylim=(-2.0, 0.85),
        xticks=[],
        xlabel='Time',
        ylabel='Change of\nbrightness (%)',
    )
    bx.set_yticks([-1, 0], ['−1', '0'])
    return fig


if __name__ == '__main__':
    save(make)

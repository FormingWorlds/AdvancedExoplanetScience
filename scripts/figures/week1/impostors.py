"""A real transit and 2 star pairs that imitate it."""

from scripts.figures.common import (
    BLUE,
    GREY,
    INK,
    ORANGE,
    RED,
    WIDE,
    np,
    plt,
    save,
    star,
    transit_curve,
)


def make():
    """Return the figure."""
    fig, axes = plt.subplots(2, 3, figsize=(WIDE[0], 3.1), height_ratios=[1.15, 1])
    titles = ['Planet', 'Two stars, small overlap', 'Star pair near the target']
    for ax, title, c in zip(axes[0], titles, (BLUE, ORANGE, RED), strict=True):
        ax.set(xlim=(-1.9, 1.9), ylim=(-1.2, 1.45), aspect='equal')
        ax.axis('off')
        ax.set_title(title, loc='center', color=c)
    a, b, d = axes[0]
    star(a, 0, 0, 0.95)
    a.add_patch(plt.Circle((0.25, 0.2), 0.1, fc=INK, lw=0, zorder=4))
    star(b, 0, -0.25, 0.85)
    star(b, 0.25, 0.88, 0.45, color='#E58A4A', z=1)
    star(d, -0.65, 0, 0.9)
    star(d, 1.0, 0.1, 0.26, color='#E9E2C8')
    star(d, 1.22, -0.1, 0.17, color='#E58A4A', z=3)
    t = np.linspace(-1.6, 1.6, 500)
    curves = [
        (transit_curve(t, 0.1) - 1) * 100,
        (transit_curve(t, 0.55, b=1.44) - 1) * 100,
        (transit_curve(t, 0.62, b=0.2) - 1) * 100 * 0.028,
    ]
    for ax, y, c in zip(axes[1], curves, (BLUE, ORANGE, RED), strict=True):
        ax.plot(t, y, color=c)
        ax.set(ylim=(-2.5, 0.35), xticks=[], xlabel='Time')
        ax.set_yticks([-1, 0], ['−1', '0'])
    axes[1][0].set_ylabel('Change of\nbrightness (%)')
    notes = ['almost flat bottom', 'V shape', 'deep eclipse, made\nweak by the target']
    for ax, n in zip(axes[1], notes, strict=True):
        ax.text(0, -1.9, n, color=GREY, ha='center', va='center', fontsize=8)
    return fig


if __name__ == '__main__':
    save(make)

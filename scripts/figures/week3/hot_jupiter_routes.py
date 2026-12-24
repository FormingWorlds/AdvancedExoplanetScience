"""Three routes to a hot Jupiter, with 1 observation for each route."""

from matplotlib.patches import Ellipse

from scripts.figures.common import BLUE, GREY, ORANGE, TEAL, arrow, np, plt, save, sketch, star

PANELS = [
    ('Forms close to the star', 'small planets close\nto the giant', TEAL),
    ('Moves through the disk', 'a neighbour with a simple\nperiod ratio, such as 2 : 1', BLUE),
    ('Arrives on a long orbit', 'close giants on orbits that\nare still eccentric', ORANGE),
]


def make():
    """Return the figure."""
    fig, ax = sketch()
    y = 2.95
    for i, (title, seen, c) in enumerate(PANELS):
        x = 1.72 + 3.28 * i
        if i < 2:
            for r in np.linspace(1.3, 0.42, 45):
                ax.add_patch(plt.Circle((x, y), r, fc='#C9B27C', lw=0, alpha=0.035, zorder=1))
        ax.text(x, 4.68, title, ha='center', va='center', color=c, fontweight='bold')
        ax.text(x, 1.24, 'would leave behind', ha='center', va='center', color=GREY, fontsize=7.5)
        ax.text(x, 0.66, seen, ha='center', va='center', fontsize=8)
        star(ax, x if i < 2 else x - 0.75, y, 0.17)
    x = 1.72
    ax.add_patch(plt.Circle((x, y), 0.45, fc='none', ec=GREY, lw=0.8, zorder=2))
    ax.add_patch(plt.Circle((x + 0.45, y), 0.15, fc=TEAL, lw=0, zorder=4))
    x += 3.28
    t = np.linspace(0, 3.5 * np.pi, 300)
    r = np.linspace(1.12, 0.45, 300)
    ax.plot(x + r * np.cos(t), y + r * np.sin(t), color=BLUE, lw=1.1, zorder=3)
    ax.add_patch(plt.Circle((x + 1.12, y), 0.15, fc='white', ec=BLUE, lw=1, zorder=4))
    ax.add_patch(
        plt.Circle((x + r[-1] * np.cos(t[-1]), y + r[-1] * np.sin(t[-1])), 0.15, fc=BLUE, lw=0, zorder=5)
    )
    x += 3.28 - 0.75  # the star stands in the focus of the ellipses
    near = 0.3
    for a, ls in ((1.1, (0, (4, 3))), (0.78, (0, (4, 3))), (0.55, (0, (4, 3)))):
        e = 1 - near / a
        ax.add_patch(
            Ellipse((x + a * e, y), 2 * a, 2 * a * np.sqrt(1 - e * e), fc='none', ec=ORANGE, lw=0.9, ls=ls)
        )
    ax.add_patch(plt.Circle((x, y), 0.42, fc='none', ec=ORANGE, lw=1.3, zorder=3))
    ax.add_patch(plt.Circle((x + 2 * 1.1 - near, y), 0.15, fc='white', ec=ORANGE, lw=1, zorder=4))
    ax.add_patch(plt.Circle((x - 0.42, y), 0.15, fc=ORANGE, lw=0, zorder=4))
    arrow(ax, (x + 1.62, y - 1.05), (x + 0.45, y - 1.05), color=GREY)
    ax.text(x + 1.03, y - 1.28, 'tides', ha='center', va='center', color=GREY, fontsize=7.5)
    return fig


if __name__ == '__main__':
    save(make)

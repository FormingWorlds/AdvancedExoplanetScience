"""How tides heat a body: an elongated orbit against a circular orbit with locked rotation (sketch)."""

from matplotlib.patches import Ellipse

from scripts.figures.common import BLUE, GREY, INK, ORANGE, PALE, WIDE, np, plt, save, sketch, star
from scripts.figures.week6._shared import HOT, label


def body(ax, x, y, sx, sy, stretch, color):
    """Draw a body that is stretched along the direction to the star at (sx, sy)."""
    a = np.degrees(np.arctan2(sy - y, sx - x))
    r = 0.24
    ax.add_patch(
        Ellipse((x, y), 2 * r * (1 + stretch), 2 * r * (1 - 0.6 * stretch), angle=a, fc=color, lw=0, zorder=4)
    )
    ax.add_patch(plt.Circle((x, y), r, fc='none', ec=INK, lw=0.6, ls=(0, (2, 2)), zorder=5))


def make():
    """Return the figure."""
    fig, ax = sketch(WIDE)
    y = 2.7
    # Elongated orbit with the star in a focus
    cx, a, e = 2.55, 1.8, 0.55
    b, f = a * np.sqrt(1 - e**2), a * e
    t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(cx + a * np.cos(t), y + b * np.sin(t), color=GREY, lw=0.8)
    sx = cx - f
    star(ax, sx, y, 0.3)
    for ang in (180, 75, 0, 285):
        px, py = cx + a * np.cos(np.radians(ang)), y + b * np.sin(np.radians(ang))
        d = np.hypot(px - sx, py - y)
        body(ax, px, py, sx, y, min(0.75, 0.42 / d**1.7), ORANGE)
    label(ax, 'Elongated orbit', (2.55, 4.68), fontsize=9.5, fontweight='bold')
    label(ax, 'the shape changes', (2.55, 0.72), fontsize=9)
    label(ax, 'friction makes heat', (2.55, 0.3), color=HOT, fontsize=9)
    label(ax, 'near:\nstretched', (0.52, 4.0))
    label(ax, 'far:\nalmost round', (4.55, 4.0))
    # Circular orbit
    cx, r = 7.75, 1.4
    ax.plot(cx + r * np.cos(t), y + r * np.sin(t), color=GREY, lw=0.8)
    star(ax, cx, y, 0.3)
    for ang in (180, 90, 0, 270):
        body(ax, cx + r * np.cos(np.radians(ang)), y + r * np.sin(np.radians(ang)), cx, y, 0.3, BLUE)
    label(ax, 'Circular orbit, locked rotation', (7.75, 4.68), fontsize=9.5, fontweight='bold')
    label(ax, 'the shape stays the same', (7.75, 0.72), fontsize=9)
    label(ax, 'no heat', (7.75, 0.3), color=BLUE, fontsize=9)
    ax.plot([5.5, 5.5], [0.2, 4.8], color=PALE, lw=0.8)
    return fig


if __name__ == '__main__':
    save(make)

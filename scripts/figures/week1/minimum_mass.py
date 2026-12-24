"""Three orbits with different tilt that give the same velocity curve."""

from matplotlib.patches import Ellipse

from scripts.figures.common import (
    BLUE,
    GREY,
    INK,
    ORANGE,
    STAR,
    ball,
    np,
    save,
    sketch,
    star,
)

# Tilt in degrees, true mass in units of the minimum mass, radius in the sketch, text
CASES = [
    (90, 1, 0.10, 'seen from the side\ntilt 90°', 'planet with\n1 Jupiter mass', BLUE),
    (30, 2, 0.13, 'seen at an angle\ntilt 30°', 'planet with\n2 Jupiter masses', BLUE),
    (0.6, 100, 0.26, 'seen from above\ntilt 0.6°', 'star with about\n100 Jupiter masses', STAR),
]


def make():
    """Return the figure."""
    fig, ax = sketch()
    for i, (tilt, _, r, view, body, c) in enumerate(CASES):
        x, y = 1.25 + 2.5 * i, 3.0
        flat = np.cos(np.radians(tilt))
        ax.add_patch(Ellipse((x, y), 1.9, max(1.9 * flat, 0.02), fc='none', ec=GREY, lw=0.9))
        star(ax, x, y, 0.27)
        px, py = x + 0.95 * np.cos(-0.7), y + 0.95 * flat * np.sin(-0.7)
        (star(ax, px, py, r, color='#E58A4A') if i == 2 else ball(ax, px, py, r, c, light=None))
        ax.text(x, 4.6, view, ha='center', va='center')
        ax.text(x, 1.15, body, ha='center', va='center', color=INK, fontweight='bold')
    t = np.linspace(0, 2, 200)
    ax.plot(7.75 + 0.95 * t, 3.0 + 0.6 * np.sin(2 * np.pi * t), color=ORANGE)
    ax.text(8.7, 4.6, 'the same\nvelocity curve', ha='center', va='center', color=ORANGE)
    ax.text(
        8.7, 1.15, 'minimum mass:\n1 Jupiter mass', ha='center', va='center', color=ORANGE, fontweight='bold'
    )
    return fig


if __name__ == '__main__':
    save(make)

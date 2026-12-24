"""Four meanings of the word Earth-like, with the method that can test each one."""

from scripts.figures.common import (
    BLUE,
    GREEN,
    GREY,
    INK,
    OCHRE,
    ORANGE,
    PALE,
    RED,
    arrow,
    ball,
    plt,
    save,
    sketch,
)

PANELS = [
    ('Same size', 'Transit', 'possible today', GREEN),
    ('Same mass', 'Motion of the star', 'only for some planets', OCHRE),
    ('Same temperature', 'Heat of the day side', 'only for hotter planets', OCHRE),
    ('Same air', 'Spectrum', 'not yet', RED),
]


def make():
    """Return the figure."""
    fig, ax = sketch()
    for i, (title, method, verdict, c) in enumerate(PANELS):
        x = 1.3 + 2.47 * i
        ax.add_patch(plt.Rectangle((x - 1.13, 0.25), 2.26, 4.5, fc='none', ec=PALE, lw=0.9))
        ax.text(x, 4.33, title, ha='center', va='center', fontweight='bold', color=INK)
        ax.text(x, 1.45, method, ha='center', va='center', color=GREY)
        ax.plot(x, 1.02, 'o', ms=5, color=c)
        ax.text(x, 0.62, verdict, ha='center', va='center', color=c)
    y = 2.85
    # Size: 2 equal disks
    for dx in (-0.5, 0.5):
        ball(ax, 1.3 + dx, y, 0.4, BLUE if dx < 0 else ORANGE, light=None)
    # Mass: a balance
    x = 3.77
    ax.plot([x - 0.75, x + 0.75], [y + 0.02, y + 0.02], color=INK, lw=1.4)
    ax.add_patch(plt.Polygon([(x, y), (x - 0.22, y - 0.5), (x + 0.22, y - 0.5)], fc=GREY, lw=0))
    ball(ax, x - 0.5, y + 0.3, 0.27, BLUE, light=None)
    ball(ax, x + 0.5, y + 0.3, 0.27, ORANGE, light=None)
    # Temperature: 2 thermometers
    for dx, c in ((-0.35, BLUE), (0.35, ORANGE)):
        x = 6.24 + dx
        ax.plot([x, x], [y - 0.4, y + 0.62], color=PALE, lw=7, solid_capstyle='round')
        ax.plot([x, x], [y - 0.4, y + 0.15], color=c, lw=3.5, solid_capstyle='round')
        ax.plot(x, y - 0.5, 'o', ms=11, color=c)
    # Air: a disk with a shell, and light that passes through it
    x = 8.71
    ax.add_patch(plt.Circle((x, y), 0.56, fc='#CDE6F2', lw=0))
    ball(ax, x, y, 0.4, ORANGE, light=None)
    for dy in (0.48, -0.48):
        arrow(ax, (x - 0.95, y + dy), (x + 0.95, y + dy), OCHRE, lw=1.1)
    return fig


if __name__ == '__main__':
    save(make)

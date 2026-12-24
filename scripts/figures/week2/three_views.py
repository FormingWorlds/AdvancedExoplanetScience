"""3 views of a planet: in front of the star, behind the star, next to the star."""

from matplotlib.patches import Arc, FancyBboxPatch

from scripts.figures.common import (
    BLUE,
    GREEN,
    GREY,
    INK,
    ORANGE,
    PALE,
    WIDE,
    arrow,
    ball,
    np,
    plt,
    save,
    sketch,
    star,
)

ROWS = (
    ('1', 'In front: transit', 'Starlight through the edge\nof the atmosphere', ORANGE),
    ('2', 'Behind: eclipse', 'The light of the day side\nis missing for some hours', BLUE),
    (
        '3',
        'Next to the star: direct image',
        'The light of the planet itself,\nwithout the light of the star',
        GREEN,
    ),
)


def icon(ax, n, x, y, color):
    """Draw what we measure: 2 light curves, or an image."""
    if n == '3':
        ax.add_patch(plt.Rectangle((x - 0.72, y - 0.6), 1.44, 1.2, fc=INK, lw=0))
        ax.add_patch(plt.Circle((x - 0.3, y + 0.14), 0.24, fc=GREY, lw=0))
        ax.add_patch(plt.Circle((x + 0.42, y + 0.34), 0.07, fc='white', lw=0))
        text = dict(color='white', ha='center', va='center', fontsize=7, gid='on-fill')
        ax.text(x - 0.16, y - 0.36, 'star, blocked', **text)
        ax.text(x + 0.38, y + 0.06, 'planet', **text)
        return
    t = np.linspace(-1, 1, 200)
    dip = 0.5 * (np.tanh((t + 0.45) / 0.07) - np.tanh((t - 0.45) / 0.07)) / 1.0
    ax.plot(x + 0.6 * t, y + 0.25 - (0.62 if n == '1' else 0.2) * dip, color=color, lw=1.4)


def make():
    """Return the figure."""
    fig, ax = sketch((WIDE[0], 3.3), (0, 10), (0, 5.593))
    cx, cy, r = 1.95, 3.05, 1.55
    ax.add_patch(plt.Circle((cx, cy), r, fc='none', ec=PALE, lw=0.9))
    star(ax, cx, cy, 0.42)
    q = 0.27
    for n, dx, dy, light, color in (
        ('1', 0, -r, 90, ORANGE),
        ('2', 0, r, 270, BLUE),
        ('3', r, 0, 180, GREEN),
    ):
        x, y = cx + dx, cy + dy
        ball(ax, x, y, q, '#8FA3AE', light=light)
        if n == '1':
            for s in (-1, 1):
                a = 180 if s < 0 else 0
                ax.add_patch(Arc((x, y), 2.7 * q, 2.7 * q, theta1=a - 35, theta2=a + 35, color=color, lw=2.6))
        else:
            ax.add_patch(Arc((x, y), 2.7 * q, 2.7 * q, theta1=190, theta2=350, color=color, lw=2.6))
        lx, ly = (x - 0.72, y) if n != '3' else (x + 0.6, y)
        ax.text(lx, ly, n, color=color, ha='center', va='center', fontsize=11, fontweight='medium')
    arrow(ax, (cx, 0.95), (cx, 0.42), color=GREY)
    ax.text(cx, 0.2, 'to us', color=GREY, ha='center', va='center')
    for (n, title, text, color), y in zip(ROWS, (4.65, 2.8, 0.95), strict=True):
        box = FancyBboxPatch((4.35, y - 0.72), 5.45, 1.44, boxstyle='round,pad=0,rounding_size=0.1')
        box.set(fc='none', ec=PALE, lw=0.8)
        ax.add_patch(box)
        icon(ax, n, 5.25, y, color)
        ax.text(6.15, y + 0.4, f'{n}  {title}', color=color, ha='left', va='center', fontweight='medium')
        ax.text(6.15, y - 0.24, text, ha='left', va='center', fontsize=8)
    return fig


if __name__ == '__main__':
    save(make)

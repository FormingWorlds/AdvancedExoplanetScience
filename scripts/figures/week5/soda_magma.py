"""Gas leaves soda when the pressure drops, and magma when it becomes solid (schematic)."""

from scripts.figures.common import BLUE, GREY, INK, arrow, np, plt, save, sketch
from scripts.figures.week5._shared import MAGMA, ROCK, note

SODA = '#D9ECF5'


def dots(ax, x0, x1, y0, y1, n, seed, color=INK, ms=3.2, free=()):
    """Draw n gas particles at random places that do not touch, and not at the positions ``free``."""
    rng, pts = np.random.default_rng(seed), []
    while len(pts) < n:
        p = rng.uniform((x0, y0), (x1, y1))
        if all(np.hypot(*(p - q)) > 0.17 for q in pts) and all(abs(p[0] - f) > 0.13 for f in free):
            pts.append(p)
    ax.plot(*np.array(pts).T, 'o', ms=ms, color=color, zorder=5)


def make():
    """Return the figure."""
    fig, ax = sketch()
    xs, w, low = [0.35, 2.75, 5.45, 7.85], 1.8, 1.25
    heads = ['closed bottle', 'open bottle', 'molten mantle', 'mantle almost solid']
    notes = [
        'high pressure:\nthe gas stays in',
        'low pressure:\nthe gas leaves',
        'much liquid:\nthe gas stays in',
        'very little liquid:\nthe gas leaves',
    ]
    for i, x in enumerate(xs):
        liquid = SODA if i < 2 else MAGMA
        ax.add_patch(plt.Rectangle((x, low), w, 1.75, fc=liquid, lw=0))
        wall = [(x, 3.95), (x, low), (x + w, low), (x + w, 3.95)]
        ax.plot(*np.array(wall).T, color=INK, lw=1.1, zorder=6)
        note(ax, x + w / 2, 4.3, heads[i], color=INK)
        note(ax, x + w / 2, 0.72, notes[i], color=GREY)
    ax.plot([xs[0], xs[0] + w], [3.95, 3.95], color=INK, lw=2.6, solid_capstyle='butt', zorder=6)
    # Soda: more gas above the closed bottle, because its pressure is higher. Most of the
    # gas has left the open bottle. Magma: 17 particles in each container. One ocean of water: 99.8 percent is dissolved in a
    # molten mantle, 99 percent in a half molten one, and 22 percent at 1 percent of melt
    c = '#0A4D6B'
    dots(ax, xs[0] + 0.15, xs[0] + w - 0.15, low + 0.12, 2.88, 15, 1, c)
    dots(ax, xs[0] + 0.15, xs[0] + w - 0.15, 3.12, 3.82, 12, 2, c)
    up = [[x + w * f for f in (0.3, 0.7)] for x in xs]
    dots(ax, xs[1] + 0.15, xs[1] + w - 0.15, low + 0.12, 2.6, 5, 3, c)
    dots(ax, xs[1] + 0.15, xs[1] + w - 0.15, 3.15, 3.95, 3, 4, c, free=up[1])
    dots(ax, xs[2] + 0.15, xs[2] + w - 0.15, low + 0.12, 2.88, 16, 5, 'white')
    dots(ax, xs[2] + 0.15, xs[2] + w - 0.15, 3.15, 3.8, 1, 6, c)
    ax.add_patch(plt.Rectangle((xs[3], low), w, 1.5, fc=ROCK, lw=0, zorder=2))
    note(ax, xs[3] + w / 2, low + 0.75, 'solid rock', color='white', gid='on-fill', zorder=6)
    dots(ax, xs[3] + 0.15, xs[3] + w - 0.15, 2.84, 2.91, 3, 7, 'white', free=up[3])
    dots(ax, xs[3] + 0.15, xs[3] + w - 0.15, 3.15, 3.95, 14, 8, c, free=up[3])
    for i in (1, 3):
        for f in (0.3, 0.7):
            arrow(ax, (xs[i] + w * f, 2.85), (xs[i] + w * f, 3.5), BLUE if i == 1 else INK, lw=1.3)
    note(ax, 2.45, 4.78, 'Soda', fontweight='bold', color=BLUE)
    note(ax, 7.55, 4.78, 'Magma ocean', fontweight='bold', color='#B74B21')
    ax.plot([5.0, 5.0], [0.4, 4.85], color=INK, lw=0.4)
    return fig


if __name__ == '__main__':
    save(make)

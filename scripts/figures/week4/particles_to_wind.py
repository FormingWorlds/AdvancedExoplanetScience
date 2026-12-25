"""Left: a few fast particles leave an atmosphere. Right: the whole upper gas flows out as a wind."""

from scripts.figures.common import BLUE, INK, ORANGE, PALE, arrow, np, plt, save, sketch

R = 1.3  # radius of the planet in the sketch


def planet(ax, x):
    """Draw the upper part of a planet with its centre at the lower edge."""
    ax.add_patch(plt.Circle((x, 0), R, fc=PALE, lw=0, zorder=2))
    ax.text(x, 0.55, 'planet', ha='center', va='center', gid='on-fill', zorder=5)


def arc(ax, x, r, **kw):
    """Draw a part of a circle around the planet."""
    a = np.radians(np.linspace(45, 135, 100))
    ax.plot(x + r * np.cos(a), r * np.sin(a), **kw)


def make():
    """Return the figure."""
    rng = np.random.default_rng(7)
    fig, ax = sketch()
    left, right = 2.5, 7.5
    for x in (left, right):
        planet(ax, x)
    ax.plot([5, 5], [0.2, 4.8], color=PALE, lw=1)
    a, r = np.radians(rng.uniform(5, 175, 420)), R + rng.exponential(0.3, 420)
    ok = (r > R + 0.04) & (r < 2.15)
    ax.scatter(left + r[ok] * np.cos(a[ok]), r[ok] * np.sin(a[ok]), s=3, c=BLUE, lw=0, alpha=0.7)
    arc(ax, left, 2.25, color=INK, lw=0.9, ls=(0, (4, 3)))
    ax.text(0.48, 1.42, 'exobase', ha='center', va='center')
    for deg, length in ((56, 1.2), (93, 1.5), (124, 1.0)):
        u = np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))])
        p = np.array([left, 0]) + 2.3 * u
        ax.plot(*p, 'o', ms=3, color=ORANGE)
        arrow(ax, p, p + length * u, color=ORANGE, lw=1.2)
    ax.text(left, 4.62, 'Particle by particle', ha='center', va='center', weight='medium')
    ax.text(right, 4.62, 'As a wind', ha='center', va='center', weight='medium')
    for deg in np.arange(45, 136, 15):
        u = np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))])
        for r0, dr, w in ((1.4, 0.3, 0.9), (1.8, 0.42, 1.3), (2.42, 0.95, 1.9)):
            q = np.array([right, 0]) + r0 * u
            arrow(ax, q, q + dr * u, color=BLUE if r0 < 2.3 else ORANGE, lw=w)
    arc(ax, right, 2.33, color=INK, lw=0.9, ls=(0, (4, 3)))
    ax.text(5.15, 3.7, 'faster than\nsound', color=ORANGE, va='center')
    ax.text(9.48, 1.05, 'speed\nof sound', ha='center', va='center')
    ax.text(5.5, 0.9, 'slower', color=BLUE, va='center')
    ax.text(0.12, 3.7, 'only the\nfastest leave', color=ORANGE, va='center')
    return fig


if __name__ == '__main__':
    save(make)

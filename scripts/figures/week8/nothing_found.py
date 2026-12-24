"""Upper limit for the fraction of planets with life when a survey finds none.

If a fraction f of the planets has life and the test never misses it, the chance to find
nothing on n planets is (1 - f)^n. The limit at 95 percent is the f for which it is 5 percent.
"""

from scripts.figures.common import BLUE, GREY, INK, ORANGE, SIDE, np, plt, save


def limit(n, confidence=0.95):
    """Return the upper limit of the fraction after ``n`` planets without a sign of life."""
    return 1 - (1 - confidence) ** (1 / np.asarray(n, float))


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=SIDE)
    n = np.linspace(1, 100, 400)
    ax.fill_between(n, 100 * limit(n), 100, color=GREY, alpha=0.18, lw=0)
    ax.plot(n, 100 * limit(n), color=BLUE, lw=2)
    ax.plot(25, 100 * limit(25), 'o', ms=6, color=ORANGE)
    ax.text(28, 21, '25 planets: 11 %', ha='left', va='center', color=ORANGE, fontweight='bold')
    ax.text(58, 66, 'excluded', ha='center', va='center', color=INK)
    ax.set(xlim=(0, 100), ylim=(0, 100), yticks=[0, 25, 50, 75, 100])
    ax.set(xlabel='Planets tested, no sign of life', ylabel='Upper limit for\nplanets with life (%)')
    return fig


if __name__ == '__main__':
    save(make)

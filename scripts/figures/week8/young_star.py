"""Light of a small star of 0.1 solar masses against its age.

The points are read from the curve of the star with 0.1 solar masses in Fig. 8 of
Luger and Barnes (2015), Astrobiology 15, 119: light on a planet that is at the inner
edge of the habitable zone when the star is 5 billion years old, in units of the
light that starts a runaway greenhouse.
"""

from scripts.figures.common import GREY, INK, ORANGE, RED, SIDE, plt, save

AGE = [1, 1.33, 1.78, 2.37, 3.16, 4.22, 5.62, 7.5, 10, 13.3, 17.8, 23.7, 31.6, 42.2]  # million years
# The planet leaves the runaway state after about 800 million years (line below the curves)
AGE += [56.2, 75, 100, 133, 178, 237, 316, 422, 562, 750, 10000]
LIGHT = [81.1, 76.2, 62.2, 49.4, 37.9, 31.2, 25.5, 19.8, 15.6, 12.9, 10.3, 8.5, 6.6, 5.4]
LIGHT += [4.27, 3.52, 2.95, 2.27, 1.87, 1.53, 1.27, 1.11, 1.03, 1.02, 1.0]


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=SIDE)
    ax.axvspan(10, 800, color=ORANGE, alpha=0.16, lw=0)
    ax.axhline(1, color=GREY, lw=0.8, ls=(0, (4, 3)))
    ax.plot(AGE, LIGHT, color=RED, lw=2)
    ax.text(87, 50, 'planet exists,\nbut it is too hot', ha='center', va='center', color=ORANGE)
    ax.text(2800, 3.2, 'in the\nhabitable\nzone', ha='center', va='center', color=INK)
    ax.text(2800, 0.76, 'limit for the planet', ha='center', va='center', color=GREY, fontsize=8)
    ax.set(xscale='log', yscale='log', xlim=(1, 1e4), ylim=(0.6, 120))
    ax.set_xticks([1, 10, 100, 1000, 10000], ['1', '10', '100', '1000', '10,000'])
    ax.set_yticks([1, 10, 100], ['1', '10', '100'])
    ax.set(xlabel='Age of the star (million years)', ylabel='Light of the star (later = 1)')
    return fig


if __name__ == '__main__':
    save(make)

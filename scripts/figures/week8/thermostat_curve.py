"""Schematic: removal of CO2 by rock against CO2 in the air, with a stable and an unstable branch.

Idea: Fig. 10 of Graham and Pierrehumbert (2024), ApJ 970, 32. No scale on the axes.
"""

from scripts.figures.common import GREEN, GREY, INK, ORANGE, SIDE, arrow, np, plt, save


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=SIDE)

    def f(x):
        return 1 - (x - 0.5) ** 2 / 0.25

    a, b = np.linspace(0.02, 0.5, 60), np.linspace(0.5, 0.98, 60)
    ax.plot(a, f(a), color=GREEN, lw=2.2)
    ax.plot(b, f(b), color=ORANGE, lw=2.2, ls=(0, (3, 1.5)))
    s = 0.64  # supply by volcanoes
    p1, p2 = 0.5 - 0.5 * np.sqrt(1 - s), 0.5 + 0.5 * np.sqrt(1 - s)
    ax.axhline(s, color=GREY, lw=0.9)
    ax.text(0.5, s - 0.06, 'supply by volcanoes', ha='center', va='center', color=GREY)
    ax.plot(p1, s, 'o', ms=6, color=GREEN)
    ax.plot(p2, s, '^', ms=6.5, color=ORANGE)
    # Direction in which the CO2 in the air changes
    for x0, x1 in ((0.03, 0.14), (0.44, 0.27), (0.73, 0.57), (0.85, 0.99)):
        arrow(ax, (x0, 0.08), (x1, 0.08), INK, lw=1.1)
    for p in (p1, p2):
        ax.plot([p, p], [0, s], color=GREY, lw=0.6, ls=(0, (2, 2)))
    ax.text(p1, 1.11, 'thermostat\nworks', ha='center', va='center', color=GREEN, fontweight='bold')
    ax.text(p2, 1.11, 'thermostat\nfails', ha='center', va='center', color=ORANGE, fontweight='bold')
    ax.set(xlim=(0, 1.02), ylim=(0, 1.22), xticks=[], yticks=[])
    ax.set(xlabel='CO$_2$ in the air', ylabel='CO$_2$ removal by rock')
    return fig


if __name__ == '__main__':
    save(make)

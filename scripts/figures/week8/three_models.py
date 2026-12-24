"""Three planets with the same mass and radius: ocean of water, ocean of magma, gas-rich.

Idea: Shorttle et al. (2024), ApJ 962, L8, and Fig. 9 and Table 4 of Schmidt et al. (2025),
AJ 170, 298. The thickness of the layers is schematic.
"""

from matplotlib.patches import Wedge

from scripts.figures.common import INK, plt, save, sketch

GAS, WATER, MAGMA, ROCK, IRON, DEEP = '#F1DFB4', '#4DAAD8', '#E2571E', '#A9745A', '#6E747A', '#D9B65C'
MODELS = [
    (
        'Ocean of water',
        [(1.0, GAS, 'thin\nhydrogen'), (0.86, WATER, 'ocean of\nwater'), (0.6, ROCK, 'rock and\niron')],
    ),
    (
        'Ocean of magma',
        [(1.0, GAS, 'thick\nhydrogen'), (0.72, MAGMA, 'ocean of\nmagma'), (0.5, ROCK, 'rock and\niron')],
    ),
    (
        'Gas-rich planet',
        [
            (1.0, GAS, 'gas rich in\nhydrogen'),
            (0.8, DEEP, 'same gas,\nhot and dense'),
            (0.55, ROCK, 'rock and\niron'),
        ],
    ),
]


def make():
    """Return the figure."""
    fig, ax = sketch()
    r, y = 1.3, 2.85
    for i, (name, layers) in enumerate(MODELS):
        x = 1.7 + 3.3 * i
        for q, c, _ in layers:
            ax.add_patch(plt.Circle((x, y), r * q, fc=c, lw=0))
        ax.add_patch(plt.Circle((x, y), r * 0.25, fc=IRON, lw=0))
        ax.add_patch(Wedge((x, y), r, 90, 270, fc=GAS, lw=0, zorder=3))
        ax.add_patch(Wedge((x, y), r, 90, 270, fc=INK, alpha=0.12, lw=0, zorder=3))
        ax.text(x, 4.6, name, ha='center', va='center', fontweight='bold')
        inner = [q for q, _, _ in layers[1:]] + [0.25]
        for j, ((q, _, lab), q1) in enumerate(zip(layers, inner, strict=True)):
            m = (q + q1) / 2 * r
            px = x + 1.1 * (1 - j)
            ax.plot([x + 0.55 * m, px], [y - 0.835 * m, 1.12], color=INK, lw=0.6, zorder=5)
            ax.text(px, 1.02, lab, ha='center', va='top', color=INK, fontsize=7.4, linespacing=1.1)
    ax.text(5.0, 0.22, 'The same mass and the same radius', ha='center', va='center', color='#6E747A')
    return fig


if __name__ == '__main__':
    save(make)

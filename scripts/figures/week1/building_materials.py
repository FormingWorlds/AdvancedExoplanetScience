"""Three planets cut open: rock and metal, much water, and thick hydrogen and helium."""

from matplotlib.patches import Wedge

from scripts.figures.common import INK, plt, save, sketch

IRON, ROCK, WATER, GAS = '#6E747A', '#B74B21', '#4DAAD8', '#F1DFB4'
PLANETS = [
    ('Rock and metal', 1.55, 0.8, [(1.0, ROCK), (0.55, IRON)], ['rock', 'iron']),
    ('Much water', 4.55, 1.15, [(1.0, WATER), (0.7, ROCK), (0.4, IRON)], ['water or ice', 'rock', 'iron']),
    (
        'Thick hydrogen and helium',
        8.0,
        1.6,
        [(1.0, GAS), (0.45, WATER), (0.33, ROCK), (0.17, IRON)],
        ['hydrogen\nand helium', 'water, rock\nand iron'],
    ),
]


def make():
    """Return the figure."""
    fig, ax = sketch()
    for name, x, r, layers, labels in PLANETS:
        y = 2.55
        for q, c in layers:
            ax.add_patch(plt.Circle((x, y), r * q, fc=c, lw=0))
        # The left half is the closed planet
        ax.add_patch(Wedge((x, y), r, 90, 270, fc=layers[0][1], lw=0))
        ax.add_patch(Wedge((x, y), r, 90, 270, fc=INK, alpha=0.12, lw=0))
        ax.text(x, 4.62, name, ha='center', va='center', fontweight='bold')
        n = len(labels)
        for j, lab in enumerate(labels):
            q = (layers[j][0] + (layers[j + 1][0] if j + 1 < len(layers) else 0)) / 2
            if name.startswith('Thick') and j == 1:
                q = 0.22
            i = n - 1 - j  # the inner layer is on the left, so that the lines do not cross
            px = x - 0.75 + 1.5 * i / max(n - 1, 1) if n < 3 else x - 1.05 + 1.1 * i
            ax.plot([x + 0.72 * r * q, px], [y - 0.6 * r * q, 0.78], color=INK, lw=0.6, zorder=5)
            ax.text(px, 0.72, lab, ha='center', va='top', color=INK, fontsize=8)
    return fig


if __name__ == '__main__':
    save(make)

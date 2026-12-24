"""The 8 questions of the course and the terms that pass from 1 week to the next."""

from scripts.figures.common import BLUE, INK, ORANGE, arrow, plt, save, sketch

WEEKS = [
    'What is out there,\nand how do we\nknow?',
    'What can the light\nof a planet tell us?',
    'How do planets\nform?',
    'Which planets lose\ntheir gas?',
    'How do the inside\nand the air change\ntogether?',
    'How does the\ninside of a rocky\nplanet work?',
    'Which rocky planets\nhave air, and how\ndoes it move?',
    'Where can life exist,\nand how could we\nsee it?',
]
TERMS = [
    'transit',
    'composition',
    'hydrogen\nshell',
    'loss of gas',
    'magma\nocean',
    'volcanic\ngas',
    'air of rocky\nplanets',
]


def make():
    """Return the figure."""
    fig, ax = sketch()
    w, h, gap = 1.95, 1.5, 0.66
    for i, q in enumerate(WEEKS):
        row, col = divmod(i, 4)
        x = 0.1 + (w + gap) * (col if row == 0 else 3 - col)
        y = 3.35 - 2.6 * row
        c = ORANGE if i == 0 else BLUE
        ax.add_patch(plt.Rectangle((x, y), w, h, fc='white', ec=c, lw=1.1))
        ax.text(x + 0.12, y + h - 0.24, f'Week {i + 1}', color=c, fontweight='bold', va='center', fontsize=8)
        ax.text(x + 0.12, y + 0.55, q, color=INK, va='center', fontsize=7.4, linespacing=1.15)
        if i == 7:
            break
        if i == 3:
            arrow(ax, (x + w / 2, y), (x + w / 2, y - 2.6 + h), INK)
            ax.text(x + w / 2 + 0.12, y - 0.55, TERMS[i], ha='left', va='center', fontsize=7.4)
            continue
        s = 1 if row == 0 else -1
        x0 = x + w if row == 0 else x
        arrow(ax, (x0, y + 0.5), (x0 + s * gap, y + 0.5), INK)
        ax.text(x0 + s * gap / 2, y - 0.12, TERMS[i], ha='center', va='top', fontsize=7.4, linespacing=1.1)
    return fig


if __name__ == '__main__':
    save(make)

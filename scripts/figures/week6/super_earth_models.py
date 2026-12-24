"""Published answers to one question: are plates more likely on planets larger than Earth?"""

from scripts.figures.common import GREEN, INK, OCHRE, PALE, RED, WIDE, plt, save, sketch
from scripts.figures.week6._shared import label

# Abstracts of the papers
ROWS = [
    ("O'Neill & Lenardic 2007", 'higher pressure makes faults stronger', 'less'),
    ('Korenaga 2010', 'water, not size, makes the shell weak', 'equal'),
    ('Noack & Breuer 2014', 'cool start and stiff deep mantle', 'less'),
    ('Noack & Breuer 2014', 'hot start', 'more'),
]
COLUMNS = {'less': (7.05, RED), 'equal': (8.15, OCHRE), 'more': (9.25, GREEN)}


def make():
    """Return the figure."""
    fig, ax = sketch(WIDE)
    kw = dict(ha='left', fontsize=8.5)
    label(ax, 'Model', (0.2, 4.62), **kw | {'fontweight': 'bold'})
    label(ax, 'Main point', (2.85, 4.62), **kw | {'fontweight': 'bold'})
    for name, (x, c) in COLUMNS.items():
        label(
            ax,
            {'less': 'less\nlikely', 'equal': 'equally\nlikely', 'more': 'more\nlikely'}[name],
            (x, 4.62),
            color=c,
            fontsize=8.5,
            fontweight='bold',
        )
    ax.plot([0.15, 9.85], [4.18, 4.18], color=INK, lw=0.9)
    for i, (paper, text, result) in enumerate(ROWS):
        y = 3.62 - 0.92 * i
        label(ax, paper, (0.2, y), **kw)
        label(ax, text, (2.85, y), **kw)
        x, c = COLUMNS[result]
        ax.add_patch(plt.Circle((x, y), 0.17, fc=c, lw=0))
        ax.plot([0.15, 9.85], [y - 0.46, y - 0.46], color=PALE, lw=0.6)
    return fig


if __name__ == '__main__':
    save(make)

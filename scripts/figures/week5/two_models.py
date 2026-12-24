"""Methods and results of 2 models for water in sub-Neptune atmospheres."""

from scripts.figures.common import BLUE, GREY, INK, ORANGE, PALE, plt, save, sketch
from scripts.figures.week5._shared import note

ROWS = ['When is the\nchemistry solved?', 'Where is\nthe oxygen?', 'Water as part of\nthe atmosphere']
# Werlen et al. 2025, Sections 2 and 3.2, Figs. 2 and 3 (thin: less than 10 % of the planet mass)
# Kimura & Lichtenberg 2026, abstract, Section 3.4 and Fig. 6
MODELS = [
    (
        'Werlen et al. 2025',
        BLUE,
        [
            'once, when the disk is gone\nand all gas has arrived',
            'magma, metal and gas\nshare it in balance',
            'thin atmosphere: often 10 to 90 %\nthick atmosphere: mostly below 10 %',
        ],
    ),
    (
        'Kimura & Lichtenberg 2026',
        ORANGE,
        [
            'step by step, while the gas\nstill arrives from the disk',
            'a fixed store in the magma, used up\nearly above about 3 Earth masses',
            'at the end of the disk: about 15 % of\nthe lower layer at 5 Earth masses',
        ],
    ),
]


def make():
    """Return the figure."""
    fig, ax = sketch()
    edges = [4.0, 2.99, 1.98, 0.97]
    for i, row in enumerate(ROWS):
        y = (edges[i] + edges[i + 1]) / 2
        ax.text(0.15, y, row, va='center', color=GREY)
        ax.plot([0.15, 9.85], [edges[i]] * 2, color=PALE, lw=0.8)
        for x, (_, _, cells) in zip((2.35, 6.2), MODELS, strict=True):
            ax.text(x, y, cells[i], va='center', color=INK)
    for x, (name, c, _) in zip((2.35, 6.2), MODELS, strict=True):
        ax.add_patch(plt.Rectangle((x - 0.1, 4.17), 3.65, 0.55, fc=c, lw=0))
        note(ax, x + 1.725, 4.43, name, color='white', gid='on-fill', fontweight='bold')
    ax.plot([0.15, 9.85], [edges[-1]] * 2, color=PALE, lw=0.8)
    note(ax, 5, 0.52, 'Both models: added hydrogen dilutes the water', fontweight='bold')
    return fig


if __name__ == '__main__':
    save(make)

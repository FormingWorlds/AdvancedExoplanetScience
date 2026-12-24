"""Two models for the growth of Earth and three tests."""

from scripts.figures.common import BLUE, GREY, INK, MIST, ORANGE, PALE, plt, save, sketch

HEAD = [('', INK), ('Collisions of embryos', BLUE), ('Pebbles', ORANGE), ('What the rocks say', INK)]
# Values: Morbidelli et al. 2025 (Abstract, Sect. 2.1, 4, 5), Johansen et al. 2021 and Hopp et al. 2026 (iron)
ROWS = [
    (
        'Test 1:\ngrowth time',
        'tens of\nmillions of years',
        '5 million years,\nthen 1 giant impact',
        'slow growth, or fast\ngrowth and an impact\nthat mixed well',
    ),
    (
        'Test 2: material\nof the outer disk',
        'little, embryos form\nin the inner disk',
        'large, tuned to\nabout 40 percent',
        'estimates: 4 to 43 percent,\nnew data for iron point\nto a low value',
    ),
    ('Test 3:\ngiant impacts', 'several', '1', 'the Moon needs 1,\nhelium and neon\npoint to at least 2'),
]
LEFT, WIDTH = [0.15, 2.25, 4.7, 7.15], [2.0, 2.35, 2.35, 2.7]


def make():
    """Return the figure."""
    fig, ax = sketch()
    for (name, c), x, w in zip(HEAD, LEFT, WIDTH, strict=True):
        ax.text(x + w / 2, 4.62, name, ha='center', va='center', fontweight='bold', color=c)
    for i, row in enumerate(ROWS):
        y = 3.05 - 1.4 * i
        for j, (cell, x, w) in enumerate(zip(row, LEFT, WIDTH, strict=True)):
            color = [None, BLUE, ORANGE, GREY][j]
            if color:
                ax.add_patch(plt.Rectangle((x, y), w, 1.22, fc='white' if j < 3 else MIST, ec=color, lw=0.8))
            ax.text(
                x + w / 2,
                y + 0.61,
                cell,
                ha='center',
                va='center',
                fontsize=8,
                fontweight='bold' if j == 0 else 'normal',
            )
    ax.plot([0.15, 9.85], [4.38, 4.38], color=PALE, lw=0.6)
    return fig


if __name__ == '__main__':
    save(make)

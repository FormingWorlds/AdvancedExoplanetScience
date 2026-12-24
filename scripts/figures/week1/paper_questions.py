"""Abstract of Charbonneau et al. (2000) with the 4 questions to ask of each planet paper."""

from scripts.figures.common import BLUE, DATA, OCHRE, ORANGE, RED, plt, save

# Region of the page in the image, in points: left, top, right, bottom
PAGE = (92, 134, 520, 345)
MARKS = [
    (BLUE, [(111, 225, 514, 237), (150, 252, 319, 264)]),
    (OCHRE, [(436, 278, 512, 290), (96, 291, 256, 303)]),
    (ORANGE, [(96, 304, 406, 317)]),
]
QUESTIONS = [
    (BLUE, 'What is measured?', 'The brightness of the star,\nand 2 dips at the expected times.'),
    (OCHRE, 'What is assumed?', 'The mass and the radius\nof the star.'),
    (ORANGE, 'What is calculated?', 'The radius of the planet\nand the tilt of its orbit.'),
    (RED, 'What would make it wrong?', 'A wrong radius of the star.'),
]


def make():
    """Return the figure."""
    fig = plt.figure(figsize=(5.9, 2.6), layout='none')
    ax = fig.add_axes([0.0, 0.12, 0.64, 0.76])
    x0, y0, x1, y1 = PAGE
    ax.imshow(
        plt.imread(DATA / 'charbonneau_2000_abstract.png'),
        extent=(x0, x1, y1, y0),
        interpolation='antialiased',
    )
    for c, boxes in MARKS:
        for a, b, d, e in boxes:
            ax.add_patch(plt.Rectangle((a, b), d - a, e - b, fc=c, alpha=0.25, lw=0))
    ax.set(xticks=[], yticks=[])
    for side in ax.spines.values():
        side.set(visible=True, color='#CBD2D7')
    for i, (c, question, answer) in enumerate(QUESTIONS):
        y = 0.9 - 0.235 * i
        fig.text(0.665, y, question, color=c, fontweight='bold', va='center')
        fig.text(0.665, y - 0.1 if '\n' in answer else y - 0.075, answer, va='center', fontsize=8)
    return fig


if __name__ == '__main__':
    save(make)

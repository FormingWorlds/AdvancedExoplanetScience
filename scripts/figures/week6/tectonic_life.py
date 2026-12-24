"""The life of an Earth-like planet in one model that starts hot (sketch)."""

from scripts.figures.common import GREY, INK, WIDE, arrow, plt, save, sketch
from scripts.figures.week6._shared import label

# Order of the stages: O'Neill et al. (2016). Their hot runs reach plates at t = 0.3 to 1.0
# (Figs. 5 to 9), where t = 1 is 10 billion years. The lengths are only sketched.
STAGES = [
    (0.5, 1.9, '#741721', 'hot\nfixed lid'),
    (1.9, 4.6, '#B74B21', 'lid that breaks\nfrom time to time'),
    (4.6, 7.9, '#0072A1', 'moving plates'),
    (7.9, 9.4, '#2F4858', 'cold\nfixed lid'),
]


def make():
    """Return the figure."""
    fig, ax = sketch(WIDE)
    for a, b, c, name in STAGES:
        ax.add_patch(plt.Rectangle((a, 2.2), b - a, 1.25, fc=c, lw=0))
        ax.text(
            (a + b) / 2, 2.825, name, color='white', ha='center', va='center', gid='on-fill', fontsize=8.5
        )
    for x, text in ((4.6, 'after about 3 to 10\nbillion years'), (7.9, 'later still')):
        ax.plot([x, x], [3.5, 3.72], color=INK, lw=0.9)
        label(ax, text, (x, 4.12), fontsize=8.5)
    arrow(ax, (0.5, 1.85), (9.8, 1.85), INK, 1)
    label(ax, 'Time after the start (lengths only sketched)', (5.0, 1.45), fontsize=9)
    label(
        ax, 'When the same model starts cold, plates begin to move almost at once.', (5.0, 0.55), color=GREY
    )
    return fig


if __name__ == '__main__':
    save(make)

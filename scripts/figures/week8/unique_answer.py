"""How unique is Earth? One property per week and what we know about it today."""

from scripts.figures.common import GREEN, GREY, INK, OCHRE, PALE, RED, save, sketch

ROWS = [
    ('1', 'Size of Earth', 'common', 'hundreds of such planets are known'),
    ('2', 'Mixture of our air', 'unknown', 'no such spectrum has been measured yet'),
    ('3', 'Growth of small planets', 'common', 'found at many stars'),
    ('4', 'Air that does not escape', 'unknown', 'depends on the star and the mass'),
    ('5', 'Oxygen in the rock', 'unknown', 'it sets the gases, but we have only models'),
    ('6', 'Moving plates', 'rare', 'today only Earth in the solar system'),
    ('7', 'Air on a rocky planet', 'unknown', 'no thick air on TRAPPIST-1 b and c'),
    ('8', 'Stable climate and life', 'unknown', 'one example: Earth'),
]
MARK = {
    'common': ('o', GREEN, 'common'),
    'unknown': ('s', OCHRE, 'not known'),
    'rare': ('^', RED, 'perhaps rare'),
}


def make():
    """Return the figure."""
    fig, ax = sketch()
    for x, name in ((0.2, 'Week'), (1.05, 'Property'), (4.0, 'Answer today'), (6.0, 'Why')):
        ax.text(x, 4.72, name, ha='left', va='center', color=GREY)
    for i, (week, name, key, why) in enumerate(ROWS):
        y = 4.18 - 0.55 * i
        m, c, text = MARK[key]
        ax.plot([0.15, 9.9], [y + 0.275, y + 0.275], color=PALE, lw=0.7, zorder=1)
        ax.text(0.45, y, week, ha='center', va='center', color=INK, fontweight='bold')
        ax.text(1.05, y, name, ha='left', va='center', color=INK, fontweight='bold')
        ax.plot(4.08, y, m, ms=5.5, color=c)
        ax.text(4.28, y, text, ha='left', va='center', color=c)
        ax.text(6.0, y, why, ha='left', va='center', color=INK, fontsize=8)
    return fig


if __name__ == '__main__':
    save(make)

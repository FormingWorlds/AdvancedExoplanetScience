"""Model times until water condenses on Mars, Earth and Venus."""

from scripts.figures.common import GREY, WIDE, plt, save
from scripts.figures.week5._shared import MAGMA, WATER

# Lebrun et al. 2013, abstract: time in million years
TIMES = [('Venus', '0.72 au', 10.0), ('Earth', '1 au', 1.5), ('Mars', '1.52 au', 0.1)]
START, END = 0.01, 100.0


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=(WIDE[0], 2.5))
    for i, (planet, a, t) in enumerate(TIMES):
        ax.barh(i, t - START, left=START, height=0.5, color=MAGMA)
        dry = planet == 'Venus'
        ax.barh(
            i,
            END - t,
            left=t,
            height=0.5,
            fc='white' if dry else WATER,
            ec=WATER,
            hatch='////' if dry else None,
            lw=0.8,
        )
        ax.text(t, i + 0.31, f'{t:g} million years', ha='center', va='bottom')
    ax.text(0.0135, 1, 'before water condenses', va='center', gid='on-fill')
    ax.text(12, 1, 'water ocean', va='center', ha='center', gid='on-fill')
    ax.text(32, 0, 'or no ocean', color='#0072A1', va='center', ha='center', bbox=dict(fc='white', ec='none'))
    ax.set(xscale='log', xlim=(START, END), ylim=(-0.4, 2.75))
    ax.set_xlabel('Time after the last giant impact (million years)')
    ax.set_yticks(range(3), [f'{p}\n{a}' for p, a, _ in TIMES])
    ax.set_xticks([0.01, 0.1, 1, 10, 100], ['0.01', '0.1', '1', '10', '100'])
    ax.tick_params(axis='y', which='both', length=0)
    ax.spines['left'].set_visible(False)
    ax.spines['bottom'].set_color(GREY)
    return fig


if __name__ == '__main__':
    save(make)

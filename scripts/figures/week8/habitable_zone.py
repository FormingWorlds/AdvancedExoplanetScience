"""The habitable zone of the Sun with Venus, Earth and Mars."""

from scripts.figures.common import (
    BLUE,
    GREEN,
    GREY,
    INK,
    OCHRE,
    ORANGE,
    ball,
    plt,
    save,
    sketch,
    solar_system,
    star,
)

EDGES = (0.99, 1.67)  # au, Table 1 of the erratum, ApJ 770, 82, to Kopparapu et al. (2013), ApJ 765, 131


def make():
    """Return the figure."""
    fig, ax = sketch()
    x0, k, y = 0.35, 4.55, 2.7  # 1 au is 4.55 units long
    inner, outer = EDGES
    star(ax, x0 - 0.25, y, 0.6)
    ax.add_patch(
        plt.Rectangle((x0 + k * inner, 1.35), k * (outer - inner), 2.75, fc=GREEN, alpha=0.22, lw=0, zorder=0)
    )
    ax.text(
        x0 + k * (inner + outer) / 2 + 0.1,
        3.8,
        'habitable zone',
        color='#13704C',
        ha='center',
        va='center',
        fontweight='bold',
    )
    ax.text(x0 + k * 0.62, 3.8, 'too much light:\nwater is lost', color=ORANGE, ha='center', va='center')
    ax.text(x0 + k * 1.905, 3.8, 'too little light:\nit freezes', color=BLUE, ha='center', va='center')
    p = solar_system()
    for name, r, c in (('Venus', 0.27, OCHRE), ('Earth', 0.28, BLUE), ('Mars', 0.15, ORANGE)):
        x = x0 + k * p[name]['a_au']
        dx = 0.32 if name == 'Earth' else 0
        ball(ax, x, y, r, c, light=180)
        ax.text(x + dx, y - 0.62, f'{name}\n{p[name]["a_au"]:.2f}', ha='center', va='center', color=INK)
    ax.plot([x0, x0 + k * 2.08], [1.35, 1.35], color=GREY, lw=0.8)
    for d in (0, 0.5, 1, 1.5, 2):
        ax.plot([x0 + k * d] * 2, [1.35, 1.25], color=GREY, lw=0.8)
        ax.text(x0 + k * d, 1.05, f'{d:g}', ha='center', va='center', color=INK, fontsize=8)
    for d in (inner, outer):
        ax.plot([x0 + k * d] * 2, [1.35, 4.35], color='#13704C', lw=0.9, ls=(0, (4, 3)))
        ax.text(x0 + k * d, 4.58, f'{d:.2f} au', ha='center', va='center', color='#13704C')
    ax.text(x0 + k, 0.5, 'Distance from the Sun (au)', ha='center', va='center', color=INK)
    return fig


if __name__ == '__main__':
    save(make)

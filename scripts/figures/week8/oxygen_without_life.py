"""How a planet can collect oxygen without life, in 3 steps.

Idea: Luger and Barnes (2015), Astrobiology 15, 119.
"""

from scripts.figures.common import (
    BLUE,
    GREY,
    INK,
    MIST,
    OCHRE,
    ORANGE,
    PALE,
    RED,
    arrow,
    ball,
    np,
    plt,
    save,
    sketch,
)

OXY = '#B74B21'


def atom(ax, x, y, name, r=0.2, color=BLUE):
    """Draw an atom with its symbol."""
    ax.add_patch(plt.Circle((x, y), r, fc=color, lw=0, zorder=5))
    ax.text(
        x,
        y,
        name,
        ha='center',
        va='center',
        color='white',
        fontsize=7.5,
        fontweight='bold',
        zorder=6,
        gid='on-fill',
    )


def make():
    """Return the figure."""
    fig, ax = sketch()
    titles = ['1  Starlight splits water', '2  Hydrogen escapes', '3  Oxygen stays']
    for i, title in enumerate(titles):
        x = 1.75 + 3.25 * i
        ax.add_patch(plt.Rectangle((x - 1.5, 1.2), 3.0, 3.6, fc='none', ec=PALE, lw=0.9))
        ax.text(x, 4.42, title, ha='center', va='center', fontweight='bold', color=INK)
    # 1: a water molecule and its parts
    s = np.linspace(0, 0.94, 80)
    ax.plot(0.45 + 0.75 * s, 3.85 - 0.75 * s + 0.06 * np.sin(s * 30), color=OCHRE, lw=1.4)
    arrow(ax, (1.17, 3.13), (1.25, 3.05), OCHRE, lw=1.4)
    atom(ax, 1.45, 2.75, 'O', 0.27, OXY)
    atom(ax, 1.15, 2.42, 'H')
    atom(ax, 1.78, 2.42, 'H')
    arrow(ax, (2.05, 2.75), (2.4, 2.75), INK, lw=1.2)
    atom(ax, 2.8, 3.3, 'H')
    atom(ax, 2.8, 2.75, 'O', 0.27, OXY)
    atom(ax, 2.8, 2.2, 'H')
    ax.text(1.75, 1.55, 'high in the air', ha='center', va='center', color=GREY)
    # 2 and 3: the planet
    for x in (5.0, 8.25):
        ax.add_patch(plt.Circle((x, 2.75), 0.98, fc='#F3DACE', lw=0))
        ball(ax, x, 2.75, 0.62, BLUE, light=None)
    for a in np.radians([35, 90, 145, 205, 335]):
        c, q = np.cos(a), np.sin(a)
        arrow(ax, (5.0 + 0.82 * c, 2.75 + 0.82 * q), (5.0 + 1.35 * c, 2.75 + 1.35 * q), INK, lw=1.0)
        atom(ax, 5.0 + 0.8 * c, 2.75 + 0.8 * q, 'H', 0.16)
    ax.text(5.0, 1.55, 'the lightest gas', ha='center', va='center', color=GREY)
    # Pairs of atoms, because the gas is O2
    for a in np.radians([30, 150, 270]):
        for b in (a - 0.2, a + 0.2):
            atom(ax, 8.25 + 0.8 * np.cos(b), 2.75 + 0.8 * np.sin(b), 'O', 0.17, OXY)
    ax.text(8.25, 1.55, 'and becomes O$_2$', ha='center', va='center', color=ORANGE)
    ax.add_patch(plt.Rectangle((0.25, 0.25), 9.5, 0.65, fc=MIST, lw=0))
    ax.text(
        5.0, 0.57, 'Rock and volcanic gas can remove the oxygen again.', ha='center', va='center', color=RED
    )
    return fig


if __name__ == '__main__':
    save(make)

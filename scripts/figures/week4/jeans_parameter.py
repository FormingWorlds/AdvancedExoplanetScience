"""Jeans parameter of hydrogen, helium and oxygen at the exobase of Earth, against temperature."""

from scripts.figures.common import BLUE, GREEN, GREY, INK, ORANGE, SIDE, np, plt, save
from scripts.figures.week4._shared import T_EXO, jeans


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=SIDE)
    # Soft shading, because 'lost easily' has no sharp limit
    for top in np.geomspace(2, 5, 12):
        ax.axhspan(1, top, color=GREY, alpha=0.035, lw=0)
    t = np.linspace(500, 2500, 300)
    for atom, name, c in (('H', 'hydrogen', BLUE), ('He', 'helium', GREEN), ('O', 'oxygen', ORANGE)):
        ax.plot(t, jeans(atom, t), color=c)
        ax.plot(T_EXO, jeans(atom), 'o', ms=5, color=c)
        ax.text(T_EXO + 40, jeans(atom) * 1.16, f'{jeans(atom):.0f}', color=c, va='bottom')
        ax.text(2480, jeans(atom, 2000) * 1.12, name, color=c, ha='right', va='bottom')
    ax.text(560, 1.6, 'lost easily', color=INK, va='center')
    ax.set_yscale('log')
    ax.set_yticks([1, 10, 100], ['1', '10', '100'])
    ax.set(xlim=(500, 2500), ylim=(1, 300), xlabel='Temperature at the exobase (K)', ylabel='Jeans parameter')
    return fig


if __name__ == '__main__':
    save(make)

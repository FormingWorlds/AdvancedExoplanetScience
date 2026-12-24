"""Hydrogen takes oxygen from iron oxide in magma and makes water (schematic)."""

from scripts.figures.common import BLUE, INK, OCHRE, arrow, plt, save, sketch
from scripts.figures.week5._shared import IRON, MAGMA, fade, note

GAS = '#F1DFB4'


def make():
    """Return the figure."""
    fig, ax = sketch()
    left, right, low, mid, top = 0.4, 6.1, 0.35, 2.35, 4.7
    fade(ax, left, right, mid, top, ['#EFD08A', GAS, 'white'])
    ax.add_patch(plt.Rectangle((left, low), right - left, mid - low, fc=MAGMA, lw=0))
    ax.set(xlim=(0, 10), ylim=(0, 5))
    note(ax, 3.25, 4.35, 'Hydrogen gas', fontweight='bold')
    note(ax, 1.35, 0.68, 'Magma', fontweight='bold', color='white', gid='on-fill')
    box = dict(boxstyle='round,pad=0.35', ec='none')
    note(ax, 1.25, 3.35, 'H₂', fontsize=11, bbox=box | dict(fc=OCHRE), color='white')
    note(ax, 1.25, 1.45, 'FeO', fontsize=11, bbox=box | dict(fc='#741721'), color='white')
    ax.plot(2.75, mid, 'o', ms=15, color='white', zorder=4)
    ax.plot(2.75, mid, '*', ms=11, color='#741721', zorder=5)
    arrow(ax, (1.6, 3.15), (2.5, 2.52), INK, lw=1.2)
    arrow(ax, (1.72, 1.6), (2.5, 2.18), INK, lw=1.2)
    note(ax, 4.75, 3.45, 'H₂O', fontsize=11, bbox=box | dict(fc=BLUE), color='white')
    note(ax, 4.95, 1.75, 'H₂O', fontsize=11, bbox=box | dict(fc=BLUE), color='white')
    note(ax, 3.75, 0.8, 'Fe', fontsize=11, bbox=box | dict(fc=IRON), color='white')
    arrow(ax, (3.0, 2.5), (4.35, 3.28), INK, lw=1.2)
    arrow(ax, (3.02, 2.27), (4.5, 1.88), INK, lw=1.2)
    arrow(ax, (2.85, 2.1), (3.55, 1.12), INK, lw=1.2)
    tx = 6.45
    ax.text(tx, 4.15, 'FeO + H₂ → Fe + H₂O', fontsize=10.5, va='center')
    for y, s, c in (
        (3.35, 'A part of the water\ngoes to the gas', BLUE),
        (1.9, 'A part stays dissolved\nin the magma', BLUE),
        (0.8, 'The iron can sink', INK),
    ):
        ax.text(tx, y, s, color=c, va='center')
    return fig


if __name__ == '__main__':
    save(make)

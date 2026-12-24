"""Bulk density of the 8 planets, with the density of 3 materials at low pressure."""

from scripts.figures.common import (
    BLUE,
    GREY,
    INK,
    ORANGE,
    SIDE,
    plt,
    save,
    solar_system,
)

MATERIALS = [('water', 1.0), ('rock', 3.22), ('iron', 7.86)]  # Seager et al. 2007, Table 1


def make():
    """Return the figure."""
    s = solar_system()
    names = sorted(s, key=lambda n: s[n]['density'])
    fig, ax = plt.subplots(figsize=SIDE)
    for i, n in enumerate(names):
        rho = s[n]['density'] / 1000
        ax.barh(i, rho, height=0.62, color=ORANGE if rho > 3 else BLUE)
        ax.text(
            rho + 0.12, i, f'{rho:.1f}', va='center', color=INK, bbox=dict(fc='white', ec='none', pad=0.6)
        )
    for name, rho in MATERIALS:
        ax.axvline(rho, color=GREY, lw=0.8, ls=(0, (4, 3)), zorder=0)
        ax.text(rho, 7.75, name, ha='center', va='bottom', color=GREY)
    ax.set(xlim=(0, 8.6), ylim=(-0.6, 7.7), xlabel='Bulk density (g/cm³)')
    ax.set_yticks(range(8), names)
    ax.tick_params(axis='y', length=0)
    ax.minorticks_off()
    return fig


if __name__ == '__main__':
    save(make)

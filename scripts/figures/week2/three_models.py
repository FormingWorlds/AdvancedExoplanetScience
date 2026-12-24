"""Simulated data of 1 water band and 3 models with different water amount and cloud height."""

from scripts.figures.common import BLUE, INK, OCHRE, ORANGE, SIDE, np, plt, save
from scripts.figures.week2._shared import ERROR, MODELS, WAVES, simulated_data, water_band

STYLE = {
    'A': (BLUE, '-', 2.4, 'A: much water, high cloud'),
    'B': (OCHRE, (0, (3, 1.6)), 1.4, 'B: little water, low cloud'),
    'C': (ORANGE, (0, (1, 1.2)), 1.4, 'C: much water, cloud between A and B'),
}


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=(SIDE[0], 2.9))
    wl = np.linspace(1.08, 1.72, 300)
    base = 2.2
    for name, (color, ls, lw, label) in STYLE.items():
        ax.plot(wl, base + water_band(*MODELS[name], wl), color=color, ls=ls, lw=lw, label=label)
    ax.errorbar(WAVES, base + simulated_data(), ERROR, fmt='o', ms=3.2, color=INK, lw=0.8, zorder=5)
    ax.set(xlim=(1.08, 1.72), ylim=(2.13, 2.385), xlabel='Wavelength (µm)', ylabel='Transit depth (%)')
    ax.legend(loc='upper left', handlelength=2.2)
    return fig


if __name__ == '__main__':
    save(make)

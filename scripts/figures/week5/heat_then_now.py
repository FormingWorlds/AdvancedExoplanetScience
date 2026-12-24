"""Heat loss of bare magma, absorbed sunlight and heat from inside the Earth today."""

from scripts.figures.common import GREY, INK, OCHRE, ORANGE, SIDE, SIGMA, plt, save, solar_system
from scripts.figures.week5._shared import AREA, absorbed

INSIDE = 47e12 / AREA  # 47 TW, Davies & Davies 2010, abstract


def make():
    """Return the figure."""
    sun = absorbed('Earth', solar_system()['Earth']['albedo'])
    bars = [
        ('Bare magma\nat 2000 K', SIGMA * 2000.0**4, ORANGE, '900,000'),
        ('Sunlight that\nEarth absorbs\ntoday', sun, OCHRE, f'{sun:.0f}'),
        ('Heat from\ninside Earth\ntoday', INSIDE, GREY, f'{INSIDE:.2f}'),
    ]
    fig, ax = plt.subplots(figsize=SIDE)
    for i, (_, f, c, label) in enumerate(bars):
        ax.bar(i, f, width=0.6, color=c, bottom=0)
        ax.text(i, f * 1.4, label, ha='center', va='bottom', color=INK)
    ax.set(yscale='log', ylim=(1e-2, 2e7), ylabel='Heat flux (W/m²)')
    ax.set_yticks([1e-2, 1, 1e2, 1e4, 1e6], ['0.01', '1', '100', '10,000', '10⁶'])
    ax.minorticks_off()
    ax.set_xticks(range(3), [b[0] for b in bars])
    ax.tick_params(axis='x', length=0)
    return fig


if __name__ == '__main__':
    save(make)

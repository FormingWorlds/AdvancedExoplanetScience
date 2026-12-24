"""Three interiors that fit the mass and radius of TRAPPIST-1 f within the errors."""

from scripts.figures.common import GREY, WIDE, save, sketch
from scripts.figures.week6._shared import IRON, ROCK, WATER, label, layers, planet

# Agol et al. (2021): Table 9 for the core of 20.1 % by mass and the water of 4.5 %,
# Table 6 for the density of 0.911 of Earth, which is 5.0 g/cm3. With the laws of _shared.py
# the exact radius needs a core of 16 % or 5.6 % water
OXIDISED = '#7E2A3A'


def make():
    """Return the figure."""
    fig, ax = sketch(WIDE)
    a, b = planet(1.039, 0.201), planet(1.039, 0.325 * 0.955, 0.045)
    r, y = 1.18, 2.72
    cases = [
        (1.75, 'Less iron', [(1, ROCK), (a['rc'] / a['r'], IRON)], 'small iron core:\n20 % of the mass'),
        (
            5.0,
            'A layer of water',
            [(1, WATER), (b['rw'] / b['r'], ROCK), (b['rc'] / b['r'], IRON)],
            'interior like Earth,\n4.5 % water on top',
        ),
        (8.25, 'No core', [(1, OXIDISED)], 'all iron is oxidised\nand stays in the mantle'),
    ]
    for x, title, parts, text in cases:
        layers(ax, x, y, r, parts)
        label(ax, title, (x, 4.45), fontsize=9.5, fontweight='bold')
        label(ax, text, (x, 1.03))
        label(ax, '5.0 g/cm³', (x, 0.32), color=GREY, fontsize=9)
    white = dict(color='white', gid='on-fill', fontsize=8.5)
    label(ax, 'iron', (1.75, y), **white)
    label(ax, 'rock', (1.75, y + 0.88), **white)
    label(ax, 'iron', (5.0, y), **white)
    label(ax, 'rock', (5.0, y + 0.82), **white)
    label(ax, 'rock with\niron oxide', (8.25, y), **white)
    ax.plot([3.42, 3.95], [y + 1.02, y + 0.55], color='#4DAAD8', lw=0.8)
    label(ax, 'water', (3.38, y + 1.16), color='#2386B5')
    return fig


if __name__ == '__main__':
    save(make)

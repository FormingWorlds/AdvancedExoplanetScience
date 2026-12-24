"""Energy from the growth of the Earth against the energy that heats and melts rock."""

from scripts.figures.common import BLUE, INK, MEARTH, ORANGE, REARTH, SIDE, G, plt, save
from scripts.figures.week5._shared import C_P, LATENT

# Energy of a uniform sphere that grows from small pieces, per kg
ACCRETION = 3 * G * MEARTH / (5 * REARTH)
WARMING = 2000.0  # K, from cold rock to above its melting temperature at the surface (about 2020 K)
BARS = [
    ('Growth of the\nEarth by impacts', ACCRETION, ORANGE, '38 million'),
    ('Heat rock\nby 2000 K', C_P * WARMING, BLUE, '2.4 million'),
    ('Melt rock', LATENT, BLUE, '0.4 million'),
]


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=SIDE)
    for i, (_, e, c, label) in enumerate(BARS):
        ax.bar(i, e, width=0.6, color=c)
        ax.text(i, e * 1.15, label, ha='center', va='bottom', color=INK)
    ax.set(yscale='log', ylim=(1e5, 1.2e8), ylabel='Energy (joule per kg of planet)')
    ax.set_xticks(range(3), [b[0] for b in BARS])
    ax.tick_params(axis='x', which='both', length=0)
    return fig


if __name__ == '__main__':
    save(make)

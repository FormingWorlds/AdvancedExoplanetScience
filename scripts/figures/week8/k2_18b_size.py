"""Earth, K2-18 b and Neptune at the same scale, with the starlight that they receive.

Radius of K2-18 b: 2.61 Earth radii, Sect. 1 of Madhusudhan et al. (2023), ApJ 956, L13.
Starlight on K2-18 b: 1.005 times that on Earth, NASA Exoplanet Archive, 24 December 2026.
"""

from scripts.figures.common import BLUE, GREY, INK, VIOLET, archive, ball, save, sketch, solar_system


def make():
    """Return the figure."""
    fig, ax = sketch()
    p, a = solar_system(), archive()
    light = 1361 * float(a['pl_insol'][a['pl_name'] == 'K2-18 b'][0])
    far = 1361 / p['Neptune']['a_au'] ** 2
    k, y0 = 0.4, 1.35  # units per Earth radius; all planets stand on 1 line
    ax.plot([0.6, 9.4], [y0, y0], color=GREY, lw=0.7)
    for x, name, r, s, c in (
        (1.5, 'Earth', 1.0, '1361', BLUE),
        (4.35, 'K2-18 b', 2.61, f'about {round(light, -1):.0f}', VIOLET),
        (7.7, 'Neptune', p['Neptune']['r'], f'about {far:.1f}', '#4D8FC4'),
    ):
        ball(ax, x, y0 + r * k, r * k, c, light=180)
        ax.text(
            x,
            y0 + 2 * r * k + 0.28,
            f'{name}: {r:.2g}' + (' Earth radius' if r == 1 else ''),
            ha='center',
            va='center',
            color=INK,
            fontweight='bold',
        )
        ax.text(x, 0.95, s + ' W/m²', ha='center', va='center', color=INK)
    ax.text(4.6, 0.42, 'Light of the star that arrives at the planet', ha='center', va='center', color=GREY)
    return fig


if __name__ == '__main__':
    save(make)

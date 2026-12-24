"""Where 1 Earth ocean of water is while the mantle of the Earth becomes solid."""

from scripts.figures.common import BLUE, GREY, ORANGE, WIDE, np, plt, save
from scripts.figures.week5._shared import AREA, M_MANTLE

S = 524e-6  # mass fraction per bar^0.5, Sossi et al. 2023, Eq. 11
# Water at the surface of the Earth: Way et al. 2016, Section 1
OCEAN, GRAVITY, BAR = 1.4e21, 9.82, 1e5  # kg, m/s2, Pa


def balance(melt):
    """Return the steam pressure in bar and the dissolved part of the water.

    Notes
    -----
    The mass balance ``S M_melt sqrt(p) + 4 pi R^2 p / g = M_water`` is quadratic in ``sqrt(p)``.
    Water in crystals, other gases and trapped melt are ignored.
    """
    a = AREA * BAR / GRAVITY
    b = S * M_MANTLE * np.asarray(melt, float)
    root = (-b + np.sqrt(b**2 + 4 * a * OCEAN)) / (2 * a)
    return root**2, 1 - a * root**2 / OCEAN


def make():
    """Return the figure."""
    fig, (left, right) = plt.subplots(1, 2, figsize=WIDE)
    f = np.logspace(0, -2, 200)
    marks = np.array([1, 0.3, 0.1, 0.03, 0.01])
    for ax, i, c in ((left, 0, ORANGE), (right, 1, BLUE)):
        k = 100 if i else 1
        ax.plot(f * 100, balance(f)[i] * k, color=c)
        ax.plot(marks * 100, balance(marks)[i] * k, 'o', ms=5, color=c, clip_on=False)
        ax.set(xscale='log', xlim=(100, 1), xlabel='Molten part of the mantle (%)')
        ax.set_xticks([100, 30, 10, 3, 1], ['100', '30', '10', '3', '1'])
        ax.minorticks_off()
        for m, dx in zip(marks, (0.86, 1.1, 1.18, 1.22, 1.3), strict=True):
            v = float(balance(m)[i]) * k
            if i == 0:
                label = f'{v:.1g}' if v < 10 else f'{v:.0f}'
                ax.text(m * 100 * dx, v + 11, label, color=c, ha='left' if m == 1 else 'right')
    left.set(ylim=(0, 235), ylabel='Steam in the atmosphere (bar)')
    right.set(ylim=(0, 104), ylabel='Water dissolved in the magma (%)')
    right.text(40, 55, 'time', color=GREY, ha='center')
    right.annotate('', (12, 48), (90, 48), arrowprops=dict(arrowstyle='-|>', color=GREY, lw=1))
    return fig


if __name__ == '__main__':
    save(make)

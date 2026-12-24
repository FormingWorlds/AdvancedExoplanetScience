"""Helpers for the figures of week 6: interior model, layered planets and curved arrows."""

from functools import lru_cache

from matplotlib.patches import FancyArrowPatch, Wedge

from scripts.figures.common import INK, MEARTH, REARTH, G, np, plt

IRON, ROCK, WATER, MAGMA = '#6E747A', '#B74B21', '#4DAAD8', '#F0A33A'
HOT, COLD = '#B02A1C', '#0072A1'

# Upper mantle of Earth in PREM (Dziewonski & Anderson 1981): pressure in GPa, density in kg/m3
UPPER_MANTLE = ([0.0, 7.1, 13.35, 13.36, 23.83], [3380.0, 3436.0, 3543.0, 3724.0, 3992.0])


def _bm2(p, rho0, k0):
    """Return the density for a pressure in Pa, Eq. 1 of Zeng et al. (2016)."""
    x = np.linspace(1, 8, 4000)
    return rho0 * np.interp(p, 1.5 * k0 * (x ** (7 / 3) - x ** (5 / 3)), x)


def density(p, material):
    """Return the density in kg/m3 of iron, rock or water at the pressure ``p`` in Pa.

    Notes
    -----
    Iron and rock: fits to the interior of Earth, Eq. 1 and Section 2 of Zeng et al.
    (2016). Water ice: Table 3 of Seager et al. (2007).
    """
    if material == 'iron':
        return _bm2(p, 7050.0, 201e9)
    if material == 'water':
        return 1460.0 + 0.00311 * p**0.513
    deep = _bm2(p, 3980.0, 206e9)
    return np.where(p < 23.83e9, np.interp(p / 1e9, *UPPER_MANTLE), deep)


@lru_cache(maxsize=None)
def planet(mass, core, water=0.0, n=600):
    """Return radii and pressures of a cold planet with a core, a mantle and a water layer.

    Parameters
    ----------
    mass : float
        Mass in Earth masses.
    core, water : float
        Fractions of the total mass in the iron core and in the water layer.

    Returns
    -------
    dict
        ``r``: radius of the planet, ``rc``: of the core, ``rw``: of the base of
        the water (Earth radii); ``pc``, ``pb``: pressure at the centre and at
        the top of the core (GPa).
    """
    m = np.linspace(0, 1, n + 1) * mass * MEARTH
    mid = (np.arange(n) + 0.5) / n
    layer = np.where(mid < core, 0, np.where(mid < 1 - water, 1, 2))
    p, rho = np.full(n, 1e11), np.full(n, 5500.0)
    for _ in range(200):
        r = np.concatenate([[0], np.cumsum(3 * np.diff(m) / (4 * np.pi * rho))]) ** (1 / 3)
        rm = (0.5 * (r[1:] ** 3 + r[:-1] ** 3)) ** (1 / 3)
        dp = G * 0.5 * (m[1:] + m[:-1]) * np.diff(m) / (4 * np.pi * rm**4)
        new = np.cumsum(dp[::-1])[::-1] - 0.5 * dp
        p = 0.5 * p + 0.5 * new
        old = rho
        rho = np.choose(layer, [density(p, k) for k in ('iron', 'rock', 'water')])
        if np.max(np.abs(rho / old - 1)) < 1e-7:
            break
    a = r / REARTH
    ic, iw = int(round(core * n)), int(round((1 - water) * n))
    return {'r': a[-1], 'rc': a[ic], 'rw': a[iw], 'pc': p[0] / 1e9, 'pb': p[min(ic, n - 1)] / 1e9}


def layers(ax, x, y, r, parts, z=2, start=0, end=360):
    """Draw a planet cut open; ``parts`` holds (outer radius in units of ``r``, colour)."""
    for q, c in parts:
        ax.add_patch(Wedge((x, y), r * q, start, end, fc=c, lw=0, zorder=z))


def bend(ax, a, b, rad=0.3, color=INK, lw=1.4, scale=9, z=6, style='-|>'):
    """Draw a curved arrow from ``a`` to ``b``."""
    ax.add_patch(
        FancyArrowPatch(
            a,
            b,
            connectionstyle=f'arc3,rad={rad}',
            arrowstyle=style,
            color=color,
            lw=lw,
            mutation_scale=scale,
            shrinkA=0,
            shrinkB=0,
            zorder=z,
        )
    )


def polar(x, y, r, angle):
    """Return the point at the distance ``r`` and the angle in degrees."""
    t = np.deg2rad(angle)
    return x + r * np.cos(t), y + r * np.sin(t)


def label(ax, text, at, to=None, color=INK, **kw):
    """Write a label with an optional thin line to the point ``to``."""
    kw = dict(ha='center', va='center', fontsize=8) | kw
    if to is not None:
        ax.plot([at[0], to[0]], [at[1], to[1]], color=INK, lw=0.6, zorder=7)
    ax.text(*at, text, color=color, zorder=8, **kw)


__all__ = [
    'COLD',
    'HOT',
    'IRON',
    'MAGMA',
    'ROCK',
    'WATER',
    'bend',
    'density',
    'label',
    'layers',
    'planet',
    'plt',
    'polar',
]

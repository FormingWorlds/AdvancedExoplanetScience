"""Style, data and saving for the course figures.

Each script ``weekN/<name>.py`` has a function ``make()`` that returns the figure.
Run ``python -m scripts.figures.week1.<name>`` from the repository root to write
``book/figures/week1/<name>.avif``.
"""

from __future__ import annotations

import csv
import inspect
from pathlib import Path

import cmcrameri  # noqa: F401, registers the colour maps of the style
import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib import font_manager  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DATA = HERE / 'data'

# Sizes in inches: beside text on a slide, and across the full slide
SIDE = (4.0, 2.6)
WIDE = (5.9, 2.95)

BLUE, ORANGE, GREEN, VIOLET = '#0072A1', '#B74B21', '#20A976', '#4E2585'
OCHRE, TEAL, RED, GREY = '#BC8D03', '#124F54', '#741721', '#6E747A'
INK, PALE, MIST = '#010305', '#CBD2D7', '#EEF1F3'
STAR = '#F3C451'

# SI values (IAU 2015 nominal solar values, NASA fact sheets for the planets)
G, C_LIGHT, SIGMA = 6.6743e-11, 2.99792458e8, 5.670374e-8
MSUN, RSUN, LSUN, AU = 1.98841e30, 6.957e8, 3.828e26, 1.495978707e11
MEARTH, REARTH = 5.9722e24, 6.371e6
DAY, YEAR = 86400.0, 365.25 * 86400.0


def setup() -> None:
    """Load the lab fonts, if they are installed, and the lab figure style."""
    try:
        import fwl_visual_language

        for f in (Path(fwl_visual_language.__file__).parent / 'fonts' / 'ttf').glob('*.ttf'):
            font_manager.fontManager.addfont(f)
    except ImportError:
        pass
    plt.style.use(HERE / 'fwl-paper.mplstyle')


setup()


def solar_system() -> dict[str, dict[str, float]]:
    """Return the values of the 8 planets, by name.

    Returns
    -------
    dict
        Mass in kg, radius in km, density in kg/m3, Bond albedo, equilibrium
        temperature in K, distance in au, period in days, eccentricity and
        measured temperature in K. ``m`` and ``r`` are in units of Earth.
    """
    with open(DATA / 'solar_system.csv') as f:
        rows = list(csv.DictReader(line for line in f if not line.startswith('#')))
    out = {}
    for row in rows:
        name = row.pop('name')
        v = {k: float(x) for k, x in row.items()}
        out[name] = v | {'m': v['mass_kg'] / MEARTH, 'r': v['radius_km'] / 6371.0}
    return out


def archive() -> dict[str, np.ndarray]:
    """Return the table of confirmed planets of the NASA Exoplanet Archive.

    Returns
    -------
    dict
        One array per column of the ``pscomppars`` table; numbers that are
        missing are NaN.
    """
    with open(DATA / 'exoplanet_archive_2026-12-24.csv') as f:
        rows = list(csv.DictReader(f))
    text = {'pl_name', 'discoverymethod', 'pl_bmassprov'}
    return {k: np.array([r[k] if k in text else float(r[k] or 'nan') for r in rows]) for k in rows[0]}


def mass_measured(a) -> np.ndarray:
    """Return which planets have a mass or minimum mass, not only a limit or an estimate from the radius."""
    return np.isin(a['pl_bmassprov'], ['Mass', 'Msini']) & (a['pl_bmasselim'] == 0)


def sketch(size=WIDE, xlim=(0, 10), ylim=(0, 5)):
    """Return a figure and an empty axis with equal scales, for a sketch."""
    fig = plt.figure(figsize=size, layout='none')
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=xlim, ylim=ylim, aspect='equal')
    ax.axis('off')
    return fig, ax


def star(ax, x, y, r, color=STAR, z=2):
    """Draw a star as a disk with a darker edge."""
    for q in np.linspace(1, 0.02, 90):
        shade = 0.72 + 0.28 * np.sqrt(1 - q**2 * 0.98)
        rgb = np.array(matplotlib.colors.to_rgb(color)) * shade
        ax.add_patch(plt.Circle((x, y), r * q, color=rgb, lw=0, zorder=z))


def ball(ax, x, y, r, color=BLUE, light=180.0, z=3):
    """Draw a planet as a disk with a dark night side; ``light`` is the angle of the star."""
    ax.add_patch(plt.Circle((x, y), r, fc=color, lw=0, zorder=z))
    if light is not None:
        night = matplotlib.patches.Wedge(
            (x, y), r, light + 90, light + 270, fc=INK, alpha=0.45, lw=0, zorder=z
        )
        ax.add_patch(night)


def arrow(ax, a, b, color=INK, lw=1.0, style='-|>', **kw):
    """Draw an arrow from point ``a`` to point ``b``."""
    ax.annotate(
        '',
        b,
        a,
        arrowprops=dict(arrowstyle=style, color=color, lw=lw, shrinkA=0, shrinkB=0, mutation_scale=8, **kw),
    )


def save(make) -> Path:
    """Write the figure of a script to ``book/figures`` as an AVIF file.

    Parameters
    ----------
    make
        The function ``make()`` of the script; its file gives the week and the name.
    """
    src = Path(inspect.getfile(make)).resolve()
    out = ROOT / 'book' / 'figures' / src.parent.name / f'{src.stem}.avif'
    out.parent.mkdir(parents=True, exist_ok=True)
    png = out.with_suffix('.png')
    fig = make()
    fig.savefig(png, dpi=400)
    plt.close(fig)
    to_avif(png, out)
    png.unlink()
    return out


def to_avif(png: Path, out: Path, quality: int = 80) -> None:
    """Convert an image to AVIF with even dimensions, and check the result."""
    from PIL import Image

    with Image.open(png) as im:
        im = im.convert('RGB')
        im.crop((0, 0, im.width // 2 * 2, im.height // 2 * 2)).save(out, quality=quality)
    if b'ftypavif' not in out.read_bytes()[:16]:
        raise RuntimeError(f'{out} is not an AVIF file')


def transit_curve(t, k, b=0.0, T=1.0, u=(0.4, 0.25)):
    """Return the relative brightness of a star during a transit.

    Parameters
    ----------
    t : array
        Time from the centre of the transit, in units of ``T``.
    k : float
        Radius of the planet in units of the radius of the star.
    b : float
        Smallest distance of the 2 centres on the sky, in radii of the star.
    T : float
        Time in which the planet moves over 1 diameter of the star.
    u : tuple
        Coefficients of the darker edge of the star (quadratic law).

    Notes
    -----
    The blocked light is summed on a grid over the disk of the planet.
    """
    g = (np.arange(121) + 0.5) / 121 * 2 - 1
    gx, gy = np.meshgrid(g, g)
    inside = gx**2 + gy**2 <= 1
    gx, gy = gx[inside] * k, gy[inside] * k
    total = np.pi * (1 - u[0] / 3 - u[1] / 6)
    cell = np.pi * k**2 / inside.sum()
    out = []
    for x in np.atleast_1d(t) / T * 2:
        r2 = (x + gx) ** 2 + (b + gy) ** 2
        mu = np.sqrt(np.clip(1 - r2, 0, None))
        light = np.where(r2 < 1, 1 - u[0] * (1 - mu) - u[1] * (1 - mu) ** 2, 0)
        out.append(1 - light.sum() * cell / total)
    return np.array(out)


def rv_amplitude(m_kg, period_s, mstar_kg=MSUN, sini=1.0, e=0.0):
    """Return the velocity amplitude of a star with 1 planet, in m/s."""
    k = (2 * np.pi * G / period_s) ** (1 / 3) * m_kg * sini
    return k / (mstar_kg + m_kg) ** (2 / 3) / np.sqrt(1 - e**2)

"""Temperatures and phase curves of a planet with locked rotation, for the figures of week 7."""

from scripts.figures.common import SIGMA, np

SUNLIGHT = 1361.0  # W/m2 at 1 au
HC_K = 14387.77  # second radiation constant in micrometre K

# Day side: received energy (Earth = 1, NASA Exoplanet Archive), brightness temperature in K
# and its 2 errors. Sources: Kreidberg et al. 2019 (4.5 um), Gillon et al. 2026, Table 1 (15 um),
# Hu et al. 2024 (6.3 to 11.8 um), Teske et al. 2025, Sect. 5 (3 to 5 um, range of 3 analyses).
DAY_SIDES = {
    "TRAPPIST-1 c": (2.214, 369, 23, 23),
    "TRAPPIST-1 b": (4.153, 490, 17, 17),
    "LHS 3844 b": (73.67, 1040, 40, 40),
    "55 Cancri e": (2657.8, 1796, 88, 88),
    "TOI-561 b": (4709.0, 1975, 175, 175),
}


def day_temperature(insolation, f, albedo=0.0):
    """Return the day side temperature in K for the received energy (Earth = 1)."""
    return (f * (1 - albedo) * np.asarray(insolation) * SUNLIGHT / SIGMA) ** 0.25


def eclipse_depth(k, wavelength, t_day, t_star):
    """Return the eclipse depth in ppm for 2 black bodies; ``k`` is the ratio of the radii."""
    return (
        1e6
        * k**2
        * np.expm1(HC_K / wavelength / t_star)
        / np.expm1(HC_K / wavelength / t_day)
    )


def heat(cos_angle, h):
    """Return the emitted heat against the angle from the star, for a part ``h`` that is mixed."""
    return (1 - h) * np.clip(cos_angle, 0, None) + h / 4


def phase_light(phase, h):
    """Return the light of the planet in units of the heat at the point below the star.

    A planet without heat transport follows the law of Lambert, with 2/3 at phase 0.5.
    A planet with full transport has 1/4 at each phase.
    """
    a = np.abs(
        2 * np.pi * (np.asarray(phase) % 1 - 0.5)
    )  # 0 when we see the full day side
    bare = 2 / 3 * (np.sin(a) + (np.pi - a) * np.cos(a)) / np.pi
    return (1 - h) * bare + h / 4


def ring(x, n=1440, turns=60):
    """Return longitude and temperature of gas that a wind carries around the equator.

    Parameters
    ----------
    x : float
        Cooling time divided by the time in which the wind crosses 1 radian.

    Notes
    -----
    Solves x dT/dlon = max(cos lon, 0) - T**4 with implicit steps until it repeats.
    """
    lon = np.arange(n) * 2 * np.pi / n
    step = 2 * np.pi / n / x
    t = 0.7
    out = np.empty(n)
    for _ in range(turns):
        for i, sun in enumerate(np.clip(np.cos(lon), 0, None)):
            new = t
            for _ in range(20):
                new -= (new - t - step * (sun - new**4)) / (1 + 4 * step * new**3)
            t = out[i] = new
    return lon, out

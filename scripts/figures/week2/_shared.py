"""Gas cross sections and a simple model of a transit spectrum for the figures of week 2."""

from __future__ import annotations

import csv
import functools

import numpy as np
from scipy.special import exp1

from scripts.figures.common import DATA, RSUN, G

K_B, M_H = 1.380649e-23, 1.6735e-27  # J/K, kg
MJUP, RJUP = 1.898e27, 7.1492e7  # kg, m (equatorial radius)

# WASP-39 b: 0.28 Jupiter masses, 1.27 Jupiter radii, star of 0.90 solar radii
# (0.895 in Faedi et al. 2011, abstract); 1100 K and a mean particle mass of 2.3 are rounded values
W39 = dict(radius=1.27 * RJUP, rstar=0.90 * RSUN, temp=1100.0)
W39_G = G * 0.28 * MJUP / W39['radius'] ** 2


def scale_height(temp, mu, g):
    """Return the scale height in m."""
    return K_B * temp / (mu * M_H * g)


@functools.cache
def table(name: str) -> dict[str, np.ndarray]:
    """Return the columns of a data file as arrays; text columns stay text."""
    with open(DATA / name) as f:
        rows = list(csv.DictReader(line for line in f if not line.startswith('#')))
    out = {}
    for k in rows[0]:
        try:
            out[k] = np.array([float(r[k]) for r in rows])
        except ValueError:
            out[k] = np.array([r[k] for r in rows])
    return out


def h2_scattering(wl):
    """Return the Rayleigh scattering cross section of H2 in cm2 (MacDonald & Madhusudhan 2017, Eq. 6)."""
    return 5.31e-27 * (np.asarray(wl) / 0.35) ** -4


def transit_depth(sigma, height, radius, rstar, temp, p_cloud=None, p0=10.0):
    """Return the transit depth in percent for an atmosphere of 1 temperature.

    Parameters
    ----------
    sigma : array
        Mean cross section of 1 gas particle at each wavelength, in cm2.
    height, radius, rstar : float
        Scale height, radius of the planet at the pressure ``p0``, radius of the star, in m.
    temp : float
        Temperature in K.
    p_cloud : float, optional
        Pressure of the cloud top in bar; everything below it is opaque.
    p0 : float
        Pressure at the radius of the planet, in bar.

    Notes
    -----
    The optical depth along the edge is sigma n sqrt(2 pi R H), for a radius that is much
    larger than the scale height. The rings of the atmosphere are summed over height.
    """
    n0 = p0 * 1e5 / (K_B * temp)
    z = np.linspace(0, 25 * height, 1500)
    slant = n0 * np.exp(-z / height) * np.sqrt(2 * np.pi * radius * height)
    block = 1 - np.exp(-np.atleast_1d(sigma)[:, None] * 1e-4 * slant)
    if p_cloud is not None:
        block[:, z < height * np.log(p0 / p_cloud)] = 1
    ring = np.trapezoid(block * 2 * (radius + z), z, axis=1)
    return 100 * (radius**2 + ring) / rstar**2


def edge_height(sigma, height, radius, temp, p_cloud):
    """Return the height above the cloud top at which the planet looks opaque, in m.

    Notes
    -----
    For a constant temperature the sum over the rings has the closed form
    H (0.577 + ln t + E1(t)), where t is the optical depth along the edge at the cloud top.
    """
    n = p_cloud * 1e5 / (K_B * temp)
    t = np.atleast_1d(sigma) * 1e-4 * n * np.sqrt(2 * np.pi * radius * height)
    return height * (np.euler_gamma + np.log(t) + exp1(t))


# The simulated example of a retrieval: 1 water band, a cloud, and a free radius of the planet
WAVES = np.linspace(1.1, 1.7, 21)
ERROR = 0.010  # percent
TRUE = (-3.0, -2.2)  # logarithm of the water amount and of the pressure of the cloud top in bar
MODELS = {'A': (-2.0, -3.2), 'B': (-4.0, -1.2), 'C': (-2.0, -2.2)}


def water_band(log_water, log_cloud, wl=WAVES):
    """Return the transit depth in percent, relative to its mean over the measured points."""
    t = table('gas_cross_sections.csv')
    x = 10.0**log_water
    height = scale_height(W39['temp'], 2.3 * (1 - x) + 18 * x, W39_G)

    def depth(w):
        s = x * np.exp(np.interp(w, t['wavelength'], np.log(t['H2O'])))
        z = edge_height(s, height, W39['radius'], W39['temp'], 10.0**log_cloud)
        return 100 * 2 * W39['radius'] * z / W39['rstar'] ** 2

    return depth(wl) - depth(WAVES).mean()


def simulated_data():
    """Return the simulated points: the true model with random noise, minus the mean."""
    y = water_band(*TRUE) + np.random.default_rng(2).normal(0, ERROR, WAVES.size)
    return y - y.mean()


def misfit(log_water, log_cloud):
    """Return chi squared of 1 model; the mean depth is free, because the radius is unknown."""
    return float((((simulated_data() - water_band(log_water, log_cloud)) / ERROR) ** 2).sum())


def posterior(n=281):
    """Return the 2 axes and the probability on a grid, with an equal prior for each cell."""
    lw, lc = np.linspace(-5, -1, n), np.linspace(-5, 0, n)
    chi = np.array([[misfit(a, b) for a in lw] for b in lc])
    p = np.exp(-0.5 * (chi - chi.min()))
    return lw, lc, p / p.sum()

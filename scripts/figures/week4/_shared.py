"""Values and formulas that several figures of week 4 share."""

from scripts.figures.common import AU, LSUN, MEARTH, REARTH, YEAR, G, np

K_B, AMU = 1.380649e-23, 1.66053907e-27  # CODATA 2018
MJUP, RJUP = 1.89813e27, 7.1492e7  # IAU 2015, equatorial radius
MASS = {'H': 1.008, 'He': 4.0026, 'O': 15.999}  # atomic mass units

T_EXO = 1000.0  # K, gas near the exobase of Earth
R_EXO = REARTH + 5e5  # m, exobase of Earth at a height of 500 km

# The 2 planets of the example: mass (kg) and radius (m)
SUB_NEPTUNE = (5 * MEARTH, 2.5 * REARTH)
HOT_JUPITER = (0.73 * MJUP, 1.39 * RJUP)  # HD 209458 b, NASA Exoplanet Archive

# X-ray and UV light at 0.1 au from a star that emits 0.001 of the light of the Sun (W/m2)
F_XUV = 1e-3 * LSUN / (4 * np.pi * (0.1 * AU) ** 2)


def thermal_speed(atom, temp=T_EXO):
    """Return the most probable speed of an atom in km/s."""
    return np.sqrt(2 * K_B * temp / (MASS[atom] * AMU)) / 1e3


def escape_velocity(mass, radius):
    """Return the escape velocity in km/s."""
    return np.sqrt(2 * G * mass / radius) / 1e3


def jeans(atom, temp=T_EXO, mass=MEARTH, radius=R_EXO):
    """Return the Jeans parameter of an atom."""
    return G * mass * MASS[atom] * AMU / (K_B * temp * radius)


def lost_percent(mass, radius, efficiency=0.1, years=1e8):
    """Return the part of the planet mass that the energy limit removes, in percent."""
    rate = efficiency * np.pi * F_XUV * radius**3 / (G * mass)
    return 100 * rate * years * YEAR / mass

"""Simple model of the light that Earth sends back, with the bands of 4 gases.

Model: a smooth curve multiplied with exp(-tau) of Gaussian bands. The smooth curve and
the depths follow the simulated spectrum in Fig. 5 of Meadows et al. (2018), Astrobiology
18, 630 (read by eye), which ends at 2.0 micrometres. Its bands of CO2 are left out.
Positions of O2, O3 and H2O: the same paper. Position of CH4: the labels in Fig. 4 of
Glidden et al. (2025), ApJ 990, L53.
"""

from scripts.figures.common import BLUE, GREEN, INK, ORANGE, VIOLET, WIDE, np, plt, save

# Gas: centre and width in micrometres, optical depth in the centre
BANDS = {
    'O$_3$': (VIOLET, [(0.60, 0.045, 0.22)]),
    'O$_2$': (ORANGE, [(0.69, 0.006, 0.18), (0.76, 0.008, 0.80), (1.27, 0.012, 0.18)]),
    'H$_2$O': (
        BLUE,
        [
            (0.72, 0.010, 0.15),
            (0.82, 0.015, 0.15),
            (0.95, 0.025, 0.80),
            (1.14, 0.030, 0.95),
            (1.42, 0.045, 2.3),
            (1.87, 0.065, 2.6),
        ],
    ),
    'CH$_4$': (GREEN, [(1.7, 0.03, 0.12)]),
}
SMOOTH = [(0.30, 0.172), (0.35, 0.170), (0.45, 0.143), (0.55, 0.125), (0.75, 0.125), (1.05, 0.127)]
SMOOTH += [(1.25, 0.118), (1.60, 0.083), (2.2, 0.050)]


def spectrum(w):
    """Return the reflected part of the sunlight at the wavelengths ``w`` in micrometres, with the highest value 1."""
    x, y = np.array(SMOOTH).T
    f = np.interp(w, x, y) / 0.1666
    tau = 6 / (1 + np.exp((w - 0.318) / 0.006))  # O3 blocks the ultraviolet light
    for _, bands in BANDS.values():
        for c, s, t in bands:
            tau = tau + t * np.exp(-0.5 * ((w - c) / s) ** 2)
    return f * np.exp(-tau)


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=WIDE)
    w = np.linspace(0.3, 2.0, 3000)
    ax.plot(w, spectrum(w), color=INK, lw=1.2)
    place = {
        'O$_3$': [(0.41, 0.35), (0.585, 0.48)],
        'O$_2$': [(0.69, 0.9), (0.775, 0.24), (1.27, 0.86)],
        'H$_2$O': [(0.95, 0.24), (1.14, 0.18), (1.405, 0.42), (1.87, 0.33)],
        'CH$_4$': [(1.71, 0.52)],
    }
    for gas, (c, _) in BANDS.items():
        for x, y in place[gas]:
            ax.text(x, y, gas, color=c, ha='center', va='center', fontweight='bold')
    # Pointer from the lower label to the steep edge of ozone in the ultraviolet
    ax.plot([0.335, 0.375], [0.35, 0.35], color=BANDS['O$_3$'][0], lw=0.7)
    # Pointers to the two weak bands of O2
    ax.plot([0.69, 0.69], [0.70, 0.84], color=ORANGE, lw=0.7)
    ax.plot([1.27, 1.27], [spectrum(np.array([1.27]))[0] + 0.03, 0.80], color=ORANGE, lw=0.7)
    ax.plot([0.4, 0.75], [1.1, 1.1], color=INK, lw=0.8)
    ax.text(0.575, 1.17, 'visible light', ha='center', va='center', color=INK)
    ax.text(1.4, 1.17, 'near infrared', ha='center', va='center', color=INK)
    ax.set(xlim=(0.28, 2.02), ylim=(0, 1.25), yticks=[0, 0.5, 1])
    ax.set(xlabel='Wavelength (micrometres)', ylabel='Reflected part of\nthe sunlight (highest = 1)')
    return fig


if __name__ == '__main__':
    save(make)

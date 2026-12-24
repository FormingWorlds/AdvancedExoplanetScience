"""The water band in the light of the planet: a dip or a peak, for 2 temperature profiles."""

from scripts.figures.common import BLUE, C_LIGHT, GREY, RED, WIDE, np, plt, save
from scripts.figures.week2._shared import K_B, M_H, table

H_PLANCK = 6.62607015e-34
G_PLANET, WATER = 9.4, 5e-4  # gravity of HD 209458 b in m/s2, water amount of a gas like the Sun


def planck(wl, temp):
    """Return the brightness of a black body (wavelength in micrometres, SI units)."""
    x = wl * 1e-6
    return 2 * H_PLANCK * C_LIGHT**2 / x**5 / np.expm1(H_PLANCK * C_LIGHT / (x * K_B * temp))


def level(wl):
    """Return the pressure in bar from which the light comes; below 1 bar hydrogen is opaque."""
    t = table('gas_cross_sections.csv')
    s = np.exp(np.interp(wl, t['wavelength'], np.log(t['H2O']))) * 1e-4 * WATER
    return 1 / (1 + s / (2.3 * M_H * G_PLANET) * 1e5)


def make():
    """Return the figure."""
    wl, z = np.linspace(1.1, 1.7, 240), np.linspace(0, 4, 100)
    fig, axes = plt.subplots(2, 2, figsize=(WIDE[0], 3.3), width_ratios=[1, 1.9])
    cases = ((1650, -90, BLUE, 'falls with height', 'dip'), (1350, 90, RED, 'rises with height', 'peak'))
    for (ax, bx), (base, slope, color, word, name) in zip(axes, cases, strict=True):
        ax.plot(base + slope * z, z, color=color)
        ax.set(xlim=(1200, 1800), ylim=(0, 4), xticks=[], yticks=[], ylabel='Height')
        ax.set_title(f'Temperature {word}', fontsize=8.5)
        glow = planck(wl, base + slope * -np.log10(level(wl)))
        flat = planck(wl, base + slope * -np.log10(level(np.array([1.28])))[0])
        top = max(glow.max(), flat.max())
        bx.plot(wl, flat / top, color=GREY, lw=0.9, ls=(0, (4, 3)))
        bx.plot(wl, glow / top, color=color)
        bx.set(xlim=(1.1, 1.7), ylim=(0, 1.12), yticks=[], ylabel='Brightness')
        i = abs(wl - 1.41).argmin()
        dy = -0.17 if name == 'dip' else 0.14
        bx.text(1.42, glow[i] / top + dy, f'water: {name}', color=color, ha='center', va='center')
        bx.text(1.69, 0.12, 'dashed: 1 temperature at all heights', color=GREY, ha='right', va='center')
    axes[1, 0].set_xlabel('Temperature')
    axes[1, 1].set_xlabel('Wavelength (µm)')
    axes[0, 1].set_xticklabels([])
    return fig


if __name__ == '__main__':
    save(make)

"""Absorption strength of 4 gases against wavelength."""

from scripts.figures.common import BLUE, GREEN, GREY, ORANGE, VIOLET, WIDE, np, plt, save
from scripts.figures.week2._shared import table

GASES = (
    ('H2O', 'water', BLUE),
    ('CO2', 'carbon\ndioxide', ORANGE),
    ('CH4', 'methane', GREEN),
    ('CO', 'carbon\nmonoxide', VIOLET),
)


def make():
    """Return the figure."""
    t = table('gas_cross_sections.csv')
    wl = t['wavelength']
    fig, axes = plt.subplots(4, 1, figsize=(WIDE[0], 3.3), sharex=True, sharey=True)
    for ax, (key, name, color) in zip(axes, GASES, strict=True):
        y = np.clip(t[key + '_mean'], 1e-26, None)
        ax.fill_between(wl, 1e-26, y, color=color, alpha=0.35, lw=0)
        ax.plot(wl, y, color=color, lw=0.9)
        ax.set(xscale='log', yscale='log', xlim=(0.5, 12), ylim=(1e-26, 1e-17))
        ax.set_yticks([1e-25, 1e-22, 1e-19])
        ax.minorticks_off()
        ax.axvline(4.3, color=GREY, lw=0.7, ls=(0, (4, 3)), zorder=0)
        ax.text(1.02, 0.5, name, color=color, transform=ax.transAxes, ha='left', va='center')
    ticks = [0.5, 1, 2, 3, 4.3, 6, 8, 12]
    axes[-1].set_xticks(ticks, [f'{x:g}' for x in ticks])
    axes[-1].set_xlabel('Wavelength (µm)')
    fig.supylabel('Absorption strength (cm² per molecule)', fontsize=9)
    return fig


if __name__ == '__main__':
    save(make)

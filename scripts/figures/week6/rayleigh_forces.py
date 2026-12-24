"""A warm blob of rock: buoyancy against viscosity and loss of heat, with the symbols of Ra."""

from scripts.figures.common import BLUE, GREY, INK, WIDE, arrow, np, plt, save, sketch
from scripts.figures.week6._shared import COLD, HOT, bend, label


def make():
    """Return the figure."""
    fig, ax = sketch(WIDE)
    ax.add_patch(plt.Rectangle((2.95, 0.35), 4.1, 4.3, fc='#F6E4DA', lw=0))
    x, y = 5.0, 2.2
    for q in np.linspace(1, 0.05, 30):
        ax.add_patch(
            plt.Circle(
                (x, y),
                0.85 * q,
                fc=(0.86 - 0.17 * (1 - q), 0.42 - 0.25 * (1 - q), 0.30 - 0.19 * (1 - q)),
                lw=0,
            )
        )
    label(ax, 'warm\nrock', (x, y), color='white', gid='on-fill', fontsize=9.5)
    arrow(ax, (x, y + 0.95), (x, y + 2.15), HOT, lw=3)
    # Viscosity: the rock around it resists
    for s in (-1, 1):
        bend(ax, (x + s * 1.5, y + 0.95), (x + s * 1.5, y - 0.95), -0.25 * s, INK, 1.6)
        for a in (-25, -60):
            t = np.deg2rad(a if s > 0 else 180 - a)
            p, q = 0.95, 1.42
            arrow(
                ax,
                (x + p * np.cos(t), y + p * np.sin(t)),
                (x + q * np.cos(t), y + q * np.sin(t)),
                COLD,
                lw=1.2,
            )
    # The 3 effects with their symbols
    label(ax, 'Buoyancy drives', (1.45, 4.3), color=HOT, fontsize=9.5, fontweight='bold')
    label(ax, r'density $\rho$', (1.45, 3.72), fontsize=9)
    label(ax, r'gravity $g$', (1.45, 3.27), fontsize=9)
    label(ax, r'expansion $\alpha$', (1.45, 2.82), fontsize=9)
    label(ax, r'difference $\Delta T$', (1.45, 2.37), fontsize=9)
    label(ax, r'depth $D$', (1.45, 1.92), fontsize=9)
    label(ax, 'Viscosity resists', (8.55, 4.3), color=INK, fontsize=9.5, fontweight='bold')
    label(ax, r'viscosity $\eta$', (8.55, 3.72), fontsize=9)
    label(ax, 'Heat leaks out', (8.55, 2.1), color=BLUE, fontsize=9.5, fontweight='bold')
    label(ax, r'diffusivity $\kappa$', (8.55, 1.52), fontsize=9)
    label(ax, 'cooler, denser rock', (5.0, 0.62), color=GREY, fontsize=9)
    return fig


if __name__ == '__main__':
    save(make)

"""Energy balance of Earth, and its temperature without and with the greenhouse effect."""

from scripts.figures.common import BLUE, INK, OCHRE, ORANGE, RED, arrow, ball, np, plt, save, sketch

S0, SIGMA_SB = 1361.0, 5.670374e-8  # sunlight at Earth in W/m2


def temperature(albedo=0.3):
    """Return the equilibrium temperature of Earth in K."""
    return (S0 * (1 - albedo) / 4 / SIGMA_SB) ** 0.25


def make():
    """Return the figure."""
    fig, ax = sketch()
    x, y, r = 3.15, 2.35, 0.95
    ball(ax, x, y, r, BLUE, light=180)
    for dy in (-0.6, -0.2, 0.2, 0.6):
        arrow(ax, (0.3, y + dy), (x - np.sqrt(r**2 - dy**2) - 0.05, y + dy), OCHRE, lw=1.3)
    ax.text(0.3, y + 1.0, 'absorbed\nsunlight', color=OCHRE, ha='left', va='center')
    for a in np.radians([-70, -30, 10, 50, 90, 125]):
        c, s = np.cos(a), np.sin(a)
        arrow(ax, (x + 1.05 * r * c, y + 1.05 * r * s), (x + 1.7 * r * c, y + 1.7 * r * s), RED, lw=1.1)
    ax.text(x, 4.45, 'emitted heat', color=RED, ha='center', va='center')
    # Bars from 0 K, scale 0.0108 units per K
    k, y0 = 0.0108, 0.75
    t = temperature()
    ax.plot([5.75, 9.7], [y0, y0], color=INK, lw=0.8)
    for xb, temp, c, name in (
        (6.65, t, BLUE, 'without a\ngreenhouse effect'),
        (8.75, 288.0, ORANGE, 'real mean\nsurface'),
    ):
        h = temp * k
        ax.add_patch(plt.Rectangle((xb - 0.55, y0), 1.1, h, fc=c, lw=0))
        ax.text(xb, y0 + h + 0.25, f'{temp:.0f} K', ha='center', va='center', color=c, fontweight='bold')
        ax.text(xb, y0 - 0.38, name, ha='center', va='center', color=INK, fontsize=8, linespacing=1.1)
    ax.plot([6.1, 9.7], [y0 + t * k] * 2, color=INK, lw=0.9, ls=(0, (4, 3)), zorder=4)
    ax.text(5.65, y0 + 0.02, '0 K', ha='right', va='center', color=INK, fontsize=8)
    ax.text(7.7, 4.45, '33 K warmer: greenhouse effect', ha='center', va='center', color=INK)
    return fig


if __name__ == '__main__':
    save(make)

"""From a line in the spectrum that moves to a velocity curve."""

from scripts.figures.common import BLUE, GREY, RED, WIDE, np, plt, save

COLORS = [BLUE, GREY, RED, GREY]


def make():
    """Return the figure."""
    fig, (ax, bx) = plt.subplots(1, 2, figsize=WIDE, width_ratios=[1, 1.25])
    x = np.linspace(-1, 1, 400)
    v = [-1, 0, 1, 0]
    for i, c in enumerate(COLORS):
        base = 3 - i
        ax.plot(x, base + 0.72 - 0.6 * np.exp(-(((x - 0.22 * v[i]) / 0.16) ** 2)), color=c)
        ax.text(-0.98, base + 0.86, f'time {i + 1}', color=c, va='center', fontsize=8)
    ax.axvline(0, color=GREY, lw=0.6, ls=(0, (4, 3)), zorder=0)
    ax.set(xlim=(-1, 1), ylim=(0, 4), xticks=[], yticks=[], xlabel='Wavelength, from blue to red')
    ax.set_ylabel('Brightness')
    t = np.linspace(0, 1.25, 300)
    bx.axhline(0, color=GREY, lw=0.6, ls=(0, (4, 3)), zorder=0)
    bx.plot(t, -12.5 * np.cos(2 * np.pi * t), color='#010305', lw=1.2)
    for i, c in enumerate(COLORS):
        bx.plot(i / 4, 12.5 * v[i], 'o', ms=6, color=c)
        dx, dy = [(0.05, -1.5), (0.05, -2.0), (0.0, 2.6), (0.05, 2.0)][i]
        bx.text(
            i / 4 + dx,
            12.5 * v[i] + dy,
            f'time {i + 1}',
            color=c,
            va='center',
            ha='left' if dx else 'center',
            fontsize=8,
        )
    bx.set(
        xlim=(-0.05, 1.25),
        ylim=(-17, 17),
        xlabel='Time, in orbital periods',
        ylabel='Velocity of the star (m/s)',
    )
    bx.set_xticks([0, 0.25, 0.5, 0.75, 1], ['0', '0.25', '0.5', '0.75', '1'])
    return fig


if __name__ == '__main__':
    save(make)

"""Temperature against height for little and for much greenhouse gas (schematic)."""

from scripts.figures.common import BLUE, GREY, ORANGE, SIDE, arrow, np, plt, save

T_OUT, LAPSE, TOP = 255.0, 6.5, 12.0  # K, K per km, km


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=SIDE)
    for z, c, name in ((2.0, BLUE, 'little gas'), (8.0, ORANGE, 'much gas')):
        ts = T_OUT + LAPSE * z
        h = np.array([0, TOP])
        ax.plot(ts - LAPSE * h, h, color=c)
        ax.plot(T_OUT, z, 'o', ms=7, color=c, clip_on=False)
        ax.plot(ts, 0, 's', ms=6, color=c, clip_on=False, zorder=5)
        ax.text(ts + 3, 0.55, f'{ts:.0f} K', color=c, va='center')
        ax.text(T_OUT + 5, z + 0.75, name, color=c)
    ax.axvline(T_OUT, color=GREY, lw=0.8, ls=(0, (4, 3)), zorder=0)
    ax.text(T_OUT - 2, 11.3, '255 K', color=GREY, ha='right', va='center')
    arrow(ax, (T_OUT, 2.6), (T_OUT, 7.3), GREY, lw=1.2)
    ax.text(229, 3.6, 'the heat leaves\nfrom higher up', color=GREY, ha='right', va='center')
    ax.set(xlim=(195, 330), ylim=(0, TOP), xlabel='Temperature (K)', ylabel='Height (km)')
    ax.minorticks_off()
    return fig


if __name__ == '__main__':
    save(make)

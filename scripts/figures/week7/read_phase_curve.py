"""A phase curve with the 4 quantities that we read from it, and the side that we see."""

from matplotlib.patches import Ellipse

from scripts.figures.common import BLUE, GREY, INK, ORANGE, STAR, np, plt, save


def face(ax, phase, offset):
    """Draw the side that we see at an orbital phase, with the hot spot ``offset`` degrees east."""
    ax.set(xlim=(-1.05, 1.05), ylim=(-1.05, 1.05), aspect='equal')
    ax.axis('off')
    centre = (0.5 - phase) * 360  # longitude in the middle of the disk, 0 below the star
    ax.add_patch(plt.Circle((0, 0), 1, fc='#5F2712', lw=0))
    lat = np.radians(np.linspace(-90, 90, 91))
    west, east = (np.sin(np.radians(np.clip(lon - centre, -90, 90))) for lon in (-90, 90))
    ax.fill_betweenx(np.sin(lat), west * np.cos(lat), east * np.cos(lat), color=ORANGE, lw=0)
    away = np.radians(offset - centre)
    if np.cos(away) > 0:
        spot = Ellipse((0.92 * np.sin(away), 0), 0.6 * np.cos(away), 0.6, fc=STAR, lw=0)
        ax.add_patch(spot)


def make():
    """Return the figure; the curve is a cosine with a peak at phase 0.41."""
    fig, ax = plt.subplots(figsize=(4.4, 3.2))
    peak, mean, half = 0.41, 0.6, 0.3
    p = np.linspace(0, 1.06, 2121)
    y = mean + half * np.cos(2 * np.pi * (p - peak))
    seen = np.where(np.abs(p - 0.5) < 0.03, 0, y)
    ax.plot(p, seen, color=BLUE, zorder=3)
    ax.axhline(0, color=GREY, lw=0.6, ls=(0, (4, 3)), zorder=0)
    top, low = mean + half, mean - half

    def both(a, b, c):
        ax.annotate(
            '',
            b,
            a,
            arrowprops=dict(
                arrowstyle='<|-|>',
                color=c,
                lw=1,
                shrinkA=0,
                shrinkB=0,
                mutation_scale=7,
            ),
        )

    day = mean + half * np.cos(2 * np.pi * (0.5 - peak))
    both((0.45, 0.01), (0.45, day), ORANGE)
    ax.text(0.43, 0.145, 'eclipse depth:\nday side', color=ORANGE, ha='right', va='center')
    # The night side faces us at phase 1, a little after the minimum
    night = mean + half * np.cos(2 * np.pi * (1 - peak))
    both((1, 0.01), (1, night - 0.015), INK)
    ax.text(0.98, 0.13, 'night side', ha='right', va='center')
    ax.plot([0, peak + 0.53], [low, low], color=GREY, lw=0.6)
    both((0.2, low + 0.01), (0.2, top - 0.01), '#4E2585')
    ax.plot([0.17, peak], [top, top], color=GREY, lw=0.6)
    ax.text(0.18, 0.79, 'amplitude', color='#4E2585', ha='right', va='center')
    ax.plot([peak, peak], [top, 1.09], color=GREY, lw=0.6)
    ax.plot([0.5, 0.5], [0.86, 1.09], color=GREY, lw=0.6)
    both((peak, 1.05), (0.5, 1.05), '#741721')
    ax.text(0.52, 1.05, 'shift of the peak', color='#741721', ha='left', va='center')
    for phase in (0.25, peak, 0.59, 0.75):
        face(
            ax.inset_axes([phase - 0.045, 1.15, 0.09, 0.17], transform=ax.transData),
            phase,
            360 * (0.5 - peak),
        )
    ax.text(0.17, 1.235, 'side that\nwe see', color=GREY, ha='right', va='center')
    ax.set(xlim=(0, 1.06), ylim=(-0.05, 1.33), yticks=[0])
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1], ['0', '0.25', '0.5', '0.75', '1'])
    ax.set(xlabel='Orbital phase', ylabel='Light of the planet')
    return fig


if __name__ == '__main__':
    save(make)

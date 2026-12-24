"""Temperature against height: the measured profile of Earth, and 2 simple profiles of a hot giant."""

from scripts.figures.common import BLUE, GREY, RED, WIDE, np, plt, save

# U.S. Standard Atmosphere 1976, NASA-TM-X-74335: geopotential height in km and temperature in K at the layer limits
EARTH = np.array(
    [
        (0, 288.15),
        (11, 216.65),
        (20, 216.65),
        (32, 228.65),
        (47, 270.65),
        (51, 270.65),
        (71, 214.65),
        (84.852, 186.95),
    ]
)
RADIUS = 6356.766  # km, the radius of Earth in this standard


def make():
    """Return the figure."""
    fig, (ax, bx) = plt.subplots(1, 2, figsize=WIDE)
    # Geometric height from geopotential height
    height = RADIUS * EARTH[:, 0] / (RADIUS - EARTH[:, 0])
    ax.axhspan(height[2], height[4], color=BLUE, alpha=0.1, lw=0)
    ax.plot(EARTH[:, 1], height, color=BLUE)
    ax.set(xlim=(170, 330), ylim=(0, 88), xlabel='Temperature (K)', ylabel='Height (km)', title='Earth')
    ax.text(327, 35, 'ozone absorbs\nultraviolet light', color=BLUE, ha='right', va='center')
    ax.text(327, 11, 'warm ground', color=GREY, ha='right', va='center')

    z = np.linspace(0, 1, 200)
    fall = 0.35 + 0.55 * np.exp(-z / 0.28)
    rise = fall + 0.5 / (1 + np.exp(-(z - 0.68) / 0.06))
    bx.plot(fall, z, color=BLUE)
    bx.plot(rise, z, color=RED, ls=(0, (5, 2)))
    bx.set(xlim=(0.2, 1.15), ylim=(0, 1), xticks=[], yticks=[], xlabel='Temperature', ylabel='Height')
    bx.set_title('Hot giant planet, 2 possible cases')
    bx.text(0.05, 0.27, 'it only\nfalls', color=BLUE, ha='left', va='center', transform=bx.transAxes)
    bx.text(0.8, 0.62, 'it rises at the top:\ninversion', color=RED, ha='left', va='center')
    return fig


if __name__ == '__main__':
    save(make)

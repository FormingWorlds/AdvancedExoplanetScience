"""3 ways in which Mars loses gas, and the pressure today against the estimated loss.

Pressure today: NASA Mars Fact Sheet (6.36 mbar). Loss from 4.2 to 3.5
billion years ago: Jakosky et al. 2018, Section 3 and Table 2, 0.79 bar
with the model of Chassefiere et al. 2013 and 7.7 bar with the model of Luhmann et al. 1992.
"""

from scripts.figures.common import BLUE, INK, OCHRE, ORANGE, RED, WIDE, arrow, ball, np, plt, save


def make():
    """Return the figure."""
    fig = plt.figure(figsize=WIDE, layout='none')
    ax = fig.add_axes([0, 0, 0.64, 1])
    ax.set(xlim=(0, 6.4), ylim=(0, 5), aspect='equal')
    ax.axis('off')
    ax.add_patch(plt.Circle((3.0, 2.3), 1.25, fc='#F1DDD3', lw=0, zorder=1))
    ball(ax, 3.0, 2.3, 0.95, color=ORANGE, light=None)
    ax.text(3.0, 2.3, 'Mars', color='white', ha='center', va='center', gid='on-fill', zorder=5)
    for y in (0.75, 1.5, 3.1, 3.85):
        arrow(ax, (0.15, y), (1.45, y), color=OCHRE)
    ax.text(0.15, 2.3, 'solar\nwind', color=OCHRE, va='center')
    # Hydrogen: light and fast
    arrow(ax, (2.55, 3.5), (2.1, 4.35), color=BLUE, lw=1.6)
    ax.text(1.95, 4.62, 'hydrogen: light, so it escapes', color=BLUE, ha='left', va='center')
    # Oxygen: energy from chemical reactions
    arrow(ax, (3.95, 3.15), (4.6, 3.75), color=RED, lw=1.6)
    ax.text(4.72, 3.65, 'oxygen: fast\nafter chemical\nreactions', color=RED, va='center')
    # Ions follow the solar wind
    s = np.linspace(0, 1, 50)
    ax.plot(3.75 + 1.3 * s, 1.2 - 0.45 * np.sin(s * np.pi / 2), color=INK, lw=1.6)
    arrow(ax, (5.0, 0.752), (5.25, 0.748), color=INK, lw=1.6)
    ax.text(4.35, 1.55, 'ions: taken by\nthe solar wind', color=INK, va='center')
    b = fig.add_axes([0.725, 0.2, 0.265, 0.66])
    b.bar([0, 1, 2], [0.00636, 0.79, 7.7], 0.6, color=[BLUE, ORANGE, ORANGE])
    for x, y, label, color in ((0, 0.006, '0.006', BLUE), (1, 0.79, '0.8', ORANGE), (2, 7.7, '7.7', ORANGE)):
        b.text(x, y + 0.15, label, color=color, ha='center', va='bottom')
    b.text(1.05, 4.2, 'lost from\n4.2 to 3.5\nbillion\nyears ago', color=ORANGE, ha='center', va='center')
    b.set_xticks([0, 1, 2], ['air\ntoday', 'recent\nmodel', 'older\nmodel'])
    b.tick_params(axis='x', which='both', length=0)
    b.set(xlim=(-0.5, 2.5), ylim=(0, 9), yticks=[0, 2, 4, 6, 8], ylabel='Pressure (bar)')
    return fig


if __name__ == '__main__':
    save(make)

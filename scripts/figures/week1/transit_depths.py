"""Transits of Jupiter, Neptune and Earth in front of the Sun."""

from scripts.figures.common import (
    BLUE,
    GREY,
    INK,
    ORANGE,
    RSUN,
    WIDE,
    np,
    plt,
    save,
    solar_system,
    transit_curve,
)


def make():
    """Return the figure."""
    s = solar_system()
    t = np.linspace(-1, 1, 161)
    fig, axes = plt.subplots(1, 4, figsize=WIDE, width_ratios=[1, 1, 1, 1.05])
    for ax, n, c in zip(axes, ('Jupiter', 'Neptune', 'Earth'), (ORANGE, BLUE, INK), strict=False):
        k = s[n]['radius_km'] * 1e3 / RSUN
        y = (transit_curve(t, k) - 1) * 100
        ax.plot(t, y, color=c)
        ax.set(ylim=(-1.4, 0.25), xticks=[-1, 0, 1])
        ax.set_title(n, color=c)
        ax.text(
            0,
            -1.33 if n == 'Jupiter' else -0.4,
            f'$k^2$ = {k**2 * 100:.2g} %',
            ha='center',
            va='center',
            color=c,
        )
    for ax in axes[1:3]:
        ax.set_yticklabels([])
    axes[0].set_ylabel('Change of brightness (%)')
    k = s['Earth']['radius_km'] * 1e3 / RSUN
    axes[3].plot(t, (transit_curve(t, k) - 1) * 1e6, color=INK)
    axes[3].set_title('Earth, zoom', color=GREY)
    axes[3].set(ylim=(-140, 25), xticks=[-1, 0, 1])
    axes[3].set_ylabel('Parts per million')
    fig.supxlabel('Time, in units of the time to cross the Sun', fontsize=9)
    return fig


if __name__ == '__main__':
    save(make)

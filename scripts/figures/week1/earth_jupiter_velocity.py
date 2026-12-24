"""Velocity of the Sun that Jupiter and Earth cause, on the same axis and with a zoom."""

from scripts.figures.common import (
    BLUE,
    DAY,
    GREY,
    ORANGE,
    WIDE,
    np,
    plt,
    rv_amplitude,
    save,
    solar_system,
)


def make():
    """Return the figure."""
    s = solar_system()
    kj, ke = (
        rv_amplitude(s[n]['mass_kg'], s[n]['period_d'] * DAY, e=s[n]['ecc']) for n in ('Jupiter', 'Earth')
    )
    t = np.linspace(0, 12, 2000)
    vj = kj * np.sin(2 * np.pi * t / (s['Jupiter']['period_d'] / 365.25))
    ve = ke * np.sin(2 * np.pi * t)
    fig, (ax, bx) = plt.subplots(1, 2, figsize=WIDE, width_ratios=[1.35, 1])
    ax.plot(t, vj, color=ORANGE)
    ax.plot(t, ve, color=BLUE)
    ax.text(5.0, 11.6, f'Jupiter: {kj:.1f} m/s', color=ORANGE, va='center')
    ax.text(0.4, -2.6, 'Earth', color=BLUE, va='center')
    ax.set(xlim=(0, 12), ylim=(-14, 14), xlabel='Time (years)', ylabel='Velocity of the Sun (m/s)')
    ax.set_xticks(range(0, 13, 2))
    bx.plot(t, ve, color=BLUE)
    bx.text(1.5, 0.125, f'Earth: {ke:.2f} m/s', color=BLUE, va='center', ha='center')
    bx.set(xlim=(0, 3), ylim=(-0.14, 0.14), xlabel='Time (years)')
    bx.set_title('Velocity axis enlarged 100 times', color=GREY, fontweight='normal', fontsize=8.5)
    bx.set_xticks([0, 1, 2, 3])
    return fig


if __name__ == '__main__':
    save(make)

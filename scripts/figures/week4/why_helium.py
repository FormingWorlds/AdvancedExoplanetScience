"""Schematic hydrogen line with a hidden centre, and helium line at 1083 nm that stays visible."""

from scripts.figures.common import BLUE, GREY, INK, ORANGE, PALE, WIDE, np, plt, save


def make():
    """Return the figure."""
    fig, (a, b) = plt.subplots(1, 2, figsize=WIDE)
    v = np.linspace(-250, 250, 1000)
    # Left: emission of the star, a hidden centre, and an absorption on the blue side only
    line = 0.95 * np.exp(-((v / 85) ** 2))
    transit = line * (1 - 0.56 / (1 + np.exp(-(v + 125) / 12)))
    out = v < -42
    a.fill_between([-42, 42], 0, 1.05, color=PALE, alpha=0.7, lw=0)
    a.plot(v, line, color=GREY, lw=0.8, ls=(0, (4, 3)))
    for side in (out, v > 42):
        a.plot(v[side], line[side], color=INK)
    a.plot(v[out], transit[out], color=BLUE)
    a.fill_between(v[out], transit[out], line[out], color=BLUE, alpha=0.35, lw=0)
    a.text(0, 1.2, 'centre hidden\nby other gas', color=GREY, ha='center', va='center')
    a.text(-165, 0.62, 'transit\nsignal', color=BLUE, ha='center', va='center')
    a.text(150, 0.62, 'light of\nthe star', ha='center', va='center')
    a.set_title('Hydrogen, 122 nm')
    # Right: constant light of the star, and an absorption that is visible in full
    dip = 1 - 0.55 * np.exp(-((v / 60) ** 2))
    b.plot(v, np.ones_like(v), color=INK)
    b.plot(v, dip, color=ORANGE)
    b.fill_between(v, dip, 1, color=ORANGE, alpha=0.35, lw=0)
    b.text(-245, 1.08, 'light of the star', va='center')
    b.text(0, 0.3, 'transit signal,\nwith its centre', color=ORANGE, ha='center', va='center')
    b.set_title('Helium, 1083 nm')
    for ax in (a, b):
        ax.set(xlim=(-250, 250), ylim=(0, 1.36), yticks=[], xlabel='Velocity of the gas')
        ax.set_xticks([-180, 0, 180], ['toward us', '0', 'away'])
        ax.tick_params(axis='x', which='both', length=0)
    a.set_ylabel('Brightness')
    return fig


if __name__ == '__main__':
    save(make)

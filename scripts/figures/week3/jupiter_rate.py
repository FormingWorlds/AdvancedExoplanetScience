"""Giant planets per 100 stars at the distances of Jupiter and Saturn, and farther out."""

from scripts.figures.common import BLUE, INK, ORANGE, SIDE, plt, save, solar_system

# Fulton et al. 2021, abstract: range in au, giant planets per 100 stars, errors down and up
BINS = [(2, 8, 14.1, 1.8, 2.0), (8, 32, 8.9, 2.4, 3.0)]


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=SIDE)
    for a, b, n, lo, hi in BINS:
        x = (a * b) ** 0.5
        ax.bar(a, n, width=b - a, align='edge', color=BLUE, alpha=0.35, ec=BLUE, lw=1)
        ax.errorbar(x, n, [[lo], [hi]], fmt='o', color=INK, ms=4, lw=1)
        ax.text(x, n - lo - 1.1, f'{n}', ha='center', va='center', fontweight='bold')
    sun = solar_system()
    for name in ('Jupiter', 'Saturn'):
        d = sun[name]['a_au']
        ax.plot([d, d], [0, 2.2], color=ORANGE, lw=1.4)
        ax.plot(d, 2.2, 'o', color=ORANGE, ms=5)
        ax.text(d, 3.7, name, color=ORANGE, ha='center', va='center', fontsize=8)
    ax.set(xscale='log', xlim=(1.4, 45), ylim=(0, 18))
    ax.set(xlabel='Distance from the star (au)', ylabel='Giant planets per 100 stars')
    ax.set_xticks([2, 4, 8, 16, 32], ['2', '4', '8', '16', '32'])
    ax.minorticks_off()
    return fig


if __name__ == '__main__':
    save(make)

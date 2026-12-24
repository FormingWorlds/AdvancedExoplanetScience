"""Temperature of a disk against distance, and where 3 gases freeze."""

from scripts.figures.common import GREY, INK, ORANGE, WIDE, np, plt, save

# Oeberg et al. 2011: T = 200 K (r / 1 au)^-0.62 (Eq. 1), freezing temperatures from Table 1
T0, Q = 200.0, 0.62
ICES = [('water', 135), ('CO$_2$', 47), ('CO', 20)]
ZONES = ['rock and\nmetal', '+ water ice', '+ CO$_2$ ice', '+ CO ice']
SHADES = ['#F3E3DA', '#DCEBF2', '#B5D3E2', '#8AB8CE']


def radius(temp):
    """Return the distance in au where the disk has this temperature."""
    return (T0 / temp) ** (1 / Q)


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=WIDE)
    r = np.geomspace(0.5, 100, 200)
    edges = [0.5, *(radius(t) for _, t in ICES), 100]
    for a, b, c, name in zip(edges[:-1], edges[1:], SHADES, ZONES, strict=True):
        ax.axvspan(a, b, color=c, lw=0, zorder=0)
        ax.text(np.sqrt(a * b), 292, name, ha='center', va='center', fontweight='bold', fontsize=8)
    ax.plot(r, T0 * r**-Q, color=ORANGE, lw=2)
    for name, t in ICES:
        x = radius(t)
        ax.plot([x, x], [0, t], color=INK, lw=0.8, ls=(0, (4, 3)))
        ax.plot(x, t, 'o', color=INK, ms=4)
        sep = '\n' if name == 'CO' else ' '
        ax.text(
            x * 1.08, t + (28 if name == 'CO' else 13), f'{name} freezes,{sep}{t} K', va='center', fontsize=8
        )
    for x, name in ((1.0, 'Earth'), (5.2, 'Jupiter')):
        ax.annotate(
            name,
            (x, 0),
            (x, 28),
            color=GREY,
            ha='center',
            va='center',
            fontsize=8,
            arrowprops=dict(arrowstyle='-|>', color=GREY, lw=0.8, mutation_scale=7),
        )
    ax.set(xscale='log', xlim=(0.5, 100), ylim=(0, 320))
    ax.set(xlabel='Distance from the star (au)', ylabel='Temperature of the disk (K)')
    ax.set_xticks([1, 3, 10, 30, 100], ['1', '3', '10', '30', '100'])
    return fig


if __name__ == '__main__':
    save(make)

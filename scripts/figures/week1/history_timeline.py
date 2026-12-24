"""Time line of claims and discoveries, 1960 to 2027."""

from scripts.figures.common import BLUE, GREY, INK, ORANGE, WIDE, plt, save

# Year, text, height of the label, side of the label
CLAIMS = [
    (1963, "1963: a planet at Barnard's star is claimed", 3.2, 'left'),
    (1973, '1973: 2 other telescopes do not see it', 2.45, 'left'),
    (1988, '1988: first hint, gamma Cephei', 1.7, 'left'),
    (1992, '1992: doubt, gamma Cephei', 0.95, 'left'),
]
FOUND = [
    (1992, '1992: planets of a pulsar', 4.9, 'left'),
    (1995, '1995: 51 Pegasi b', 4.2, 'left'),
    (1999, '1999: first transit, HD 209458 b', 3.5, 'left'),
    (2003, '2003: gamma Cephei b accepted', 2.8, 'left'),
    (2009, '2009: Kepler', 2.1, 'left'),
    (2018, '2018: TESS', 1.4, 'left'),
    (2026, '2026: new data of Gaia', 0.7, 'left'),
]


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=WIDE)
    ax.axhline(0, color=INK, lw=1)
    for sign, items, c in ((1, CLAIMS, ORANGE), (-1, FOUND, BLUE)):
        for year, text, h, side in items:
            ax.plot([year, year], [0, sign * h], color=c, lw=0.8)
            ax.plot(year, 0, 'o', ms=8 if (sign, year) == (1, 1992) else 4.5, color=c)
            ax.text(year + (0.6 if side == 'left' else -0.6), sign * h, text, color=c, ha=side, va='center')
    ax.text(1960, 4.0, 'Claims and doubts', color=ORANGE, fontweight='bold', va='center')
    ax.text(1960, -2.0, 'Accepted discoveries\nand missions', color=BLUE, fontweight='bold', va='center')
    for x in range(1960, 2030, 10):
        ax.plot([x, x], [-0.12, 0.12], color=INK, lw=0.8)
        below = x <= 1990
        ax.text(
            x + (1.3 if x == 1990 else 0),
            -0.45 if below else 0.45,
            str(x),
            ha='right' if x == 1990 else 'center',
            va='center',
            color=GREY,
            fontsize=7.5,
        )
    ax.set(xlim=(1958, 2044), ylim=(-5.3, 4.4))
    ax.axis('off')
    return fig


if __name__ == '__main__':
    save(make)

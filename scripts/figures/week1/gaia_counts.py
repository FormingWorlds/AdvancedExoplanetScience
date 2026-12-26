"""Number of confirmed planets and of candidates, with the candidates of Gaia DR4 in steps of certainty."""

from scripts.figures.common import BLUE, GREY, INK, OCHRE, ORANGE, SIDE, plt, save

# Exoplanet Archive, counts page, 26 December 2026: candidates of TESS, Kepler and K2 that are not confirmed.
OPEN = 4796 + 1977 + 975
# Gaia DR4: Cosmos page of ESA (all), Table 3 of Sozzetti et al. (2026), abstract of Segransan et al. (2026).
ROWS = [
    ('all methods', 6488, '6488', GREY),
    ('Kepler, K2 and TESS', OPEN, 'about 7700', BLUE),
    ('all', 9600, 'about 9600', OCHRE),
    ('below 13 Jupiter masses', 3654, '3654', OCHRE),
    ('probably a planet', 2303, '2303', OCHRE),
    ('pair of stars almost excluded', 566, '566', ORANGE),
]
Y = [8.0, 6.2, 4.4, 3.5, 2.6, 1.7]


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=(SIDE[0] + 0.4, SIDE[1]))
    for y, (name, n, text, color) in zip(Y, ROWS):
        ax.barh(y, n, height=0.62, color=color, alpha=0.65 if y in (3.5, 2.6) else 1)
        ax.text(n + 130, y, text, va='center', color=INK)
        ax.text(-150, y, name, va='center', ha='right', color=INK)
    for y, title in ((8.65, 'Confirmed planets'), (6.85, 'Candidates before'), (5.05, 'Candidates of Gaia, December 2026')):
        ax.text(0, y, title, va='center', color=INK, weight='bold')
    ax.set(xlim=(0, 11800), ylim=(1.3, 8.95))
    ax.axis('off')
    return fig


if __name__ == '__main__':
    save(make)

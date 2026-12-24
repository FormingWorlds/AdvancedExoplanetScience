"""What 3 models of K2-18 b expect for 4 gases, and what the JWST data show.

Ocean of water: Madhusudhan et al. (2023), Sect. 4, and Schmidt et al. (2025), Sect. 5.1.3
and Table 4. Ocean of magma: Shorttle et al. (2024), abstract and Fig. 5. "One model" is
that of Rigby et al. (2024), Fig. 7. Gas-rich planet: Schmidt et al. (2025), Fig. 9 and Table 4.
CO2 against CO of an ocean and of a gas-rich planet: Hu et al. (2025), arXiv 2507.12622,
Sect. 1 and 5.2.2.
Data: Hu et al. (2025), Tables 4 and 5; Schmidt et al. (2025) do not detect CO2.
"""

from scripts.figures.common import GREEN, INK, MIST, PALE, RED, plt, save, sketch

COLS = ['methane', 'CO$_2$', 'CO', 'ammonia']
ROWS = [
    (
        'Ocean of water',
        [
            'yes, with a\nsource (debated)',
            'yes',
            'less than CO$_2$\nin most models',
            'little: it goes\ninto the water',
        ],
    ),
    (
        'Ocean of magma',
        ['yes', 'little in\none model', 'more than CO$_2$\nin one model', 'little: it goes\ninto the magma'],
    ),
    ('Gas-rich planet', ['yes', 'yes, if rich\nin water', 'more than CO$_2$, if\nrich in hydrogen', 'yes']),
    ('JWST data', ['found', 'found (debated)', 'not found', 'not found']),
]
MARK = {'found': ('o', GREEN), 'found (debated)': ('o', GREEN), 'not found': ('^', RED)}


def make():
    """Return the figure."""
    fig, ax = sketch()
    xs = (3.2, 5.05, 6.85, 8.8)
    ax.add_patch(plt.Rectangle((0.1, 0.2), 9.8, 0.85, fc=MIST, lw=0, zorder=0))
    for x, name in zip(xs, COLS, strict=True):
        ax.text(x, 4.55, name, ha='center', va='center', fontweight='bold', color=INK)
    for i, (name, cells) in enumerate(ROWS):
        y = 3.6 - 0.99 * i
        ax.plot([0.1, 9.9], [y + 0.47, y + 0.47], color=PALE, lw=0.9, zorder=1)
        ax.text(0.2, y, name, ha='left', va='center', fontweight='bold', color=INK)
        for x, text in zip(xs, cells, strict=True):
            if text in MARK:
                m, c = MARK[text]
                left = x - (0.72 if len(text) < 10 else 0.95)
                ax.plot(left, y, m, ms=5, color=c)
                ax.text(left + 0.16, y, text, ha='left', va='center', color=c)
            else:
                ax.text(
                    x,
                    y,
                    text,
                    ha='center',
                    va='center',
                    color=INK,
                    fontsize=8,
                    linespacing=1.15,
                )
    return fig


if __name__ == '__main__':
    save(make)

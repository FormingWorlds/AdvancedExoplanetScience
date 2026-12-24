"""The odds between 2 models as sigma and as probability, with the sulfur dioxide test of WASP-39 b."""

from scipy.optimize import brentq
from scipy.stats import norm

from scripts.figures.common import GREEN, GREY, INK, ORANGE, WIDE, np, plt, save

ODDS = 221  # Thorngren et al. 2026, Section 6.2


def usual_odds(sigma):
    """Return the odds that the usual (wrong) conversion links to a number of sigma."""
    p = 2 * norm.sf(sigma)
    return -1 / (np.e * p * np.log(p))


def usual_sigma(odds):
    """Return the number of sigma from the usual conversion."""
    return brentq(lambda s: usual_odds(s) - odds, 1.0, 8.0)


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=WIDE)
    lo, hi = 0.8, 4e4
    ax.set(xscale='log', xlim=(lo, hi), ylim=(-0.25, 2.55), yticks=[], xlabel='Odds between the 2 models')
    ax.set_xticks([1, 10, 100, 1e3, 1e4], ['1 : 1', '10 : 1', '100 : 1', '1,000 : 1', '10,000 : 1'])
    ax.minorticks_off()
    ax.spines['left'].set_visible(False)
    sigma = [(usual_odds(s), f'{s} sigma') for s in (2, 3, 4)]
    chance = [(1 / p - 1, f'{p:g}') for p in (0.1, 0.01, 0.001)]
    rows = (
        (1.62, 'The usual conversion', ORANGE, f'about {usual_sigma(ODDS):.1f} sigma', sigma),
        # The paper prints 0.0044, which corresponds to odds of about 226 to 1
        (0.55, 'Probability of the model without the gas', GREEN, f'about {1 / (1 + ODDS):.4f}', chance),
    )
    for y, name, color, note, ticks in rows:
        ax.plot([1, hi], [y, y], color=GREY, lw=0.8)
        for x, label in ticks:
            ax.plot([x, x], [y - 0.07, y + 0.07], color=GREY, lw=0.8)
            ax.text(x, y - 0.2, label, color=GREY, ha='center', va='center', fontsize=7.5)
        ax.plot(ODDS, y, 'D', ms=7, color=color, zorder=5)
        ax.text(1, y + 0.27, name, color=color, ha='left', va='center')
        ax.text(ODDS, y + 0.27, note, color=color, ha='center', va='center')
    ax.plot([ODDS, ODDS], [0.96, 1.3], color=INK, lw=0.7, ls=(0, (2, 2)), zorder=0)
    ax.text(1, 2.4, 'no preference', ha='left', va='center')
    ax.text(hi, 2.4, 'very strong', ha='right', va='center')
    ax.annotate(
        '', (6.5e3, 2.4), (9, 2.4), arrowprops=dict(arrowstyle='-|>', color=INK, lw=0.8, mutation_scale=8)
    )
    return fig


if __name__ == '__main__':
    save(make)

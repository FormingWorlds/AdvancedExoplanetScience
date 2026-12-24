"""Probability of life after a detection against the probability before it (Bayes' theorem).

Form of the theorem: Catling et al. (2018), Astrobiology 18, 709. The rates are invented.
"""

from scripts.figures.common import BLUE, GREY, INK, ORANGE, SIDE, np, plt, save


def posterior(prior, false_rate, true_rate=0.8):
    """Return the probability of life after the detection."""
    a = true_rate * prior
    return a / (a + false_rate * (1 - prior))


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=SIDE)
    p = np.logspace(-4, 0, 300)
    ax.plot(p, posterior(p, 0.001), color=BLUE, lw=2)
    ax.plot(p, posterior(p, 0.1), color=ORANGE, lw=2, ls=(0, (4, 1.5)))
    ax.plot([0.01, 0.01], [0, posterior(0.01, 0.001)], color=GREY, lw=0.7, ls=(0, (2, 2)))
    for f, c, m, dx, dy, t in ((0.001, BLUE, 'o', -7, 5, '89 %'), (0.1, ORANGE, '^', -7, 8, '7.5 %')):
        y = posterior(0.01, f)
        ax.plot(0.01, y, m, ms=5.5, color=c)
        ax.annotate(
            t,
            (0.01, y),
            (dx, dy),
            textcoords='offset points',
            ha='right' if dx < 0 else 'left',
            va='center',
            color=c,
            fontweight='bold',
        )
    ax.text(1.4e-4, 0.72, 'false signals\non 1 in 1000\nlifeless planets', color=BLUE, ha='left', va='center')
    ax.text(0.035, 0.68, 'on 1 in 10\nlifeless\nplanets', color=ORANGE, ha='left', va='center')
    ax.set(xscale='log', xlim=(1e-4, 1), ylim=(0, 1.04))
    ax.set_xticks([1e-4, 1e-3, 1e-2, 0.1, 1], ['0.0001', '0.001', '0.01', '0.1', '1'])
    ax.set(xlabel='Probability of life before', ylabel='Probability of life after')
    ax.tick_params(axis='x', labelcolor=INK)
    return fig


if __name__ == '__main__':
    save(make)

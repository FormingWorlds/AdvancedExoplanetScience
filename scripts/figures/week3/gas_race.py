"""Time in which a core collects a massive gas envelope, against its mass."""

from scripts.figures.common import BLUE, GREY, INK, ORANGE, SIDE, np, plt, save

# Ikoma et al. 2000, Table 3: core mass in Earth masses, growth time in years, for 1 cm2/g
MODELS = [(1, 1.4e8), (3, 1.2e7), (5, 3.5e6), (8, 7.1e5), (10, 2.7e5)]
FULL = 3  # full time divided by the growth time (Ikoma et al. 2000, Eq. 21)


def gas_time(core, opacity):
    """Return the growth time of the envelope in years (Ikoma et al. 2000, abstract)."""
    return 1e8 * core**-2.5 * opacity


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=SIDE)
    m = np.linspace(1, 20, 200)
    ax.axhspan(3e6, 6e6, color=GREY, alpha=0.25, lw=0)
    ax.text(19.8, 4.2e6, 'life time of disks', ha='right', va='center', color=INK, fontsize=8, gid='on-fill')
    ax.plot(m, FULL * gas_time(m, 1), color=ORANGE)
    ax.plot(m, FULL * gas_time(m, 0.01), color=BLUE, ls=(0, (6, 2)))
    ax.plot([c for c, _ in MODELS], [FULL * t for _, t in MODELS], 'o', color=ORANGE)
    ax.text(12.2, 7e4, 'much dust\nin the envelope', color=ORANGE, va='center')
    ax.text(7, 5e3, 'little dust', color=BLUE, va='center', ha='right')
    ax.set(yscale='log', xlim=(0.5, 20), ylim=(1e3, 1.2e9))
    ax.set(xlabel='Mass of the core (Earth masses)', ylabel='Time to collect gas (years)')
    ax.set_xticks([1, 5, 10, 15, 20])
    ax.set_yticks([1e3, 1e4, 1e5, 1e6, 1e7, 1e8, 1e9], ['1000', '10⁴', '10⁵', '10⁶', '10⁷', '10⁸', '10⁹'])
    return fig


if __name__ == '__main__':
    save(make)

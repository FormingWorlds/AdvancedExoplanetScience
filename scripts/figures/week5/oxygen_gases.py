"""Share of the hydrogen and carbon gases against the available oxygen, at 2173 K."""

from scripts.figures.common import BLUE, GREY, ORANGE, WIDE, np, plt, save

# Ratios at 2173 K and 0.5 log units above iron and iron oxide: Sossi et al. 2020, p. 3
REF, H2O_H2, CO2_CO = 0.5, 1.05, 0.21


def share(d_iw, ratio):
    """Return the oxidised share of a gas pair at chemical balance.

    Notes
    -----
    H2 + 1/2 O2 = H2O and CO + 1/2 O2 = CO2, so each ratio grows with the square root of
    the oxygen fugacity: half a log unit per log unit. Ideal gas, no methane.
    """
    r = ratio * 10 ** (0.5 * (np.asarray(d_iw, float) - REF))
    return r / (1 + r)


def make():
    """Return the figure."""
    x = np.linspace(-5, 6, 300)
    fig, axes = plt.subplots(1, 2, figsize=WIDE, sharey=True)
    pairs = [('Hydrogen', H2O_H2, 'H₂', 'H₂O', BLUE), ('Carbon', CO2_CO, 'CO', 'CO₂', ORANGE)]
    for ax, (name, ratio, low, high, c) in zip(axes, pairs, strict=True):
        y = share(x, ratio) * 100
        ax.plot(x, y, color=c, lw=1.8)
        ax.plot(x, 100 - y, color=c, lw=1.8, ls=(0, (4, 2)))
        ax.text(-4.8, 88, low, color=c, fontsize=11, va='center')
        ax.text(5.8, 88, high, color=c, fontsize=11, va='center', ha='right')
        ax.axvline(REF, color=GREY, lw=0.8, ls=(0, (2, 2)), zorder=0)
        ax.set(xlim=(-5, 6), ylim=(0, 100), xlabel='Available oxygen (ΔIW)', xticks=[-4, -2, 0, 2, 4, 6])
        ax.set_title(name, loc='center', color=c, pad=16)
        ax.text(REF, 102, 'young Earth', color=GREY, ha='center', va='bottom', fontsize=8)
        ax.minorticks_off()
    axes[0].set_ylabel('Share of the 2 gases (%)')
    return fig


if __name__ == '__main__':
    save(make)

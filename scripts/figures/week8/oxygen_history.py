"""Oxygen in the air of Earth through time, as a range.

Ranges: boxes of Fig. 1 and Sect. 2.3 of Meadows et al. (2018), Astrobiology 18, 630.
Start of the rise, crossings of 1e-5 and the later end of the crossings: Gumsley et al.
(2017), PNAS 114, 1811. Life since at least 3.5 billion years, possible older traces,
and photosynthesis that makes O2 since at least about 3 billion years: Meadows et al.
"""

from scripts.figures.common import BLUE, GREEN, GREY, INK, ORANGE, WIDE, np, plt, save

# Age in billion years, highest and lowest value as log10 of (O2 / O2 today)
BAND = [
    (4.0, -5.0, -9.0),
    (2.46, -5.0, -9.0),
    (2.25, 0.1, -5.0),
    (2.2, 0.1, -1.75),
    (2.0, 0.1, -1.75),
    (1.88, -2.1, -3.75),
    (0.8, -2.1, -3.75),
    (0.53, 0.18, -0.6),
    (0.0, 0.18, -0.6),
]


def make():
    """Return the figure."""
    fig, (top, ax) = plt.subplots(2, 1, figsize=WIDE, height_ratios=(1, 3.4), sharex=True)
    t, hi, lo = np.array(BAND).T
    ax.fill_between(t, 10**lo, 10**hi, color=BLUE, alpha=0.3, lw=0)
    ax.plot(t, 10**hi, color=BLUE, lw=1.1)
    ax.plot(t[3:], 10 ** lo[3:], color=BLUE, lw=1.1)
    ax.axvspan(2.46, 2.43, color=ORANGE, lw=0)
    ax.text(2.53, 0.08, 'start of the rise:\n2.46 to 2.43', color=ORANGE, ha='right', va='center')
    ax.text(3.25, 2e-7, 'less than 0.00001', color=INK, ha='center', va='center')
    ax.text(1.34, 1.2e-3, 'low again', color=INK, ha='center', va='center')
    ax.text(0.265, 0.62, 'today', color=INK, ha='center', va='center_baseline', fontsize=7.5, gid='on-fill')
    ax.set(yscale='log', xlim=(4.5, 0), ylim=(1e-8, 5))
    ax.set_yticks([1e-8, 1e-6, 1e-4, 1e-2, 1], ['$10^{-8}$', '$10^{-6}$', '$10^{-4}$', '$10^{-2}$', '1'])
    ax.set(xlabel='Time before today (billion years)', ylabel='O$_2$ (today = 1)')
    ax.minorticks_off()
    top.plot([4.1, 3.5], [1, 1], color=GREEN, lw=4, ls=(0, (0.6, 0.5)))
    top.plot([3.5, 0], [1, 1], color=GREEN, lw=4, solid_capstyle='butt')
    top.plot([3.0, 0], [0, 0], color=GREY, lw=4, solid_capstyle='butt')
    top.text(3.8, 1.75, 'uncertain', color=GREEN, ha='center', va='center')
    top.text(1.75, 1.75, 'life', color=GREEN, ha='center', va='center')
    top.text(3.06, 0, 'photosynthesis that makes O$_2$', color=GREY, ha='right', va='center')
    top.set(ylim=(-0.6, 2.4), yticks=[])
    top.spines[['left', 'bottom']].set_visible(False)
    top.tick_params(bottom=False, which='both')
    return fig


if __name__ == '__main__':
    save(make)

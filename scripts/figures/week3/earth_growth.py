"""Growth of Earth in the collision model and in the pebble model."""

from scripts.figures.common import BLUE, GREY, ORANGE, WIDE, np, plt, save

# Chambers 2001, Sect. 3.3: medians of 16 simulations, 50 % at 20 and 90 % at 54 million years
MEDIANS = [(20, 50), (54, 90)]
# The other steps are a sketch; the paper gives about 20 % after the first few million years
STEPS = [(0, 5), (2, 12), (4, 20), (11, 34), (20, 50), (31, 63), (42, 76), (54, 90), (76, 100), (100, 100)]
# Johansen et al. 2021: 60 % when the gas disk ends at 5 million years, 1 impact adds 40 %
GAS_END, BEFORE = 5, 60
IMPACT = 63  # drawn time of the impact; the model leaves it open


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=WIDE)
    ax.axvspan(0, GAS_END, color=GREY, alpha=0.22, lw=0)
    ax.text(6, 110, 'gas disk until 5 million years', color=GREY, va='center', fontsize=8)
    ax.step(*zip(*STEPS, strict=True), where='post', color=BLUE, lw=1.6)
    ax.plot(*zip(*MEDIANS, strict=True), 'o', color=BLUE, ms=6)
    t = np.linspace(0, GAS_END, 60)
    x = np.concatenate([t, [IMPACT, IMPACT, 100]])
    y = np.concatenate([BEFORE * (t / GAS_END) ** 2.5, [BEFORE, 101.5, 101.5]])
    ax.plot(x, y, color=ORANGE, lw=1.6, ls=(0, (6, 2)))
    ax.plot(GAS_END, BEFORE, 's', color=ORANGE, ms=6)
    ax.text(21.5, 44, 'half of the mass: 20 million years', color=BLUE, va='center')
    ax.text(55.5, 84, '90 %: 54 million years', color=BLUE, va='center', ha='left',
            bbox=dict(fc='white', ec='none', pad=1))
    ax.text(7, 68, '60 % when the gas is gone', color=ORANGE, va='center',
            bbox=dict(fc='white', ec='none', pad=1))
    ax.text(65, 66, '1 giant impact adds 40 %,\nits time is open', color=ORANGE, va='center')
    ax.text(99, 28, 'Collisions of embryos', color=BLUE, ha='right', va='center', fontweight='bold')
    ax.text(99, 16, 'Pebbles', color=ORANGE, ha='right', va='center', fontweight='bold')
    ax.set(xlim=(0, 100), ylim=(0, 116))
    ax.set(xlabel='Time (million years)', ylabel='Mass of Earth (% of the final mass)')
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    return fig


if __name__ == '__main__':
    save(make)

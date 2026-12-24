"""The steps from dust to planets on a logarithmic size scale."""

from scripts.figures.common import BLUE, GREY, INK, OCHRE, ORANGE, TEAL, VIOLET, WIDE, arrow, plt, save

# Name, size range in metres, colour. The size is the diameter for dust and pebbles, the radius
# of about 100 km for planetesimals (Johansen et al. 2009), Moon to Mars for embryos
# (Morbidelli et al. 2025), Earth to Jupiter for planets
STEPS = [
    ('dust', 1e-6, 1e-6, OCHRE),
    ('pebbles', 1e-3, 1e-2, ORANGE),
    ('planetesimals', 1e5, 1e5, VIOLET),
    ('embryos', 1.74e6, 3.39e6, BLUE),
    ('planets', 6.37e6, 7.0e7, TEAL),
]
WORK = ['surfaces\nstick', 'clumps\ncollapse', 'collisions\nand pebbles', 'giant impacts\nand gas']


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=WIDE)
    for i, (name, a, b, c) in enumerate(STEPS):
        lo, hi = (a / 2.2, b * 2.2) if a == b else (a, b)
        ax.bar(i, hi - lo, bottom=lo, width=0.62, color=c, lw=0)
        ax.text(i - 0.3, lo / 3, name, ha='left', va='top', color=c, fontweight='bold')
    mid = [(a * b) ** 0.5 for _, a, b, _ in STEPS]
    for i, w in enumerate(WORK):
        arrow(ax, (i + 0.33, mid[i] * 1.5), (i + 0.66, mid[i + 1]), color=INK)
    spots = [(0.12, 1e-3), (1.05, 3e1), (2.3, 2e8), (3.4, 4e9)]
    for (x, y), w in zip(spots, WORK, strict=True):
        ax.text(x, y, w, ha='center', va='center', color=GREY, fontsize=8)
    ax.set(yscale='log', ylim=(1e-8, 1e11), xlim=(-0.5, 4.5), xticks=[], ylabel='Size')
    ax.set_yticks([1e-6, 1e-3, 1, 1e3, 1e6], ['1 µm', '1 mm', '1 m', '1 km', '1000 km'])
    ax.minorticks_off()
    ax.spines['bottom'].set_visible(False)
    return fig


if __name__ == '__main__':
    save(make)

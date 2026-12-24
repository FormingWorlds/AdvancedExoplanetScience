"""Percentage of stars with a disk in clusters of different ages."""

from scripts.figures.common import BLUE, GREY, SIDE, plt, save

# Haisch et al. 2001, Table 1: name, age in million years, percentage, error
CLUSTERS = [
    ('NGC 2024', 0.3, 85, 8),
    ('Trapezium', 1.5, 80, 5),
    ('IC 348', 2.3, 65, 8),
    ('NGC 2264', 3.2, 52, 10),
    ('NGC 2362', 5.0, 12, 4),
    ('NGC 1960', 30.0, 3, 3),
]


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=SIDE)
    ax.axvspan(4, 8, color=BLUE, alpha=0.12, lw=0)
    ax.text(5.7, 64, 'almost all\ndisks gone', color=BLUE, ha='center', va='center', fontsize=8)
    for name, age, p, e in CLUSTERS:
        open_ = name == 'NGC 1960'
        ax.errorbar(age, p, e, fmt='o', color=BLUE, mfc='white' if open_ else BLUE, ms=5, lw=1)
        right = name in ('NGC 2024', 'Trapezium')
        x, y = age * (1.16 if right else 0.87), 11 if open_ else p
        ax.text(x, y, name, ha='left' if right else 'right', va='center', color=GREY, fontsize=8)
    ax.set(xscale='log', xlim=(0.2, 45), ylim=(0, 100))
    ax.set(xlabel='Age of the star cluster (million years)', ylabel='Stars with a disk (%)')
    ax.set_xticks([0.3, 1, 3, 10, 30], ['0.3', '1', '3', '10', '30'])
    return fig


if __name__ == '__main__':
    save(make)

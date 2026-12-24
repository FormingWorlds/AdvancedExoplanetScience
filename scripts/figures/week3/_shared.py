"""Helpers and values that several figures of week 3 use."""

from scripts.figures.common import DATA, csv, np, plt

# Life time of the warm inner disk: half of the stars at about 3 million years, almost all at
# about 6 million years (4 to 8), Haisch et al. 2001, Sect. 5
HALF_GONE, ALL_GONE = 3.0, 6.0


def fade_bar(ax, y, x0, x1, x2, color, height=0.5):
    """Draw a bar on a logarithmic axis that is solid from x0 to x1 and fades out to x2."""
    edges = np.geomspace(x1, x2, 60)
    ax.barh(y, x1 - x0, left=x0, height=height, color=color, lw=0)
    for i, (a, b) in enumerate(zip(edges[:-1], edges[1:], strict=True)):
        ax.barh(y, b - a, left=a, height=height, color=color, lw=0, alpha=(1 - i / 59) ** 1.3)


def table(name):
    """Return the rows of a data file as dictionaries; lines with # are comments."""
    with open(DATA / name) as f:
        return list(csv.DictReader(line for line in f if not line.startswith('#')))


def cut_planet(ax, x, y, layers, light=None):
    """Draw a planet cut open: ``layers`` holds (radius, colour) from the outside to the inside."""
    for z, (r, c) in enumerate(layers):
        ax.add_patch(plt.Circle((x, y), r, fc=c, lw=0, zorder=3 + z))

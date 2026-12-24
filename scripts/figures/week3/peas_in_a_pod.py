"""Kepler systems with at least 5 transiting planets, and the inner solar system."""

import re

from scripts.figures.common import BLUE, GREY, ORANGE, PALE, WIDE, archive, np, plt, save, solar_system

NAME = re.compile(r'(Kepler-\d+|KOI-351) [b-i]$')
DOT = 3.0  # diameter of a dot in points for 1 Earth radius


def systems():
    """Return {name: (distance, radius)} for all systems with 5 or more transiting planets."""
    a = archive()
    use = (a['discoverymethod'] == 'Transit') & (a['pl_orbsmax'] > 0) & (a['pl_rade'] > 0)
    out = {}
    for name, d, r in zip(a['pl_name'][use], a['pl_orbsmax'][use], a['pl_rade'][use], strict=True):
        if m := NAME.match(name):
            out.setdefault(m[1].replace('KOI-351', 'Kepler-90'), []).append((d, r))
    return {k: np.array(sorted(v)).T for k, v in out.items() if len(v) >= 5}


def dots(ax, d, r, y, color):
    """Draw planets with a diameter proportional to their radius, small ones on top."""
    for x, q in sorted(zip(d, r, strict=True), key=lambda v: -v[1]):
        # A white edge separates large dots; it would hide the small ones
        ax.scatter(x, y, s=(DOT * q) ** 2, color=color, ec='white' if q > 1.5 else 'none', lw=0.4)


def make():
    """Return the figure."""
    s = systems()
    # From the smallest to the largest mean radius
    names = sorted(s, key=lambda k: s[k][1].mean())
    half = (len(names) + 1) // 2
    sun = solar_system()
    earth = np.array([(sun[n]['a_au'], sun[n]['r']) for n in ('Mercury', 'Venus', 'Earth', 'Mars')]).T
    fig, axes = plt.subplots(1, 2, figsize=(WIDE[0], 3.2), sharex=True, sharey=True)
    for ax, part in zip(axes, (names[:half], names[half:]), strict=True):
        for i, n in enumerate(part):
            d, r = s[n]
            ax.plot([0.01, 1.7], [i, i], color=PALE, lw=0.5, zorder=0)
            dots(ax, d, r, i, BLUE)
            ax.text(0.0088, i, n, ha='right', va='center', fontsize=7)
        ax.plot([0.01, 1.7], [half, half], color=PALE, lw=0.5, zorder=0)
        dots(ax, *earth, half, ORANGE)
        ax.text(0.0088, half, 'Sun', ha='right', va='center', fontsize=7.5, color=ORANGE, fontweight='bold')
        ax.set(xscale='log', xlim=(0.01, 1.8), ylim=(half + 0.7, -0.8), yticks=[])
        ax.set_xlabel('Distance from the star (au)', color=GREY)
        ax.set_xticks([0.01, 0.1, 1], ['0.01', '0.1', '1'])
        ax.spines['left'].set_visible(False)
    # The free row of the right panel holds the scale of the dots
    for x, r in ((0.012, 1), (0.026, 2), (0.07, 4)):
        axes[1].scatter(x, half - 1, s=(DOT * r) ** 2, color=GREY, lw=0)
        label = '4 Earth radii' if r == 4 else str(r)
        axes[1].text(x * (1.15 + 0.05 * r), half - 1, label, va='center', fontsize=7, color=GREY)
    return fig


if __name__ == '__main__':
    save(make)

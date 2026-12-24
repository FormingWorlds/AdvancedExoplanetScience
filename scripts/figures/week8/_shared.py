"""Helpers for the figures of week 8."""

from scripts.figures.common import GREEN, OCHRE, RED, np, plt

# Mark for a verdict: shape and colour together, so that colour alone never carries the message
MARKS = {'yes': ('o', GREEN), 'part': ('s', OCHRE), 'no': ('^', RED)}


def verdict(ax, x, y, kind, text, ms=5.5, gap=0.2, **kw):
    """Draw a mark with a short text to the right of it.

    Parameters
    ----------
    kind : str
        ``yes``, ``part`` or ``no``.
    gap : float
        Distance from the mark to the text, in units of the axis.
    """
    m, c = MARKS[kind]
    ax.plot(x, y, m, ms=ms, color=c)
    ax.text(x + gap, y, text, ha='left', va='center', color=c, **kw)


def drop(ax, x, y, r, color, z=3):
    """Draw a drop of water with its round part centred at ``x``, ``y``."""
    a = np.linspace(np.radians(-215), np.radians(35), 60)
    px = np.concatenate([[x], x + r * np.cos(a)])
    py = np.concatenate([[y + 2.1 * r], y + r * np.sin(a)])
    ax.add_patch(plt.Polygon(np.c_[px, py], fc=color, lw=0, zorder=z))


def zone_limits(teff=5780.0, lum=1.0):
    """Return the inner and the outer edge of the habitable zone in au.

    Parameters
    ----------
    teff : float
        Temperature of the star in K, from 2600 to 7200.
    lum : float
        Light of the star in units of the Sun.

    Notes
    -----
    Eqs. 2 and 3 and Table 3 of Kopparapu et al. (2013), ApJ 765, 131, for the
    limits "moist greenhouse" and "maximum greenhouse" (coefficients of the paper).
    """
    t = teff - 5780.0
    moist = 1.0140 + 8.1774e-5 * t + 1.7063e-9 * t**2 - 4.3241e-12 * t**3 - 6.6462e-16 * t**4
    outer = 0.3438 + 5.8942e-5 * t + 1.6558e-9 * t**2 - 3.0045e-12 * t**3 - 5.2983e-16 * t**4
    return np.sqrt(lum / moist), np.sqrt(lum / outer)

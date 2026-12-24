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

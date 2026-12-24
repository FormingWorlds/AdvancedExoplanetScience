"""Three ways to lose heat: plates, a fixed lid, and a lid that breaks from time to time (sketch)."""

from scripts.figures.common import GREY, INK, PALE, WIDE, np, plt, save, sketch
from scripts.figures.week6._shared import COLD, HOT, IRON, bend, label

PLATE, ROCK_HOT = '#2F4858', '#EFC9B4'


def make():
    """Return the figure."""
    fig, ax = sketch(WIDE)
    t = np.linspace(0, 1, 400)
    # Averages and peaks after Moresi & Solomatov (1998), Fig. 3: about 10, 4 and 10, peaks near 40
    spikes = 0.1 + 0.9 * sum(np.where(t > c, np.exp(-(t - c) / 0.055), 0) for c in (0.1, 0.4, 0.7))
    flux = [0.25 + 0.02 * np.sin(18 * t) + 0.012 * np.sin(41 * t), 0.1 + 0.008 * np.sin(25 * t), spikes]
    for i, (name, text) in enumerate(
        [
            ('Plates', 'plates move and sink'),
            ('Fixed lid', '1 thick shell, no motion'),
            ('Lid that breaks', 'quiet, then it sinks'),
        ]
    ):
        x0 = 0.25 + 3.25 * i
        w = 3.0
        ax.add_patch(plt.Rectangle((x0, 2.15), w, 1.85, fc=ROCK_HOT, lw=0))
        ax.add_patch(plt.Rectangle((x0, 1.98), w, 0.17, fc=IRON, lw=0))
        top, d = 4.0, (0.2, 0.62, 0.42)[i]
        label(ax, name, (x0 + w / 2, 4.72), fontsize=9.5, fontweight='bold')
        label(ax, text, (x0 + w / 2, 4.3), color=GREY)
        if i == 0:
            for a, b in ((0, 1.92), (2.0, w)):
                ax.add_patch(plt.Rectangle((x0 + a, top - d), b - a, d, fc=PLATE, lw=0))
            ax.plot(
                [x0 + 1.84, x0 + 2.12], [top - 0.1, top - 1.1], color=PLATE, lw=5.5, solid_capstyle='butt'
            )
            bend(ax, (x0 + 0.45, 2.4), (x0 + 0.45, 3.65), -0.05, HOT, 1.8)
            bend(ax, (x0 + 2.2, 2.8), (x0 + 2.05, 2.28), -0.1, COLD, 1.8)
            bend(ax, (x0 + 0.6, 3.6), (x0 + 1.5, 3.6), 0, INK, 1.1)
        elif i == 1:
            ax.add_patch(plt.Rectangle((x0, top - d), w, d, fc=PLATE, lw=0))
            bend(ax, (x0 + 0.8, 2.4), (x0 + 0.8, 3.25), -0.05, HOT, 1.8)
            bend(ax, (x0 + 2.2, 3.2), (x0 + 2.2, 2.4), -0.05, COLD, 1.8)
        else:
            ax.add_patch(plt.Rectangle((x0, top - d), 1.15, d, fc=PLATE, lw=0))
            ax.add_patch(plt.Rectangle((x0 + 2.2, top - d), w - 2.2, d, fc=PLATE, lw=0))
            for a, b, r in ((1.3, 3.35, -35), (1.75, 2.85, 20), (2.05, 3.45, 60)):
                ax.add_patch(
                    plt.Rectangle((x0 + a, b), 0.55, 0.3, angle=r, fc=PLATE, lw=0, rotation_point='center')
                )
            bend(ax, (x0 + 0.55, 2.4), (x0 + 0.55, 3.45), -0.05, HOT, 1.8)
            bend(ax, (x0 + 1.6, 2.72), (x0 + 1.6, 2.26), 0, COLD, 1.8)
        # Heat flux with time
        ax.plot([x0 + 0.35, x0 + 0.35, x0 + w - 0.1], [1.68, 0.5, 0.5], color=GREY, lw=0.7)
        ax.plot(x0 + 0.35 + t * (w - 0.5), 0.5 + 1.1 * flux[i], color=HOT, lw=1.3)
        label(ax, 'time', (x0 + w / 2 + 0.1, 0.25), color=GREY)
        ax.text(x0 + 0.14, 1.08, 'heat flux', rotation=90, ha='center', va='center', color=GREY, fontsize=8)
        if i:
            ax.plot([x0 - 0.125] * 2, [0.2, 4.8], color=PALE, lw=0.6)
    return fig


if __name__ == '__main__':
    save(make)

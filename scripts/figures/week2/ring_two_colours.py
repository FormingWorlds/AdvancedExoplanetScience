"""Why the same planet looks larger at a wavelength where its atmosphere is opaque."""

from scripts.figures.common import BLUE, GREY, INK, ORANGE, WIDE, np, plt, save, star, transit_curve


def make():
    """Return the figure."""
    fig = plt.figure(figsize=(WIDE[0], 3.2), layout='none')
    w, x0 = 0.27, (0.045, 0.335, 0.69)
    r = 0.24
    t = np.linspace(-0.95, 0.95, 400)
    depth = {}
    for i, (name, color, k) in enumerate((('A', BLUE, r), ('B', ORANGE, r * 1.22))):
        ax = fig.add_axes([x0[i], 0.5, w, 0.4])
        ax.set(xlim=(-1.55, 1.55), ylim=(-1.15, 1.15), aspect='equal')
        ax.axis('off')
        star(ax, 0, 0, 1)
        ring = plt.Circle((0, 0), r * 1.22, fc=color, alpha=0.95 if i else 0.28, lw=0, zorder=4)
        ax.add_patch(ring)
        ax.add_patch(plt.Circle((0, 0), r, fc=INK, lw=0, zorder=5))
        word = 'opaque' if i else 'transparent'
        fig.text(x0[i] + w / 2, 0.95, f'Wavelength {name}: {word}', color=color, ha='center', va='center')
        bx = fig.add_axes([x0[i] + 0.03, 0.13, w - 0.05, 0.3])
        y = transit_curve(t, k) - 1
        depth[name] = -y.min()
        bx.plot(t, y, color=color)
        bx.set(xlim=(-0.95, 0.95), ylim=(-0.118, 0.012), xticks=[], yticks=[], xlabel='Time')
        if i == 0:
            bx.set_ylabel('Brightness')
        else:
            bx.axhline(-depth['A'], color=BLUE, lw=0.8, ls=(0, (4, 3)))
    # The spectrum: depth against wavelength
    fig.patches.append(
        plt.matplotlib.patches.FancyArrowPatch(
            (0.61, 0.6),
            (0.675, 0.6),
            transform=fig.transFigure,
            color=GREY,
            arrowstyle='-|>',
            mutation_scale=9,
        )
    )
    cx = fig.add_axes([x0[2] + 0.05, 0.13, 0.24, 0.68])
    lam = np.linspace(0, 1, 200)
    band = depth['A'] + (depth['B'] - depth['A']) * np.exp(-(((lam - 0.68) / 0.12) ** 2))
    cx.plot(lam, band * 100, color=GREY, zorder=1)
    for name, x, color in (('A', 0.2, BLUE), ('B', 0.68, ORANGE)):
        cx.plot(x, np.interp(x, lam, band) * 100, 'o', ms=6, color=color)
    lo, hi = depth['A'] * 100, depth['B'] * 100
    span = hi - lo
    cx.text(0.2, lo + 0.13 * span, 'A', color=BLUE, ha='center', va='center')
    cx.text(0.68, hi + 0.13 * span, 'B', color=ORANGE, ha='center', va='center')
    cx.set(xlim=(0, 1), ylim=(lo - 0.3 * span, hi + 0.35 * span), xticks=[], yticks=[])
    cx.set(xlabel='Wavelength', ylabel='Transit depth')
    fig.text(x0[2] + 0.17, 0.95, 'The spectrum', ha='center', va='center')
    return fig


if __name__ == '__main__':
    save(make)

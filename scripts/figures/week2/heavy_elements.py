"""Published amounts of heavy elements in WASP-39 b, relative to the Sun."""

from scripts.figures.common import BLUE, GREY, ORANGE, WIDE, plt, save

# Year, telescope and data, first author, kind, values (times the amount in the Sun)
STUDIES = (
    # Section 4.5: 151 (+48, -46), 68 percent interval
    ('Hubble, VLT and Spitzer', 'Wakeford et al. 2018', 'error', (151, 46, 48)),
    # Page 6: best grid model, "not possible to obtain a robust confidence interval"
    ('JWST, 3.0 to 5.5 µm', 'JWST ERS Team 2023', 'models', (10,)),
    # Methods: 3 model grids give about 10; the fourth grid (reduced chi squared 4.3, not 3.2 to 3.3) gives 100
    ('JWST, 0.5 to 5.5 µm', 'Rustamkulov et al. 2023', 'models', (10, 100)),
    # Photochemical models 7.1 to 8.0; models in balance with added sulfur dioxide 10 to 30
    ('JWST, 5 to 12 µm', 'Powell et al. 2024', 'ranges', (7.1, 8.0, 10, 30)),
)


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=WIDE)
    for i, (data, who, kind, v) in enumerate(STUDIES):
        y = -i
        if kind == 'error':
            ax.errorbar(v[0], y, xerr=[[v[1]], [v[2]]], fmt='o', ms=6, color=ORANGE, lw=1.6, capsize=3)
        elif kind == 'ranges':
            ax.plot(v[:2], [y, y], color=BLUE, lw=7, solid_capstyle='butt')
            ax.fill_between(v[2:], y - 0.11, y + 0.11, fc='none', ec=BLUE, lw=1.1)
            ax.text(6.3, y, 'with\nphotochemistry', color=GREY, ha='right', va='center', fontsize=8)
            ax.text(34, y, 'without\nphotochemistry', color=GREY, ha='left', va='center', fontsize=8)
        else:
            ax.plot(v, [y] * len(v), color=BLUE, lw=0.8, ls=(0, (2, 2)))
            ax.plot(v, [y] * len(v), 'o', ms=6, mfc='white', mec=BLUE, mew=1.4)
        ax.text(0.40, y + 0.13, data, ha='right', va='center', transform=ax.get_yaxis_transform())
        ax.text(0.40, y - 0.2, who, ha='right', va='center', color=GREY, fontsize=7.5).set_transform(
            ax.get_yaxis_transform()
        )
    ax.text(100, -1.7, 'worse fit', color=GREY, ha='center', va='center')
    ax.axvline(1, color=GREY, lw=0.8, ls=(0, (4, 3)))
    ax.text(1.1, 0.62, 'the Sun', color=GREY, ha='left', va='center')
    ax.set(xscale='log', ylim=(-3.55, 0.8), yticks=[], xlabel='Elements heavier than helium (Sun = 1)')
    ax.set_xlim(0.9 / (400 / 0.9) ** (0.42 / 0.58), 400)
    ax.set_xticks([1, 10, 100], ['1', '10', '100'])
    ax.spines['left'].set_visible(False)
    ax.spines['bottom'].set_bounds(0.9, 400)
    ax.xaxis.set_minor_locator(
        plt.FixedLocator([k * d for d in (1, 10, 100) for k in range(2, 10) if k * d < 400])
    )
    ax.xaxis.set_label_coords(0.71, -0.13)
    return fig


if __name__ == '__main__':
    save(make)

"""Temperature with depth in a mantle with conduction alone and with convection (sketch)."""

from scripts.figures.common import GREY, ORANGE, SIDE, np, plt, save


def make():
    """Return the figure."""
    fig, ax = plt.subplots(figsize=SIDE)
    z = np.linspace(0, 1, 400)
    d = 0.035
    # 2 thin layers with a steep change, and a slow rise between them
    t = 0.55 * (1 - np.exp(-z / d)) + 0.17 * z + 0.28 * np.exp(-(1 - z) / d)
    ax.axhspan(0, 0.09 * 2900, color='#DCE7EE', lw=0)
    ax.plot(z, z * 2900, color=GREY, ls='--')
    ax.plot(t, z * 2900, color=ORANGE)
    ax.set(xlim=(0, 1.06), ylim=(2900, 0), xlabel='Temperature', ylabel='Depth (km)')
    ax.set_xticks([0.05, 1], ['cold', 'hot'])
    ax.xaxis.set_minor_locator(plt.NullLocator())
    ax.set_yticks([0, 1000, 2000, 2900], ['0', '1,000', '2,000', '2,900'])
    ax.yaxis.set_minor_locator(plt.NullLocator())
    ax.text(0.98, 130, 'cold, stiff lithosphere', ha='right', va='center', color='#124F54')
    ax.text(0.25, 1750, 'only conduction,\nafter a very\nlong time', ha='center', va='center', color=GREY)
    ax.text(0.80, 1150, 'with\nconvection', ha='center', va='center', color=ORANGE)
    return fig


if __name__ == '__main__':
    save(make)

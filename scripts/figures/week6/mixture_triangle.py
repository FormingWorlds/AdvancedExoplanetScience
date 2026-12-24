"""All mixtures of iron, rock and water that fit the mass and the radius of TRAPPIST-1 f."""

from scripts.figures.common import INK, SIDE, np, save, sketch
from scripts.figures.week6._shared import IRON, ROCK, WATER, label, planet

M, R = 1.039, 1.045  # Agol et al. (2021), Table 6
H = np.sqrt(3) / 2


def make():
    """Return the figure."""
    fig, ax = sketch(SIDE, (-0.27, 1.27), (-0.105, 0.896))
    n = 40
    pts, rad = [], []
    for i in range(n + 1):
        for j in range(n + 1 - i):
            w, fe = i / n, j / n
            pts.append((fe + 0.5 * w, H * w))
            rad.append(planet(M, fe, w, 400)['r'])
    pts, rad = np.array(pts), np.array(rad)
    # Error of the radius at a fixed mass. The density is known to 0.027 (Table 6), so the
    # errors of mass and radius are correlated, and 0.0100 remains instead of 0.0155
    err = 0.0100
    d = (rad - R) / err
    band = ax.tricontourf(*pts.T, d, levels=[-2, -1, 1, 2], colors=['#D9CDE8', '#A98BCB', '#D9CDE8'])
    ax.tricontour(*pts.T, d, levels=[0], colors=[INK], linewidths=1.4)
    ax.plot([0, 1, 0.5, 0], [0, 0, H, 0], color=INK, lw=1, solid_joinstyle='round')
    # Marks at 25, 50 and 75 % on each side, drawn outwards
    for a, b, nx, ny in (((0, 0), (1, 0), 0, -1), ((1, 0), (0.5, H), H, 0.5), ((0.5, H), (0, 0), -H, 0.5)):
        for q in (0.25, 0.5, 0.75):
            tx, ty = a[0] + q * (b[0] - a[0]), a[1] + q * (b[1] - a[1])
            ax.plot([tx, tx + 0.022 * nx], [ty, ty + 0.022 * ny], color=INK, lw=1)
    label(ax, '100 % rock', (0, -0.055), color=ROCK, fontsize=9)
    label(ax, '100 % iron', (1, -0.055), color=IRON, fontsize=9)
    label(ax, '100 % water', (0.74, H - 0.02), color=WATER, fontsize=9)
    label(ax, 'exact values:\na line', (0.5, 0.46), fontsize=8)
    label(ax, 'with errors:\na band', (0.45, 0.30), fontsize=8, color='#4E2585')
    return fig


if __name__ == '__main__':
    save(make)

"""Methane and carbon monoxide in chemical balance, and the 3 layers of an atmosphere."""

from scripts.figures.common import BLUE, GREEN, GREY, OCHRE, ORANGE, VIOLET, WIDE, arrow, np, plt, save

# NASA polynomials (McBride et al. 2002, NASA/TP-2002-211556): 200 to 1000 K, and 1000 to 6000 K
NASA9 = {
    'CO': (
        (1.489045326e4, -2.922285939e2, 5.724527170, -8.176235030e-3, 1.456903469e-5, -1.087746302e-8,
         3.027941827e-12, -1.303131878e4, -7.859241350),
        (4.619197250e5, -1.944704863e3, 5.916714180, -5.664282830e-4, 1.398814540e-7, -1.787680361e-11,
         9.620935570e-16, -2.466261084e3, -1.387413108e1),
    ),
    'CH4': (
        (-1.766850998e5, 2.786181020e3, -1.202577850e1, 3.917619290e-2, -3.619054430e-5, 2.026853043e-8,
         -4.976705490e-12, -2.331314360e4, 8.904322750e1),
        (3.730042760e6, -1.383501485e4, 2.049107091e1, -1.961974759e-3, 4.727313040e-7, -3.728814690e-11,
         1.623737207e-15, 7.532066910e4, -1.219124889e2),
    ),
    'H2O': (
        (-3.947960830e4, 5.755731020e2, 9.317826530e-1, 7.222712860e-3, -7.342557370e-6, 4.955043490e-9,
         -1.336933246e-12, -3.303974310e4, 1.724205775e1),
        (1.034972096e6, -2.412698562e3, 4.646110780, 2.291998307e-3, -6.836830480e-7, 9.426468930e-11,
         -4.822380530e-15, -1.384286509e4, -7.978148510),
    ),
    'H2': (
        (4.078323210e4, -8.009186040e2, 8.214702010, -1.269714457e-2, 1.753605076e-5, -1.202860270e-8,
         3.368093490e-12, 2.682484665e3, -3.043788844e1),
        (5.608128010e5, -8.371504740e2, 2.975364532, 1.252249124e-3, -3.740716190e-7, 5.936625200e-11,
         -3.606994100e-15, 5.339824410e3, -2.202774769),
    ),
}  # fmt: skip
PRESSURE = 1.0  # bar
H2, CARBON, OXYGEN = 0.85, 2.69e-4, 4.90e-4  # part of H2; atoms per H atom (Asplund et al. 2009)


def gibbs(gas, t):
    """Return the Gibbs energy of 1 mole at 1 bar, divided by R T."""
    a = NASA9[gas][int(t > 1000)]
    k = np.arange(5)
    h = -a[0] / t**2 + a[1] * np.log(t) / t + sum(a[2 + i] * t**i / (i + 1) for i in k) + a[7] / t
    s = -a[0] / t**2 / 2 - a[1] / t + a[2] * np.log(t) + sum(a[2 + i] * t**i / i for i in k[1:]) + a[8]
    return h - s


def methane_and_monoxide(t, p=PRESSURE):
    """Return the parts of methane and carbon monoxide in balance: CO + 3 H2 = CH4 + H2O."""
    ln_k = gibbs('CO', t) + 3 * gibbs('H2', t) - gibbs('CH4', t) - gibbs('H2O', t)
    right = np.exp(ln_k) * p**2 * H2**3
    c, o = 2 * CARBON * H2, 2 * OXYGEN * H2
    lo, hi = -40.0, 0.0  # logarithm of the part of the carbon that is in methane
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        m = c * np.exp(mid)
        co = -c * np.expm1(mid)
        lo, hi = (mid, hi) if m * (o - co) < right * co else (lo, mid)
    m = c * np.exp(0.5 * (lo + hi))
    return m, c - m


def make():
    """Return the figure."""
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(WIDE[0], 3.1), width_ratios=[1.15, 1])
    t = np.linspace(500, 2000, 300)
    y = np.array([methane_and_monoxide(x) for x in t])
    ax.plot(t, y[:, 0], color=GREEN)
    ax.plot(t, y[:, 1], color=VIOLET, ls=(0, (5, 1.5)))
    ax.set(
        yscale='log', xlim=(500, 2000), ylim=(1e-8, 4e-3), xlabel='Temperature (K)', ylabel='Part of the gas'
    )
    ax.text(1640, 1.6e-6, 'methane', color=GREEN, ha='left', va='center')
    ax.text(800, 6e-6, 'carbon\nmonoxide', color=VIOLET, ha='right', va='center')
    ax.set_title('In balance, at 1 bar')

    bx.set(xlim=(0, 4), ylim=(0, 4.2))
    bx.axis('off')
    for i, (color, name, text) in enumerate(
        (
            (ORANGE, 'balance', 'fast reactions'),
            (BLUE, 'mixing', 'gas moves up too fast\nto react'),
            (OCHRE, 'ultraviolet light', 'splits molecules'),
        )
    ):
        bx.add_patch(plt.Rectangle((0.75, 0.15 + 1.3 * i), 3.25, 1.24, fc=color, alpha=0.16, lw=0))
        bx.text(2.6, 1.08 + 1.3 * i, name, color=color, ha='center', va='center', fontweight='medium')
        bx.text(2.6, 0.55 + 1.3 * i, text, ha='center', va='center', fontsize=8)
    arrow(bx, (0.35, 0.15), (0.35, 4.05), color=GREY)
    bx.text(0.13, 2.1, 'height', color=GREY, rotation=90, ha='center', va='center')
    arrow(bx, (0.95, 0.62), (1.35, 0.62), color=ORANGE)
    arrow(bx, (1.35, 0.42), (0.95, 0.42), color=ORANGE)
    arrow(bx, (1.12, 1.6), (1.12, 2.55), color=BLUE, lw=1.6)
    arrow(bx, (0.92, 3.85), (1.35, 3.0), color=OCHRE, lw=1.6)
    return fig


if __name__ == '__main__':
    save(make)

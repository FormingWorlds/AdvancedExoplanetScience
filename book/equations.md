---
myst:
  html_meta:
    description: "All equations of the MSc course Exoplanets on one page, with their conditions, an example in numbers, and the constants."
---

(equations)=

# Equations of the course

This page collects the numbered equations of all weeks.
The examples in the chapters use a few more, for instance for the water in magma and air together ({ref}`week 5 <week5>`) and for the chance to find no life ({ref}`week 8 <week8>`).
The number in brackets leads to the place in the chapter where the symbols and the source are explained.
An equation is only as good as its assumptions, so each entry also says when it holds.

## Week 1: Introduction and brief history of exoplanets

**Equilibrium temperature** {eq}`eq:w1-teq`

```{math}
T_{\rm eq} = T_\star \sqrt{\frac{R_\star}{2a}} \left(1-A\right)^{1/4}
```

- **Holds when** the whole planet has one temperature and no heat source of its own. It does not include the greenhouse effect, so it is not the temperature of a surface.
- **Example:** Earth with an albedo of 0.3 has 255 K.

**Velocity of the star** {eq}`eq:w1-rv`

```{math}
K = \left(\frac{2\pi G}{P}\right)^{1/3} \frac{m_{\rm p}\sin i}{\left(M_\star+m_{\rm p}\right)^{2/3}} \frac{1}{\sqrt{1-e^{2}}}
```

- **Holds when** one planet moves its star. The measurement gives only the minimum mass $m_{\rm p}\sin i$.
- **Example:** Jupiter moves the Sun by 12.5 m/s, and Earth moves it by 0.089 m/s.

**Depth of a transit** {eq}`eq:w1-depth`

```{math}
\delta \simeq \left(\frac{R_{\rm p}}{R_\star}\right)^{2}
```

- **Holds when** the disk of the star is equally bright everywhere. Real stars are darker at the edge.
- **Example:** Jupiter blocks 1.0 percent of the light of the Sun, and Earth blocks 84 parts per million.

## Week 2: Observations and atmospheric retrievals

**Pressure against height** {eq}`eq:w2-pressure`

```{math}
P(z) = P_0\, e^{-z/H}
```

- **Holds when** temperature, gravity and gas are the same at all heights.
- **Example:** three scale heights above the ground the pressure is 5 percent of the pressure at the ground.

**Scale height** {eq}`eq:w2-scale-height`

```{math}
H = \frac{k_{\mathrm{B}}\,T}{\mu\, m_{\mathrm{H}}\, g}
```

- **Holds when** the gas is well mixed, so that one mean particle mass $\mu$ describes it.
- **Example:** 8.4 km on Earth and 920 km on the hot giant planet WASP-39 b.

**Signal of an atmosphere in a transit** {eq}`eq:w2-signal`

```{math}
\Delta \delta \approx \frac{2\, R_{\mathrm{p}}\, n\, H}{R_{\star}^{2}}
```

- **Holds when** the ring of atmosphere is much thinner than the radius of the planet. Clouds make the number $n$ smaller.
- **Example:** one scale height gives 425 parts per million for WASP-39 b, but only 0.2 for Earth in front of the Sun.

## Week 3: Planet formation and demographics

**Time to collect gas** {eq}`eq:w3-gas-time`

```{math}
\tau_{\rm g} \sim 10^{8} \left(\frac{M_{\rm core}}{M_\oplus}\right)^{-2.5} \left(\frac{\kappa_{\rm gr}}{1\ {\rm cm^2\,g^{-1}}}\right)\ {\rm yr}
```

- **Holds when** the core no longer receives solid pieces. It is a fit to calculated models, and the time until the envelope is as heavy as the core is two to three times longer.
- **Example:** 0.3 million years for a core of 10 Earth masses and an opacity of 1 cm²/g.

**Number of planets per star** {eq}`eq:w3-occurrence`

```{math}
f = \sum_{j=1}^{n_{\rm det}} \frac{1}{p_j\, n_{\star,j}}, \qquad p_j \simeq \frac{R_\star}{a_j}
```

- **Holds when** the orbits point in random directions and we know around how many stars each planet would have been visible.
- **Example:** 40 planets with a period of 10 days, visible around 8000 stars, correspond to about 0.1 planets per star.

## Week 4: Atmospheric escape

**Jeans parameter** {eq}`eq:w4-jeans`

```{math}
\begin{aligned}
\lambda &= \frac{G M_{\rm p} m}{k_{\rm B} T r} = \left(\frac{v_{\rm esc}}{v_{\rm th}}\right)^{2} \\
v_{\rm esc} &= \sqrt{\frac{2GM_{\rm p}}{r}}, \quad v_{\rm th}=\sqrt{\frac{2k_{\rm B}T}{m}}
\end{aligned}
```

- **Holds when** the particles have the speeds of a gas in balance, and we use the values at the exobase. A large value means that almost no particle escapes in this way.
- **Example:** about 7 for hydrogen atoms at the exobase of Earth, and 112 for oxygen atoms.

**Energy limit** {eq}`eq:w4-energy`

```{math}
\dot{M} \simeq \varepsilon \, \frac{\pi F_{\rm XUV} R_{\rm p}^{3}}{G M_{\rm p}}
```

- **Holds when** the energy of the XUV light, and not the supply of gas from below, limits the loss. The efficiency $\varepsilon$ is uncertain.
- **Example:** 87 million kg per second for a sub-Neptune of 5 Earth masses at 0.1 au from a young star, with an efficiency of 0.1.

## Week 5: Interior and atmospheric evolution

**Time to become solid** {eq}`eq:w5-cooling`

```{math}
\begin{aligned}
t_{\rm cool} &\approx \frac{M_{\rm m}\left(c_p\,\Delta T + L\right)}{4\pi R^2\,F_{\rm net}}\\[4pt]
F_{\rm net} &= \begin{cases} \sigma T_{\rm s}^4 & \text{no atmosphere}\\ F_{\rm limit} - F_{\rm abs} & \text{steam} \end{cases}
\end{aligned}
```

- **Absorbed sunlight:** $F_{\rm abs} = \sigma T_{\rm eq}^4$, with the equilibrium temperature {eq}`eq:w1-teq`. The limit $F_{\rm limit}$ is about 280 W/m² for a planet like Earth.
- **Holds when** the heat loss stays the same during the whole time, and when the planet absorbs less sunlight than the radiation limit. The result is an order of magnitude.
- **Example:** Earth needs about 440 years without an atmosphere and about 3.5 million years under thick steam.

**Water in magma** {eq}`eq:w5-solubility`

```{math}
X_{\rm H_2O} = S\,\sqrt{p_{\rm H_2O}}, \qquad S = 524\ \text{ppm bar}^{-1/2}
```

- **Holds when** the magma is molten mantle rock in balance with the gas. The experiments reach 0.027 bar, and higher pressures are an extrapolation.
- **Example:** at 100 bar of water vapour the magma holds 0.52 percent of water by mass.

## Week 6: Exoplanetary geophysics

**Rayleigh number** {eq}`eq:w6-rayleigh`

```{math}
\mathrm{Ra} = \frac{\rho\, g\, \alpha\, \Delta T\, D^{3}}{\kappa\, \eta}
```

- **Holds when** one value of each property describes the whole mantle. The viscosity $\eta$ is known only to a factor of ten or worse.
- **Example:** 7.3 million for the mantle of Earth with $\eta = 10^{22}$ Pa s. Convection starts at about 1000.

**Heat flux of a convecting mantle** {eq}`eq:w6-flux`

```{math}
q \approx k\, \frac{\Delta T}{D} \left(\frac{\mathrm{Ra}}{\mathrm{Ra}_{c}}\right)^{1/3}, \quad \mathrm{Ra}_{c} \approx 1000
```

- **Holds when** the cold top of the mantle takes part in the flow, as moving plates do, and when the Rayleigh number is above its critical value.
- **Example:** about 0.07 W/m² for the values above, or 34 TW for the whole Earth. The measured value is 47 TW.

## Week 7: Exoplanet atmospheres with JWST

**Depth of an eclipse** {eq}`eq:w7-eclipse`

```{math}
\delta_{\rm ecl} = \left(\frac{R_{\rm p}}{R_\star}\right)^{2} \frac{\exp\left(hc/\lambda k_{\rm B}T_\star\right)-1}{\exp\left(hc/\lambda k_{\rm B}T_{\rm day}\right)-1}
```

- **Holds when** planet and star are black bodies and the planet reflects no light at this wavelength.
- **Example:** a bare rock at 1030 K gives 360 parts per million for LHS 3844 b at 4.5 µm.

**Temperature of the day side** {eq}`eq:w7-day-side`

```{math}
T_{\rm day} = T_\star\,\sqrt{\frac{R_\star}{a}}\;\left[f\,(1-A_{\rm B})\right]^{1/4}
```

- **Holds when** all heat comes from the star. The factor $f$ is 2/3 if no heat reaches the night side, and 1/4 if the heat spreads over the whole planet.
- **Example:** 1030 K and 806 K for LHS 3844 b, if it absorbs all light.

## Week 8: Habitability and biosignatures

**Edges of the habitable zone** {eq}`eq:w8-distance`

```{math}
d = 1\,\mathrm{au}\,\sqrt{\frac{L/L_\odot}{S_\mathrm{eff}}}
```

- **Holds when** the climate model behind $S_\mathrm{eff}$ fits the planet: a rocky planet with nitrogen, carbon dioxide and water, in a model without clouds.
- **Example:** $S_\mathrm{eff} = 1.015$ puts the inner edge of the Sun at 0.99 au.

**Bayes' theorem for a detection** {eq}`eq:w8-bayes`

```{math}
\begin{aligned}
P(\mathrm{life}\,|\,D) &= \frac{P(D\,|\,\mathrm{life})\,P(\mathrm{life})}{P(D)}\\[4pt]
P(D) &= P(D\,|\,\mathrm{life})\,P(\mathrm{life})\\
&\;\; + P(D\,|\,\mathrm{no\ life})\,\left[1-P(\mathrm{life})\right]
\end{aligned}
```

- **Holds** always, but for a real planet we know neither the prior nor the rate of false positives.
- **Example:** life exists on 1 percent of the planets (the prior), and the gas appears on 80 percent of the planets with life and on 10 percent of those without life. After a detection, the probability of life is 7.5 percent.

## One letter, several meanings

The papers of the field use the same letter for different quantities, and so do the chapters.

| Letter | Meanings |
|---|---|
| $P$ | orbital period (week 1), pressure (week 2), probability (week 8) |
| $f$ | planets per star (week 3), heat transport (week 7), part of the planets with life (week 8) |
| $p$ | chance of a transit (week 3), pressure of water vapour (week 5) |
| $n$ | number of scale heights (week 2), number of planets or stars (week 3) |
| $\kappa$ | opacity (week 3), thermal diffusivity (week 6) |
| $S$ | solubility constant (week 5), starlight as $S_\mathrm{eff}$ (week 8) |
| $e$ | eccentricity of an orbit (week 1), the number 2.718 (week 2) |
| $L$ | heat from freezing one kilogram of magma (week 5), light of a star (week 8) |
| $D$ | depth of the mantle (week 6), detection (week 8) |
| $\lambda$ | Jeans parameter (week 4), wavelength (week 7) |

## Constants and units

| Quantity | Symbol | Value |
|---|---|---|
| Constant of gravity | $G$ | 6.674 × 10⁻¹¹ m³ kg⁻¹ s⁻² |
| Boltzmann constant | $k_{\rm B}$ | 1.381 × 10⁻²³ J K⁻¹ |
| Stefan-Boltzmann constant | $\sigma$ | 5.670 × 10⁻⁸ W m⁻² K⁻⁴ |
| Planck constant | $h$ | 6.626 × 10⁻³⁴ J s |
| Speed of light | $c$ | 2.998 × 10⁸ m s⁻¹ |
| Mass of the hydrogen atom | $m_{\rm H}$ | 1.674 × 10⁻²⁷ kg |
| Astronomical unit | au | 1.496 × 10¹¹ m |
| Mass and radius of the Sun | $M_\odot$, $R_\odot$ | 1.988 × 10³⁰ kg, 6.957 × 10⁸ m |
| Light of the Sun per second | $L_\odot$ | 3.828 × 10²⁶ W |
| Mass and radius of Jupiter | $M_{\rm J}$, $R_{\rm J}$ | 1.898 × 10²⁷ kg, 7.149 × 10⁷ m (at the equator, the unit for exoplanets) or 6.991 × 10⁷ m (mean, used in week 1) |
| Mass and radius of Earth | $M_\oplus$, $R_\oplus$ | 5.972 × 10²⁴ kg, 6.371 × 10⁶ m |
| Pressure | 1 bar | 10⁵ Pa |
| Year | 1 yr | 3.156 × 10⁷ s |

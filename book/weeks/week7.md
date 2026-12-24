(week7)=

# Week 7: Exoplanet atmospheres with JWST

Which rocky planets have atmospheres, what phase curves measure, and how these atmospheres move.

## Sessions

| Session | Date | Time | Room | Led by |
|---|---|---|---|---|
| Lecture | Tue 23 Mar | 13:00 to 15:00 | 5419.0257 | Ioannis Panagiotou |
| Tutorial | Thu 25 Mar | 11:00 to 13:00 | 5419.0257 | Ioannis Panagiotou |
| Discussion | Thu 25 Mar | 15:00 to 17:00 | 5419.0257 | Emeline Decocq, Saphira Brandenberger |

## Materials

| Material | Link |
|---|---|
| Lecture slides | [Slides of week 7 (PDF)](../_static/slides/week7.pdf) |
| Papers for the student talks | Coming soon |
| Worksheet | Coming soon |

```{admonition} Learning goals
:class: tip
After this week you can

- explain how a secondary eclipse measures the temperature of the day side, and calculate this temperature for a dark rock and for a planet with thick air,
- read the day side, the night side and the shift of the hottest point from a phase curve,
- judge for a rocky planet whether the data exclude thick air, thin air or no air at all,
- describe how the heating of one side drives winds, and how clouds change what we see.
```

This chapter builds on {ref}`week 2 <week2>`, and it goes one step further.
Three terms return from there.
A transmission spectrum is the starlight that passes through the edge of the atmosphere during a transit.
An emission spectrum is the heat of the planet itself, split by wavelength.
A retrieval searches for all atmospheres that agree with a spectrum.
Until now we treated a planet as one point with one temperature.
The James Webb Space Telescope (JWST) can now compare the day side of a planet with its night side, and its morning with its evening.
Two questions follow from this, and they lead through the chapter: which rocky planets have air, and how does the air of hot planets move?

## Which rocky planets have atmospheres?

Most known rocky planets orbit stars that are smaller than the Sun {cite:p}`Kreidberg2019`, and the easiest ones to study are very close to a small red star, an M dwarf.
At such a distance locked rotation is expected ({ref}`week 1 <week1>`): one side of the planet always sees the star, and the other side has permanent night.
This makes a simple test possible.
Rock does not move, so it cannot bring heat to the night side.
Air can.
To find air, we therefore measure how the temperature is spread over the planet.

### An eclipse is a thermometer

Many planets that transit in front of their star also pass behind it half an orbit later.
This is the **secondary eclipse**.
Just before it, the day side of the planet faces us, and we receive the light of the star and of the planet together.
During the eclipse the planet is hidden, and only the light of the star remains ({numref}`fig:w7-orbit-light-curve`).
The size of the drop is the light of the day side alone.
We do not need to separate the planet from the star on the sky, because the orbit does it for us.

```{figure} ../figures/week7/orbit_light_curve.avif
:name: fig:w7-orbit-light-curve
:width: 100%
:align: center

One orbit of a planet with locked rotation. Left: four positions, seen from above, with the day side in the bright colour. Right: the light of star and planet together against the orbital phase, which counts from 0 at one transit to 1 at the next. The disks above the curve show the face of the planet that we see at that time. The changes are drawn far too large. Course-original figure ({script}`week7/orbit_light_curve`).
```

The drop is tiny, usually less than one part in a thousand for a rocky planet.
It is therefore given in parts per million (ppm).
We measure it in the infrared, where the star is less bright and the planet emits most of its heat.
If planet and star are black bodies, the depth of the eclipse is {cite:p}`Cowan2011`

```{math}
:label: eq:w7-eclipse
\delta_{\rm ecl} = \left(\frac{R_{\rm p}}{R_\star}\right)^{2} \frac{B_\lambda(T_{\rm day})}{B_\lambda(T_\star)} = \left(\frac{R_{\rm p}}{R_\star}\right)^{2} \frac{\exp\left(hc/\lambda k_{\rm B}T_\star\right)-1}{\exp\left(hc/\lambda k_{\rm B}T_{\rm day}\right)-1}
```

$R_{\rm p}$ and $R_\star$ are the radii of planet and star, $B_\lambda$ is the brightness of a black body at the wavelength $\lambda$, $h$ is the constant of Planck, $c$ the speed of light and $k_{\rm B}$ the constant of Boltzmann.
$T_{\rm day}$ is the temperature of the day side.
$T_\star$ is here the temperature of a black body that is as bright as the star at this wavelength.
The transit gives the first factor, so the eclipse gives $T_{\rm day}$.

A temperature that we obtain in this way is a **brightness temperature**: the temperature of a black body with the same brightness at the same wavelength.
It is not always the temperature of the ground.
If the air absorbs at this wavelength, we see a higher and often colder layer.

{cite:t}`Cowan2011` used this step from brightness to temperature for 24 hot planets.
They found that the six hottest ones carry little heat to their night sides, while the cooler ones show a large variety.

### How hot is a rock without air?

A measured temperature says little until we know what to expect.
The expected temperature of the day side is {cite:p}`Koll2019`

```{math}
:label: eq:w7-day-side
T_{\rm day} = T_\star\,\sqrt{\frac{R_\star}{a}}\;\left[f\,(1-A_{\rm B})\right]^{1/4}
```

$a$ is the distance of the planet from its star and $A_{\rm B}$ the albedo, the part of the starlight that the planet reflects.
Here $T_\star$ is the normal surface temperature of the star.
The factor $f$ describes the **heat transport** from the day side to the night side.
Without any transport $f = 2/3$, because the day side keeps all its heat.
With full transport $f = 1/4$, because the heat is spread evenly over the planet.

```{admonition} Example in numbers
:class: note
LHS 3844 b orbits a star of 3036 K at a distance of 7.1 star radii.
With an albedo of 0, a bare rock ($f = 2/3$) has a day side of 1029 K, and a planet with full heat transport ($f = 1/4$) has 805 K.
At a wavelength of 4.5 micrometres, Eq. {eq}`eq:w7-eclipse` turns these temperatures into eclipse depths of 359 and 147 ppm.
The measured values are 1040 ± 40 K and 380 ± 40 ppm {cite:p}`Kreidberg2019`.
The bare rock fits.
```

A dark rock without air is thus the hottest day side that is possible.
{numref}`fig:w7-three-planets` shows why.
Without air the day side is hot and the night side is very cold, so the light of the planet changes strongly during an orbit.
Thin air moves a part of the heat.
Thick air makes both sides almost equally warm, and the light of the planet hardly changes.

```{figure} ../figures/week7/three_planets.avif
:name: fig:w7-three-planets
:width: 100%
:align: center

Three dark planets that receive the same starlight. Top: temperature of the planet, seen from the side, with the star on the left. Bottom: light of the planet against the orbital phase, with the eclipse at phase 0.5. The more heat the air moves, the flatter is the curve. Schematic: a fixed part of the heat (0, 50 and 95 percent) is spread evenly. Course-original figure ({script}`week7/three_planets`).
```

{numref}`fig:w7-day-side` compares five rocky planets with this expectation.
The upper line is the dark rock, and the lower line is a dark planet with full heat transport.
LHS 3844 b and TRAPPIST-1 b lie on or near the upper line.
TRAPPIST-1 c lies between the lines.
The two hottest planets, 55 Cancri e and TOI-561 b, lie even below the lower line.

```{figure} ../figures/week7/day_side_temperature.avif
:name: fig:w7-day-side
:width: 75%
:align: center

Temperature of the day side against the energy that the planet receives, for five rocky planets. The lines show Eq. {eq}`eq:w7-day-side` with an albedo of 0, for no heat transport (solid) and for full heat transport (dashed). The points are brightness temperatures at different wavelengths: 4.5 micrometres for LHS 3844 b {cite:p}`Kreidberg2019`, 15 micrometres for TRAPPIST-1 b and c {cite:p}`Gillon2026`, 6.3 to 11.8 micrometres for 55 Cancri e {cite:p}`Hu2024` and 3 to 5 micrometres for TOI-561 b {cite:p}`Teske2025`, where the bar is the range of three analyses. Received energy from the NASA Exoplanet Archive {cite:p}`Christiansen2025`, 24 December 2026. Course-original figure ({script}`week7/day_side_temperature`).
```

A cold day side has more than one possible reason.
The factor $1-A_{\rm B}$ in Eq. {eq}`eq:w7-day-side` shows the first problem: a bright rock that reflects much light also has a cold day side, and it imitates air.
{cite:t}`Koll2019` describe this test in detail, and they think that such bright surfaces are unlikely on planets between 300 and 880 K.
{cite:t}`Hammond2025` repeated the question with simulations of many surfaces and atmospheres, and they are less optimistic.
Even a hot day side does not prove that air is missing, because some thick atmospheres can look as bright as a black body in one wavelength band.
They propose a better proof: light from the night side.
A rock cannot warm its night side, so heat from there needs air.

### LHS 3844 b: a dark bare rock

LHS 3844 b has 1.3 Earth radii and orbits a small red star in only 11 hours.
{cite:t}`Kreidberg2019` observed it for 100 hours with the space telescope Spitzer, and {numref}`fig:w7-kreidberg-curve` shows the light of the planet during its orbit.
Three results agree with a rock without air.
The day side has 1040 ± 40 K, which is the value of a dark bare rock.
The night side is not detected.
The curve is symmetric, so the hottest point lies directly below the star (−6 ± 6 degrees).

<!-- Fig. 1 of Kreidberg et al. 2019 -->
```{figure} ../figures/week7/kreidberg_2019_curve.avif
:name: fig:w7-kreidberg-curve
:width: 100%
:align: center

Light of the planet LHS 3844 b in parts per million of the starlight, against the orbital phase, at 4.5 micrometres (a), and the temperature map that fits it (b). The eclipse is at phase 0.5, where the light falls to zero. The light is also close to zero near the phases 0 and 1, when we see the night side. The data contain no information about north and south. Reproduced from {cite:t}`Kreidberg2019`.
```

How much air does this exclude?
{numref}`fig:w7-kreidberg-pressure` compares the measured depth with model atmospheres of oxygen and carbon dioxide.
More air moves more heat to the night side, and more carbon dioxide absorbs more light at 4.5 micrometres.
Both make the eclipse shallower.
All atmospheres with more than 10 bar are excluded, whatever they are made of in this set of models.
For comparison, Venus has a surface pressure of about 90 bar.
An atmosphere of pure carbon dioxide is excluded down to 0.006 bar, the pressure on Mars, but thin oxygen with little carbon dioxide still fits.
The authors use a second argument against such thin air: over the life of the planet, the wind of the star would remove it.
This step is a model and not a measurement.

<!-- Fig. 3 of Kreidberg et al. 2019 -->
```{figure} ../figures/week7/kreidberg_2019_pressure.avif
:name: fig:w7-kreidberg-pressure
:width: 80%
:align: center

Predicted eclipse depth of LHS 3844 b against the surface pressure, for oxygen mixed with different amounts of carbon dioxide. The black line with the grey band is the measured depth with its error. Models with thick air fall far below the band. Reproduced from {cite:t}`Kreidberg2019`.
```

### TRAPPIST-1 b and c: one clear case and one open case

The seven planets of TRAPPIST-1 ({ref}`week 1 <week1>`) are the best known rocky planets with moderate temperatures.
{cite:t}`Greene2023` observed five eclipses of the innermost planet with JWST at 15 micrometres, a wavelength at which carbon dioxide absorbs.
The eclipse appears in each of the five observations, and together they give a depth of 861 ± 99 ppm ({numref}`fig:w7-greene-eclipse`).
This corresponds to 503 K, and a black rock without heat transport would have 508 K.
Full heat transport would give about 400 K, which does not agree with the data.

<!-- Fig. 1a of Greene et al. 2023 -->
```{figure} ../figures/week7/greene_2023_eclipse.avif
:name: fig:w7-greene-eclipse
:width: 95%
:align: center

Secondary eclipse of TRAPPIST-1 b at 15 micrometres, from five observations together. Vertical axis: light of the planet in parts per million of the starlight. Horizontal axis: orbital phase. The grey points are single measurements, the black points are averages, and the red line is the model with a drop of 861 ppm. The panel with the residuals is left out. Reproduced from {cite:t}`Greene2023`.
```

TRAPPIST-1 c receives half as much light.
{cite:t}`Zieba2023` measured its eclipse at the same wavelength and found 380 ± 31 K, between the 430 K of a dark rock and the 340 K of a planet with full heat transport.
This excludes thick carbon dioxide without clouds, down to 0.1 bar for the pure gas.
It does not decide between a bare rock and thin air.

The next step was to look for the night side.
{cite:t}`Gillon2026` observed the system for 59 hours without a break ({numref}`fig:w7-gillon-curve`).
Planet b has a day side of 490 ± 17 K, no clear light from its night side and no shift of the peak.
It is therefore unlikely to have more than a trace of air.
Planet c has a day side of 369 ± 23 K, and the light of its night side is 62 ppm with an error of about 50 ppm.
A rock that is brighter than that of planet b fits, and so does thin air of oxygen with little greenhouse gas.
For both planets, atmospheres of 1 bar or more with a strong greenhouse effect are very unlikely.

<!-- Fig. 1b of Gillon et al. 2026 -->
```{figure} ../figures/week7/gillon_2026_curve.avif
:name: fig:w7-gillon-curve
:width: 75%
:align: center

Light of the TRAPPIST-1 system at 15 micrometres against time in days, relative to the star. The curve is the sum of the star and of the planets b and c. It rises and falls because the two day sides turn toward us and away from us. The red line leaves the panel at the transits, whose names stand at the top. Each eclipse makes a short dip ("occultation"), and the steep peaks are small flares of the star. Reproduced from {cite:t}`Gillon2026`.
```

### Two hot planets that are too cold

55 Cancri e has 1.95 Earth radii and an equilibrium temperature of about 2,000 K, so its day side must be molten rock.
{ref}`Week 6 <week6>` introduced such lava planets.
Molten rock is dark, and a dark planet without air would have a day side of 2511 K.
{cite:t}`Hu2024` measured only 1796 ± 88 K with JWST.
A thin vapour of hot rock is not enough to explain this difference.
The spectrum in {numref}`fig:w7-hu-spectrum` is much closer to models with carbon dioxide or carbon monoxide.
The authors conclude that the planet has an atmosphere that comes out of its magma ocean and is refilled from there, as in the outgassing of {ref}`week 5 <week5>`.

<!-- Fig. 3 of Hu et al. 2024 -->
```{figure} ../figures/week7/hu_2024_spectrum.avif
:name: fig:w7-hu-spectrum
:width: 85%
:align: center

Eclipse depth of 55 Cancri e against wavelength, from 3 to 12 micrometres. Black points with errors: JWST. Grey: older data of Spitzer. The red model is a lava world with only a vapour of rock, and the other coloured models have an atmosphere with carbon or nitrogen gases. The dashed lines are black bodies. Only the points above 6 micrometres show the absolute depth. The points between 4 and 5 micrometres were moved to a mean of 60 ppm, so that only their shape counts. Reproduced from {cite:t}`Hu2024`.
```

The picture became less simple when {cite:t}`Patel2024` compared five eclipses at 4.5 micrometres, one of which is the eclipse of Hu and colleagues.
Four of the five lie within one week.
The depth grows from 7 ± 9 ppm, which is no detection, to 119 ppm ({numref}`fig:w7-cancri-eclipses`).
A stable atmosphere does not change like this.
Gas that comes out of the magma ocean in bursts can be the reason, and so can a patchy ring of dust around the star.
The low value of the first visit depends on the data analysis: two other methods find about 50 ppm.

```{figure} ../figures/week7/cancri_eclipses.avif
:name: fig:w7-cancri-eclipses
:width: 65%
:align: center

Eclipse depth of 55 Cancri e at 4.5 micrometres for five visits of JWST, with errors. The first depth is consistent with zero. Values from Table 1 of {cite:t}`Patel2024`. Course-original figure ({script}`week7/cancri_eclipses`).
```

TOI-561 b is a second case.
Its density of 4.3 g/cm³ is low for a rocky planet, which was the first hint of a thick atmosphere.
{cite:t}`Teske2025` measured a day side between 1800 and 2150 K, depending on the analysis, but a bare rock would have 2950 K.
No single gas is detected, so the evidence is the low temperature alone.

### Back to the cosmic shoreline

{ref}`Week 4 <week4>` introduced the cosmic shoreline of {cite:t}`Zahnle2017`.
In the solar system, a line separates the bodies with air from the bodies without air: the received energy $I$ grows with the fourth power of the escape velocity $v$, $I \propto v^4$.
Gravity holds the air, and the energy of the star removes it.
Now we can test the line with rocky exoplanets ({numref}`fig:w7-shoreline`).

```{figure} ../figures/week7/shoreline_today.avif
:name: fig:w7-shoreline
:width: 85%
:align: center

Received energy against escape velocity for the solar system and for the five rocky planets of this section. Both axes are logarithmic. The dashed line is the cosmic shoreline, $I \propto v^4$, at the place where {cite:t}`Zahnle2017` drew it by eye. In the simple picture, planets in the blue area can keep their air. Values of the exoplanets from the NASA Exoplanet Archive {cite:p}`Christiansen2025`, 24 December 2026. Course-original figure ({script}`week7/shoreline_today`).
```

The result is mixed.
LHS 3844 b lies on the side without air, close to the line, and this agrees with the data.
55 Cancri e and TOI-561 b lie far on the side without air, but they show evidence for it.
A magma ocean that refills the atmosphere is one possible explanation.
TRAPPIST-1 b lies on the side with air and shows none.
One reason can be the kind of light: small stars emit a larger part of their energy as X-rays and ultraviolet light, which drive the escape, and the axis counts all light together.
The shoreline is thus a trend that we can test, and not a law that tells us which planet has air.

(week7)=

# Week 7: Exoplanet atmospheres with JWST

Which rocky planets have atmospheres, what phase curves measure, and how the atmospheres of hot planets move.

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
- judge for a rocky planet whether the data exclude thick air, also exclude thin air, or show that there is air,
- describe how the heating of one side drives winds, and how clouds change what we see.
```

The last three weeks explained how a rocky planet loses its air and how its interior can replace it, and now we look for this air.
In {ref}`week 2 <week2>` we used spectra to find gases, and here we use them to compare places on a planet.
A transmission spectrum is the starlight that passes through the edge of the atmosphere during a transit, whereas an emission spectrum is the heat of the planet itself, split by wavelength.
Until now we mostly treated a planet as one point with one temperature.
In {ref}`week 2 <week2>` the light of the day side already told us something about the air of HD 209458 b and GJ 486 b.
The day side and the night side of a planet can differ by hundreds of degrees.
The James Webb Space Telescope (JWST) can now compare the day side of a planet with its night side, and its morning with its evening.
Two questions lead through the chapter: which rocky planets have air, and how does the air of hot planets move?

## Which rocky planets have atmospheres?

Many of the best rocky planets to study orbit small red stars, the M dwarfs of {ref}`week 1 <week1>`, because a small star makes the signals of its planets large compared with its own light.
These planets are very close to their star, where the rotation is expected to be locked.
One side then always sees the star, and the other side has permanent night.
Rock cannot move heat to the night side, whereas air can, so the temperatures of the two sides tell us whether a planet has enough air to move heat.

### An eclipse is a thermometer

A planet that transits its star often also passes behind it half an orbit later.
The drop of the light in this secondary eclipse is the light of the day side alone ({ref}`week 2 <week2>`, {numref}`fig:w7-orbit-light-curve`).

```{figure} ../figures/week7/orbit_light_curve.avif
:name: fig:w7-orbit-light-curve
:width: 100%
:align: center

One orbit of a planet with locked rotation. Left: four positions, seen from above, with the day side in the bright colour. Right: the light of star and planet together against the orbital phase, which counts from 0 at one transit to 1 at the next. The disks above the curve show the face of the planet that we see at that time. The changes are drawn far too large. Course-original figure ({script}`week7/orbit_light_curve`).
```

The depth of the drop is stated in parts per million (ppm), because it is usually smaller than one part in a thousand for a rocky planet.
We measure it in the infrared, where the star is less bright and the planet emits most of its heat.
If planet and star are black bodies, the depth of the eclipse is {cite:p}`Cowan2011`

```{math}
:label: eq:w7-eclipse
\delta_{\rm ecl} = \left(\frac{R_{\rm p}}{R_\star}\right)^{2} \frac{B_\lambda(T_{\rm day})}{B_\lambda(T_\star)} = \left(\frac{R_{\rm p}}{R_\star}\right)^{2} \frac{\exp\left(hc/\lambda k_{\rm B}T_\star\right)-1}{\exp\left(hc/\lambda k_{\rm B}T_{\rm day}\right)-1}
```

Here $R_{\rm p}$ and $R_\star$ are the radii of planet and star, and $B_\lambda$ is the brightness of a black body at the wavelength $\lambda$.
The constants are those of Planck ($h$) and Boltzmann ($k_{\rm B}$) and the speed of light $c$.
$T_{\rm day}$ is the temperature of the day side, and $T_\star$ is the surface temperature of the star.
The transit determines the first factor, so the depth of the eclipse determines $T_{\rm day}$.
However, careful studies replace $B_\lambda(T_\star)$ by the measured or modelled spectrum of the star, because a real star is not exactly a black body.

A temperature that we obtain in this way is a **brightness temperature**, which means the temperature of a black body with the same brightness at the same wavelength.
It is not always the temperature of the ground, because we see a higher and often colder layer if the air absorbs at this wavelength.

### How hot is a rock without air?

A measured temperature tells us something only when we compare it with an expected one.
For the day side, the expected temperature is {cite:p}`Koll2019`

```{math}
:label: eq:w7-day-side
T_{\rm day} = T_\star\,\sqrt{\frac{R_\star}{a}}\;\left[f\,(1-A_{\rm B})\right]^{1/4}
```

Here $a$ is the distance of the planet from its star, and $A_{\rm B}$ is the Bond albedo ($A$ in {ref}`week 1 <week1>`), the part of all starlight that the planet reflects.
The factor $f$ describes the **heat transport** from the day side to the night side.
Without any transport, each place emits the heat that it absorbs.
Just before the eclipse the hottest places face us, and the mean over the visible disk leads to $f = 2/3$.
Full transport spreads the heat evenly over the planet and leads to $f = 1/4$, so that $T_{\rm day}$ is the equilibrium temperature of {ref}`week 1 <week1>`.

```{admonition} Example in numbers
:class: note
The rocky planet LHS 3844 b orbits a star of 3036 K at a distance of 7.1 star radii {cite:p}`Zieba2026`, and the ratio of the radii is $R_{\rm p}/R_\star = 0.0641$ {cite:p}`Kreidberg2019`.
With an albedo of 0, a bare rock ($f = 2/3$) has a day side of 1030 K, and a planet with full heat transport ($f = 1/4$) is at 806 K.
At a wavelength of 4.5 micrometres, Eq. {eq}`eq:w7-eclipse` turns these temperatures into eclipse depths of 360 and 148 ppm.
The measured values are 1040 ± 40 K and 380 ± 40 ppm {cite:p}`Kreidberg2019`.
Therefore, the bare rock fits, and the planet with full heat transport does not.
```

A dark rock without air thus has the hottest day side that is possible in this simple picture.
Because its night side is very cold, the light of the planet changes strongly during an orbit ({numref}`fig:w7-three-planets`).
Very thin air moves almost no heat, so the planet looks like bare rock unless the gas absorbs strongly at the observed wavelength {cite:p}`Kreidberg2019`.
Air of medium thickness moves a part of the heat to the night side, whereas thick air makes both sides almost equally warm, so that the light of the planet hardly changes.

```{figure} ../figures/week7/three_planets.avif
:name: fig:w7-three-planets
:width: 100%
:align: center

Three dark planets that receive the same starlight. Top: temperature of the planet, seen from the side, with the star on the left. Bottom: light of the planet against the orbital phase, with the eclipse at phase 0.5. The more heat the air moves, the flatter is the curve. Schematic: a fixed part of the heat (0, 50 and 95 percent) is spread evenly. Course-original figure ({script}`week7/three_planets`).
```

{numref}`fig:w7-day-side` compares five rocky planets with this expectation, where the upper line is the dark rock and the lower line is a dark planet with full heat transport.
LHS 3844 b and TRAPPIST-1 b lie on or near the upper line, and TRAPPIST-1 c lies between the lines.
However, 55 Cancri e and TOI-561 b, the two hottest planets, lie below the lower line.
For 55 Cancri e the difference is only about twice the error.
For TOI-561 b, heat transport alone may not explain the low temperature, because three analyses of the data all lie below the line.

```{figure} ../figures/week7/day_side_temperature.avif
:name: fig:w7-day-side
:width: 75%
:align: center

Temperature of the day side against the energy that the planet receives, for five rocky planets. The lines show Eq. {eq}`eq:w7-day-side` with an albedo of 0, for no heat transport (solid) and for full heat transport (dashed). The points are brightness temperatures at different wavelengths: 4.5 micrometres for LHS 3844 b {cite:p}`Kreidberg2019`, 15 micrometres for TRAPPIST-1 b and c {cite:p}`Gillon2026`, 6.3 to 11.8 micrometres for 55 Cancri e {cite:p}`Hu2024` and 3 to 5 micrometres for TOI-561 b {cite:p}`Teske2025`, where the point is the middle of the range of three analyses and not a measurement, and the bar spans their central values without the errors. The other bars are the errors, which are often smaller than the symbol. Orange squares: probably no thick air. Green diamond: unclear. Blue circles: evidence for air. The received energy is proportional to $T_\star^4 (R_\star/a)^2$ and comes from the NASA Exoplanet Archive {cite:p}`Christiansen2025`, 24 December 2026. The lines can therefore differ by some tens of kelvin from the limits in the text. Course-original figure ({script}`week7/day_side_temperature`).
```

A cold day side has more than one possible reason.
A bright rock that reflects much light also has a cold day side and can imitate air, because Eq. {eq}`eq:w7-day-side` contains the factor $1-A_{\rm B}$.
{cite:t}`Koll2019` describe how the depth of an eclipse tests for air, and they argue that such bright surfaces are unlikely on planets with equilibrium temperatures between 300 and 880 K.
However, {cite:t}`Hammond2025` simulated eclipses for thirty rocky planets, and they found that surfaces and atmospheres are harder to tell apart than earlier work suggested.
Even a hot day side does not prove that air is missing, because some thick atmospheres can look as bright as a black body in one wavelength band.
Hammond and colleagues therefore propose to search for light from the night side.
If the rotation is locked and the heat from the interior is small, such light is strong evidence for air, because solid rock cannot carry heat to the night side.

### LHS 3844 b: a dark bare rock

LHS 3844 b has 1.3 Earth radii and orbits a small red star in only 11 hours {cite:p}`Christiansen2025`.
The space telescope Spitzer observed it for 100 hours {cite:p}`Kreidberg2019`, and {numref}`fig:w7-kreidberg-curve` shows the light of the planet during its orbit.
Three results agree with a rock without air.
The day side is at 1040 ± 40 K, which is the temperature of a dark bare rock.
The night side is not detected.
The light is strongest around the eclipse, which means that the hottest point lies directly below the star.
The measured shift is consistent with zero, with an error of 6 degrees.

<!-- Fig. 1 of Kreidberg et al. 2019 -->
```{figure} ../figures/week7/kreidberg_2019_curve.avif
:name: fig:w7-kreidberg-curve
:width: 100%
:align: center

Light of the planet LHS 3844 b in parts per million of the starlight, against the orbital phase, at 4.5 micrometres (a), and the temperature map that fits it (b). The eclipse is at phase 0.5, where the light falls to zero. The light is also close to zero near the phases 0 and 1, when we see the night side. The black points are averages of the data, and one of them lies below the panel. The red line is the best model. It reaches about 420 ppm next to the eclipse, which agrees with the measured depth within the error, and its steep drops near the phases 0 and 1 are the transit. The colour of the night side in the map is not a measurement, because the data allow 0 to 710 K. The shape in latitude comes from the model. The colour scale is not linear. The map reaches about 1200 K in its centre, whereas the 1040 K in the text is one value for the whole day side. Reproduced from {cite:t}`Kreidberg2019`.
```

How much air does this exclude?
{numref}`fig:w7-kreidberg-pressure` compares the measured depth with model atmospheres of oxygen and carbon dioxide.
More carbon dioxide makes the eclipse shallower, because it absorbs light at 4.5 micrometres.
For oxygen with little carbon dioxide, more air also makes it shallower, because air moves heat to the night side.
All model atmospheres with more than 10 bar are excluded, which includes air as thick as on Venus (about 90 bar, {ref}`week 5 <week5>`).
An atmosphere of pure carbon dioxide is excluded down to 0.006 bar, the pressure on Mars, but thin oxygen with little carbon dioxide still fits.
In a model of the same study, however, the wind of the star removes such thin air over the life of the planet, unless gas from the interior replaces it.

<!-- Fig. 3 of Kreidberg et al. 2019 -->
```{figure} ../figures/week7/kreidberg_2019_pressure.avif
:name: fig:w7-kreidberg-pressure
:width: 80%
:align: center

Predicted eclipse depth of LHS 3844 b against the surface pressure, for oxygen mixed with different amounts of carbon dioxide. The black line with the grey band is the measured depth with its error. Solid blue line: pure carbon dioxide, partly covered by the legend. Other blue lines: oxygen with a little carbon dioxide. Orange arrow: pressures that the data exclude. Pink arrow: thin air that the wind of the star removes in a model. The symbols of Mars, Earth and Venus mark the surface pressures of these planets. Reproduced from {cite:t}`Kreidberg2019`.
```

In three eclipses with JWST, {cite:t}`Zieba2026` measured a day side of 985 K (+16, −17 K), which is colder than the Spitzer value but consistent with it.
All data of both telescopes agree with a Bond albedo of 0.14 (+0.13, −0.14), if no heat reaches the night side.
The JWST spectrum between 5 and 12 micrometres fits best with a dark surface that contains little silica, such as basalt.
However, eight more eclipses leave the type of rock open ({ref}`week 6 <week6>`).
Together with the Spitzer data, the spectrum of Zieba and colleagues lowers the limit from 10 bar to about 1 bar, the pressure on Earth.
The authors state that this limit holds "regardless of composition", but their models contain only carbon dioxide or oxygen, both with a trace of the volcanic gas sulfur dioxide and without clouds.
Pure oxygen or nitrogen was not tested.
These gases absorb almost nothing at the observed wavelengths, so only the heat that they carry to the night side could reveal them.
Therefore, 1 bar of them may still be possible.

### TRAPPIST-1 b and c: one clear case and one open case

The small star TRAPPIST-1 has seven rocky planets ({ref}`week 1 <week1>`).
JWST observed five eclipses of the innermost planet at 15 micrometres, a wavelength at which carbon dioxide absorbs {cite:p}`Greene2023`.
Together they show a depth of 861 ± 99 ppm ({numref}`fig:w7-greene-eclipse`).
This depth corresponds to 503 ± 27 K, which is close to the 508 K of a black rock without heat transport.
Full heat transport would lead to about 400 K, which does not agree with the data.
A later eclipse at 12.8 micrometres left two possibilities, because both depths together fit a rock without air, but also a thick atmosphere of carbon dioxide with haze {cite:p}`Gillon2026`.
Such a haze heats the upper air, so that carbon dioxide adds light instead of removing it.

<!-- Fig. 1a of Greene et al. 2023 -->
```{figure} ../figures/week7/greene_2023_eclipse.avif
:name: fig:w7-greene-eclipse
:width: 95%
:align: center

Secondary eclipse of TRAPPIST-1 b at 15 micrometres, from five observations together. Vertical axis: light of the planet in parts per million of the starlight. Horizontal axis: orbital phase. The grey points are single measurements, the black points are averages, and the red line is one of two fits, with a drop of about 900 ppm. The adopted value, 861 ± 99 ppm, is the mean of both. One panel is left out. Reproduced from {cite:t}`Greene2023`.
```

TRAPPIST-1 c receives about half as much light as planet b.
{cite:t}`Zieba2023` measured its eclipse at the same wavelength and found 380 ± 31 K.
This lies between the 430 K of a dark rock and the 340 K of a planet with full heat transport.
However, the error is so large that the temperature alone excludes neither.
Carbon dioxide absorbs at this wavelength and would make the eclipse shallower.
Without clouds, the data therefore exclude pure carbon dioxide of 0.1 bar or more, and oxygen with 10 ppm of it at 10 bar or more.
The eclipse alone cannot distinguish a bare rock from thin air.

To search for light from the night side, {cite:t}`Gillon2026` observed the system for 59 hours without a break ({numref}`fig:w7-gillon-curve`).
The day side of planet b is at 490 ± 17 K, with no clear light from its night side and no shift of the peak.
These data no longer favour the thick air with haze, so the planet is unlikely to have a substantial atmosphere.
Planet c is less clear.
Its day side is at 369 ± 23 K, and its night side is not clearly detected either (62 ppm with an error of about 50 ppm).
However, some heat transport remains possible, because the data allow values up to 232 ppm at 3σ.
A surface that reflects more light than that of planet b agrees with these data.
So does 1 bar of pure oxygen, or thinner air (below 0.1 bar) with traces of carbon dioxide and water.
Atmospheres of 1 bar or more with a strong greenhouse effect are disfavoured for both planets, although the errors for planet c are too large to exclude every such model.

<!-- Fig. 1b of Gillon et al. 2026 -->
```{figure} ../figures/week7/gillon_2026_curve.avif
:name: fig:w7-gillon-curve
:width: 75%
:align: center

Light of the TRAPPIST-1 system at 15 micrometres against time (BJD, a running count of days), relative to the star. Black points: data, averaged over one hour. Red line: model. The curve is the sum of the star and of the planets b and c. It rises and falls because the two day sides turn toward us and away from us. The red line leaves the panel at the transits of b, c and g. The label "i" marks a possible eighth planet that is not confirmed, and "c/b" marks times when one planet may cover the other. The dip "b+c" near 2.50 on the time axis is the eclipse ("occultation") of both planets at almost the same time, and the steep peaks are small flares, which are short bursts of light from the star. Reproduced from {cite:t}`Gillon2026`.
```

### Two hot planets that are colder than bare rock

The day sides of 55 Cancri e and TOI-561 b are much colder than a dark rock without heat transport would be.
Is an atmosphere the reason?
Both planets orbit stars like the Sun.
With about 1.9 Earth radii, 55 Cancri e has the size of a small sub-Neptune ({ref}`week 1 <week1>`), but its density of 6.7 g/cm³ {cite:p}`Christiansen2025` fits a planet that is mostly rock.
The planet may have a layer of gas or less iron, because a planet of the same mass, about 8 Earth masses, with the composition of Earth would have about 8 g/cm³ {cite:p}`Zeng2016`.
The equilibrium temperature is about 2000 K, and the day side is expected to be molten rock, as on the lava planets of {ref}`week 6 <week6>`.
Molten rock is dark, and a dark planet without heat transport would have a day side of 2511 K.
However, {cite:t}`Hu2024` measured only 1796 ± 88 K with JWST, and a thin vapour of hot rock is not enough to explain this difference.
Currents in the molten rock are also too slow to carry enough heat to the night side {cite:p}`Koll2019,Hu2024`.

The spectrum in {numref}`fig:w7-hu-spectrum` combines two instruments of JWST.
One recorded 4 to 5 micrometres on 24 November 2022, with strong noise of unknown origin, whereas the other recorded longer wavelengths on 24 March 2023.
This spectrum is much closer to models with carbon dioxide or carbon monoxide than to the model with only a vapour of rock.
Hu and colleagues conclude that the planet has an atmosphere that is probably rich in one of these gases, and that a magma ocean can produce and refill it by outgassing ({ref}`week 5 <week5>`).

<!-- Fig. 3 of Hu et al. 2024 -->
```{figure} ../figures/week7/hu_2024_spectrum.avif
:name: fig:w7-hu-spectrum
:width: 85%
:align: center

Eclipse depth of 55 Cancri e against wavelength, from 3 to 12 micrometres. Black points with errors: JWST. Grey: two older measurements of Spitzer at 4.5 micrometres, which differ strongly (47 and 176 ppm). The red model is a lava world with only a vapour of rock, and the other coloured models have an atmosphere with carbon or nitrogen gases. The coloured dots are not measurements, but the models averaged over the wavelength bins of the data. The dashed lines are black bodies. Only the points above 6 micrometres show the absolute depth. The points between 4 and 5 micrometres were moved to a mean of 60 ppm, so that only their shape counts. In the legend, a smaller χ² means a better fit, and the other labels are details of the models. Reproduced from {cite:t}`Hu2024`.
```

The picture became less simple when {cite:t}`Patel2024` compared five eclipses at 4.5 micrometres, of which the one on 24 November is the eclipse of Hu and colleagues.
Although four of the five lie within one week, the depth ranges from 7 ± 9 ppm, which is no detection, to 119 ppm ({numref}`fig:w7-cancri-eclipses`).
Both ends of this range depend on the data analysis.
Five methods find 3 to 52 ppm for the first visit and 38 to 134 ppm for 24 November, but the depth changes in each of them.
A stable atmosphere does not change like this.
Possible reasons are gas that comes out of the magma ocean in bursts, or a patchy ring of dust around the star.

```{figure} ../figures/week7/cancri_eclipses.avif
:name: fig:w7-cancri-eclipses
:width: 65%
:align: center

Eclipse depth of 55 Cancri e at 4.5 micrometres for five visits of JWST, with errors. The first depth (orange) is consistent with zero. Values from Table 1 of {cite:t}`Patel2024`. Course-original figure ({script}`week7/cancri_eclipses`).
```

Two studies of 2026 disagree about the gas.
{cite:t}`Snellen2026`, in a preprint, searched the same five visits for carbon monoxide.
They found the combined signal of many bright lines at about 8σ on 18 November, the visit with the smallest depth.
The visits on 20 and 24 November show weak signs at about 3σ, and those on 23 November and 24 April show nothing.
The lines shift with the orbital motion of the planet, so they do not come from the star.
Bright lines mean that the temperature rises with height, the thermal inversion of {ref}`week 2 <week2>`.
Lines this strong require a very steep rise, which models of a static atmosphere hardly produce.
Because the rise is steepest in gas with much hydrogen, the best models of Snellen and colleagues contain much of it.
In these models, carbon dioxide is at least 1000 times less abundant than carbon monoxide, because more of it would hide the lines.
In contrast, {cite:t}`Zhan2026` compared the spectrum of Hu and colleagues with models in three dimensions and found at least 10 bar of air, with at least 1 percent carbon dioxide and a rest that can be carbon monoxide or nitrogen.
Weather in these models is too weak to explain the changes between the visits, and so much air cannot escape within days.
This study therefore prefers other reasons than bursts of gas, for example clouds.
Nevertheless, both studies support an atmosphere.

TOI-561 b is a second case.
Its density of 4.3 g/cm³, which is low for a rocky planet of about 1.4 Earth radii, was the first hint of a thick atmosphere.
The measured day side is between 1800 and 2150 K, depending on the analysis, whereas a dark rock without heat transport would be at 2950 K {cite:p}`Teske2025`.
Because no single gas is detected, the main evidence for an atmosphere is this low temperature.

### Back to the cosmic shoreline

The cosmic shoreline of {cite:t}`Zahnle2017` is a line that separates the bodies with air from the bodies without air in the solar system ({ref}`week 4 <week4>`).
Gravity holds the air and the energy of the star removes it, so a planet with a higher escape velocity $v$ can keep its air at a higher received energy $I$.
The line follows $I \propto v^4$, where the exponent 4 is read from the data and has no agreed explanation.
Now we can test the line with rocky exoplanets ({numref}`fig:w7-shoreline`).

```{figure} ../figures/week7/shoreline_today.avif
:name: fig:w7-shoreline
:width: 85%
:align: center

Received energy against escape velocity for the solar system and for the five rocky planets of this section. Both axes are logarithmic. The dashed line is the cosmic shoreline, $I \propto v^4$, at the place where {cite:t}`Zahnle2017` drew it by eye. In the simple picture, planets in the blue area can keep their air, but the border probably also depends on the star (see text). Values of the exoplanets from the NASA Exoplanet Archive {cite:p}`Christiansen2025`, 24 December 2026. Course-original figure ({script}`week7/shoreline_today`).
```

LHS 3844 b lies close to the line on the side without air, which is consistent with the lack of thick air.
However, 55 Cancri e and TOI-561 b lie far on the same side and still show evidence for air, possibly because a magma ocean refills the atmosphere.
TRAPPIST-1 b seems to be the opposite case, because it lies on the side with air although the data show no thick air.
The vertical axis counts all light together, whereas small stars are estimated to emit a larger part of their light as X-rays and ultraviolet light, which can drive the escape {cite:p}`Zahnle2017`.
In a newer model, the border therefore also depends on the luminosity of the star, and it rises more steeply, with about $v^{5.9}$ ({ref}`week 4 <week4>`) {cite:p}`BertaThompson2026`.
For a star as faint as TRAPPIST-1 it lies at much weaker light, so that planet b is on the side without air.
This agrees with the data but is not an independent test, because the planet was part of the data for the model.
The two hot planets were not used for the fit.
If we extend the new border to them, 55 Cancri e falls on the side with air, and only TOI-561 b remains an exception.
Thus, the shoreline is a trend that we can test, rather than a law that tells us which planet has air.

## What do phase curves measure?

An eclipse shows one side of a planet, whereas a **phase curve** follows the light of the planet during a whole orbit.
A planet with locked rotation turns all its sides toward us in this time, so the curve is a scan around its equator.

### Three numbers from one curve

{numref}`fig:w7-read-phase-curve` shows the three numbers that we read from a phase curve.
The depth of the eclipse measures the brightness of the day side.
The light that remains just before and after the transit measures the brightness of the night side.
The time of the maximum shows where the hottest region lies, the **hot spot**.
Without winds, the hot spot lies directly below the star, and the curve would have its peak exactly at phase 0.5 if the star did not hide the planet there.
If the peak comes earlier, the hot spot lies east of this point, and the angle between the two is the **hot spot offset**.

```{figure} ../figures/week7/read_phase_curve.avif
:name: fig:w7-read-phase-curve
:width: 75%
:align: center

How to read a phase curve. The light of the planet is zero during the eclipse. The curve gives the day side, the night side, the amplitude between maximum and minimum, and the shift of the peak before phase 0.5. The night side faces us at the phases 0 and 1. The minimum comes earlier, because the coldest region is shifted as well. Schematic, without the transit. Course-original figure ({script}`week7/read_phase_curve`).
```

Why does an early peak mean east?
The planet rotates toward the east, so its evening side, where air that moves east leaves the day, lies east of the point below the star.
Before the eclipse we see the day side together with this evening side.
Therefore, a planet that is brightest at this time is hottest in the east.

### The race between cooling and wind

What decides whether the hot spot moves?
The wind carries the heated gas from the day side toward the night side, and on the way the gas loses its heat to space.
Two times compete: the time that the gas requires to cool, and the time that the wind requires to carry it over a distance of one planetary radius ({numref}`fig:w7-cooling-and-wind`).
If the gas cools much faster, the heat never leaves the day side.
The night side is then cold, and the hot spot stays below the star.
The faster the wind, the further the hot spot moves to the east, and the smaller the contrast between day and night becomes.
If the wind is much faster than the cooling, the hottest point lies about 70 degrees east in the calculation behind the figure, but the whole planet has nearly the same temperature.
Therefore, the shift is easiest to see when the two times are similar.

```{figure} ../figures/week7/cooling_and_wind.avif
:name: fig:w7-cooling-and-wind
:width: 100%
:align: center

Temperature around the equator of a planet with locked rotation, seen from above the north pole, with the star on the left. From left to right, the cooling time is much shorter than the wind time (0.02 times), similar to it (1.5 times), and much longer (40 times). The wind time is the time to cross one planetary radius. The hottest point lies 0, 31 and 70 degrees east, and in the last case the contrast almost vanishes. Schematic: calculated from the balance of starlight, heat loss and a steady wind to the east. Idea from {cite:t}`Showman2011`. Course-original figure ({script}`week7/cooling_and_wind`).
```

Among nine hot Jupiters ({ref}`week 1 <week1>`), the hotter planets tend to have a larger contrast between day and night ({numref}`fig:w7-komacek-contrast`), although the sample is small and two of the values are lower limits.
One explanation comes from models, in which the uneven heating starts waves that travel toward the night side and level out the temperature {cite:p}`Komacek2016`.
Hotter planets lose their heat faster, which weakens these waves, so the contrast stays larger.

Models predict that the contrast becomes smaller again above about 2300 K, because hydrogen molecules split on the day side and join again on the night side, where they release heat {cite:p}`Showman2020`.
This can explain the small contrast of several very hot planets, although WASP-12 b in the figure has a large one.

<!-- Fig. 1 of Komacek and Showman 2016 -->
```{figure} ../figures/week7/komacek_2016_contrast.avif
:name: fig:w7-komacek-contrast
:width: 75%
:align: center

Difference of the brightness temperature between day side and night side, divided by the temperature of the day side, against the equilibrium temperature of nine hot Jupiters. A value of 0 means the same temperature on both sides, and a value of 1 means a night side without any light. The two lines without a symbol are lower limits, green for WASP-43 b and blue for WASP-18 b. Reproduced from {cite:t}`Komacek2016`.
```

### HD 189733 b: one of the first maps

Spitzer observed the hot Jupiter HD 189733 b for 33 hours, slightly more than half an orbit ({numref}`fig:w7-knutson-map`) {cite:p}`Knutson2007`.
At 8 micrometres, the faintest side that turned toward us has a temperature of 973 ± 33 K and the brightest side 1212 ± 11 K, where both values are averages over the half of the planet that we see.
The night side is thus far from cold, which requires an atmosphere that carries heat there.
The peak comes 2.3 ± 0.8 hours before the eclipse, or 16 ± 6 degrees in the orbit.
Thus, the map has its brightest region in the east.

<!-- Fig. 1b and Fig. 3a of Knutson et al. 2007 -->
```{figure} ../figures/week7/knutson_2007_map.avif
:name: fig:w7-knutson-map
:width: 100%
:align: center

Phase curve of HD 189733 b at 8 micrometres (left) and the map of its brightness (right). In the curve, the transit is at phase 0 and the eclipse at phase 0.5. The light rises before the eclipse and has its maximum before phase 0.5. Solid line: best model. Dashed line: light of the star alone, set to 1. In the map, the point below the star is in the centre, east is to the right and white is brightest. The map consists of 12 slices in longitude, and the brightest one lies 30 degrees east. This is a coarser estimate than the 16 degrees that follow from the time of the peak. The data contain no information about latitude. Reproduced from {cite:t}`Knutson2007`.
```

### GJ 1214 b: a mirror of haze or clouds

JWST extends this method to smaller and cooler planets such as GJ 1214 b, a sub-Neptune with about 2.7 Earth radii {cite:p}`Christiansen2025`.
Its transmission spectrum from Hubble is flat ({ref}`week 2 <week2>`).
This indicates that clouds or haze hide the gas.
The observation lasted 41 hours, a little longer than one orbit ({numref}`fig:w7-kempton-curve`) {cite:p}`Kempton2023`.
The day side is at 553 ± 9 K and the night side at 437 ± 19 K.
Together, the two sides emit much less heat than a dark planet at the same distance from its star would.
Therefore, the planet must reflect about half of its starlight.
Its albedo is 0.51 ± 0.06, although choices in the data analysis can make the error as large as 0.12.

<!-- Fig. 1a and 1b of Kempton et al. 2023 -->
```{figure} ../figures/week7/kempton_2023_curve.avif
:name: fig:w7-kempton-curve
:width: 80%
:align: center

Phase curve of GJ 1214 b between 5 and 12 micrometres, in percent of the starlight, against the orbital phase. (a) The full curve with the deep transit at phase 0. (b) The same data with an axis that is about seven times finer. Black dots: single measurements. Red: averages. Black line: best model. Dashed line: the star without light from the planet. The light of the planet rises and falls by a few hundredths of a percent, and the eclipses are at the phases −0.5 and 0.5. One panel is left out. Reproduced from {cite:t}`Kempton2023`.
```

To understand the curve, Kempton and colleagues compared it with a **general circulation model (GCM)**.
Such a model divides the atmosphere into a three-dimensional grid and calculates temperature, light and wind in each cell.
{numref}`fig:w7-kempton-models` shows that models with clear air absorb too much starlight and are too bright, and that dark haze like soot makes the fit worse on the day side.
No model fits the whole curve.
A thick haze that reflects light comes closest, in an atmosphere where the heavy elements of {ref}`week 2 <week2>` (all elements heavier than helium) are more than 100 times as abundant as in the Sun.

<!-- Fig. 3 of Kempton et al. 2023 -->
```{figure} ../figures/week7/kempton_2023_models.avif
:name: fig:w7-kempton-models
:width: 80%
:align: center

Measured phase curve of GJ 1214 b (black line, with grey error ranges) and models (coloured lines). (a) Clear air with different amounts of heavy elements, in units of the Sun. (b) Three kinds of haze, of which soot is the darkest and "max. refl." reflects most. (c) The most reflective haze with different amounts of heavy elements. The clear models are too bright, and reflective haze with many heavy elements comes closest. The other labels are details of the models. Reproduced from {cite:t}`Kempton2023`.
```

### A map from the edge of an eclipse

A phase curve contains almost no information about latitude, whereas the edges of an eclipse show how far a bright region lies from the equator, although not whether it lies north or south.
When the planet slides behind the star, the star covers it strip by strip, and the strips are tilted if the planet does not cross behind the centre of the star.
This method is **eclipse mapping**, and {cite:t}`Hammond2024` used it for the hot Jupiter WASP-43 b ({numref}`fig:w7-hammond-map`).
A map is built from a few broad patterns or from many finer ones.
The data prefer few patterns, which put the hot spot 7.75 ± 0.36 degrees east.
This small error holds only for that choice, and other methods give about 0 to 20 degrees.

<!-- Fig. 3, first panel, of Hammond et al. 2024 -->
```{figure} ../figures/week7/hammond_2024_map.avif
:name: fig:w7-hammond-map
:width: 65%
:align: center

Map of the brightness of WASP-43 b, against longitude and latitude in degrees. The point below the star is at the crossing of the dashed lines, and east is to the right. The colour gives the light in parts per million of the starlight. Only the day side, between the longitudes −90 and 90 degrees, has information about latitude. The hot spot lies about 10 degrees from the equator in this map, but this depends on the method, and the choice of which pole is north is arbitrary. Reproduced from {cite:t}`Hammond2024`.
```

## How do the atmospheres of hot planets move?

The large-scale wind pattern of a planet is its **atmospheric circulation**.
Because Earth rotates, the Sun heats all longitudes in turn, whereas on a planet with locked rotation the same side is heated without a break.

### One hot side makes a jet

One might expect that the air simply flows from the hot side to the cold side in all directions.
However, the heating pattern also creates waves in the atmosphere that are as large as the planet itself, and {cite:t}`Showman2011` showed what these waves do ({numref}`fig:w7-waves-make-jet`).
The waves near the equator are shifted to the east of the point below the star, while those at higher latitudes are shifted to the west.
Together they form a pattern with the opposite tilt north and south of the equator.
Tilted in this way, the waves carry eastward momentum from high latitudes to the equator.
The air at the equator is pushed to the east until a strong wind, called a **jet**, blows all the way around the planet.

```{figure} ../figures/week7/waves_make_jet.avif
:name: fig:w7-waves-make-jet
:width: 100%
:align: center

How waves make a jet, on a map of the planet with the heated side in the centre. The ovals show the tilted crest (high pressure) and trough (low pressure) of one wave that is as large as the planet. The part of the wave at the equator is not drawn. The dashed arrows show the eastward momentum that the wave brings to the equator, and the thick arrow is the jet to the east. Schematic, after Fig. 1 of {cite:t}`Showman2011`. Course-original figure ({script}`week7/waves_make_jet`).
```

This state is called **superrotation**, because the air at the equator moves around the planet faster than the planet itself rotates.
In models of hot Jupiters the jet typically reaches 2 to 4 km/s {cite:p}`Showman2020`.
{numref}`fig:w7-showman-jet` shows the jet in a GCM of HD 189733 b, where the hottest region lies east of the point below the star, as in the measured map of {numref}`fig:w7-knutson-map`.

<!-- Fig. 12, top panel, of Showman and Polvani 2011 -->
```{figure} ../figures/week7/showman_2011_jet.avif
:name: fig:w7-showman-jet
:width: 80%
:align: center

Temperature in K (colour) and wind (arrows) in a three-dimensional model of HD 189733 b, against longitude and latitude. The point below the star is at longitude 0. The model shows the level with a pressure of 30 millibar, close to the layer that we see in the infrared. The wind at the equator blows to the east around the whole planet, and the hottest region is east of the centre. Reproduced from {cite:t}`Showman2011`.
```

### WASP-43 b: clouds on the night side

The hot Jupiter WASP-43 b is a good test for these models, because JWST measured its spectrum during a whole orbit ({numref}`fig:w7-bell-curve`) {cite:p}`Bell2024`.
The day side is at 1524 ± 35 K and the night side at 863 ± 23 K.
These temperatures correspond to a contrast of 0.43.
The lower limit of 0.54 for WASP-43 b in {numref}`fig:w7-komacek-contrast` is not strict, because it is a 1σ limit from older data at other wavelengths.
The hot spot lies 7.34 ± 0.38 degrees east, although other analyses of the same data find up to 9.6 degrees.

<!-- Fig. 1b, 1c and 1d of Bell et al. 2024 -->
```{figure} ../figures/week7/bell_2024_curve.avif
:name: fig:w7-bell-curve
:width: 100%
:align: center

WASP-43 b with JWST. (b) Light of the planet between 5 and 10.5 micrometres, in parts per million of the starlight, against the orbital phase. The transit is at phase 0 and the eclipses are at −0.5 and 0.5. (c) Spectrum of the day side. (d) Spectrum of the night side. Grey points: data. Black points: averages of the data. Red line: best model. The dotted lines are black bodies ("BB") with a temperature chosen by eye, which differs slightly from the values in the text, and the hatched areas are not reliable. Panel a of the original is left out. Reproduced from {cite:t}`Bell2024`.
```

Bell and colleagues compared the curve with 31 runs of GCMs from several groups ({numref}`fig:w7-bell-models`).
Models with a clear sky are too bright on the night side.
Models with clouds there fit better, because the clouds hide the warm layers below them and we see only the cold cloud tops.
This evidence for clouds is indirect.
The spectrum does not show the clouds themselves or their material, and no single model fits the curve and the spectra at the same time.
Stronger friction, which slows the wind, can also lead to a colder night side {cite:p}`Komacek2016`.
The wind changes the chemistry too: methane should form on the cool night side but was not found, probably because the wind carries the gas from day to night faster than the chemistry can react {cite:p}`Bell2024`.
However, clouds could also hide the methane.

<!-- Fig. 2 of Bell et al. 2024 -->
```{figure} ../figures/week7/bell_2024_models.avif
:name: fig:w7-bell-models
:width: 80%
:align: center

Phase curve of WASP-43 b (black points, processed with the software Eureka!) and 31 runs of circulation models. Red: models without clouds. Blue: models with clouds on the night side. The coloured areas show the full range of each group. The night side faces us near phase 0, where the red models are too bright. The blue models lie closer to the data, but they differ strongly from each other. The points with almost no light, near the phases −0.5 and 0.5, belong to the eclipses, which the models do not include. Reproduced from {cite:t}`Bell2024`.
```

### Morning is not evening

The jet also changes what we see during a transit, when starlight passes through the air along the edge of the planet.
This ring of air has two halves ({numref}`fig:w7-morning-evening`).
On the **evening edge**, where the day ends for the air, the jet brings air from the hot day side.
On the **morning edge**, the air comes from the cold night side.

```{figure} ../figures/week7/morning_evening.avif
:name: fig:w7-morning-evening
:width: 90%
:align: center

A planet with locked rotation in front of its star, as we see it, with north up. The night side faces us. The jet flows to the east, in the direction in which the planet moves. At the trailing (evening) edge the air has just left the day side, and at the leading (morning) edge it has crossed the night side. The coloured ring is drawn far too thick. Course-original figure ({script}`week7/morning_evening`).
```

{cite:t}`Espinoza2024` separated the two edges for WASP-39 b, the example planet of {ref}`week 2 <week2>`.
This is possible because the leading (morning) edge touches the star first, so two edges of different size make the transit slightly asymmetric.
However, the method requires a very precise orbit, because a small error in the time of the transit leads to a similar asymmetry.
The evening edge has a transit depth that is larger by 405 ± 88 ppm on average ({numref}`fig:w7-espinoza-edges`).
The best explanation is an evening edge that is hotter by about 180 K, with an error of about 60 K, because hot air extends further out.
Models suggest that the morning edge also has more clouds.
The data do not prove this, and no single circulation model contains all the relevant processes yet.

<!-- Fig. 2b of Espinoza et al. 2024 -->
```{figure} ../figures/week7/espinoza_2024_edges.avif
:name: fig:w7-espinoza-edges
:width: 85%
:align: center

Spectra of the evening edge (red) and of the morning edge (blue) of WASP-39 b, against wavelength in micrometres. The vertical axis is the part of the transit depth that belongs to each half of the planet, in parts per million. The lines are the best models. The figure calls the edges terminators, or limbs. Large and small points show the same data in wide and in narrow wavelength bins. The evening edge is deeper at most wavelengths. The bump at 4.4 micrometres is carbon dioxide. Reproduced from {cite:t}`Espinoza2024`.
```

### The wind itself

So far we have seen the wind only through the temperature.
The Doppler effect of {ref}`week 1 <week1>` can measure it directly.
During a transit the night side faces us.
At the evening edge the jet comes from the day side behind the planet and blows toward us, and at the morning edge it returns to the day side and blows away from us.
A spectrograph with a very high resolution can therefore see two opposite shifts in the lines of the planet.
A transit of the hot Jupiter WASP-127 b, observed with the Very Large Telescope, shows water and carbon monoxide, each with two signals instead of one ({numref}`fig:w7-nortmann-peaks`) {cite:p}`Nortmann2025`.
One signal moves toward us and the other away from us, each shifted by about 8 km/s.
In the best model the air moves at 9.3 km/s at the equator, of which a locked rotation of the planet explains 1.6 km/s, so the jet moves at 7.7 ± 0.2 km/s relative to the planet.
The jet is thus faster than sound, which moves at about 3 km/s there, and much faster than the usual 2 to 4 km/s of the models.

<!-- Fig. 2, bottom row, of Nortmann et al. 2025 -->
```{figure} ../figures/week7/nortmann_2025_peaks.avif
:name: fig:w7-nortmann-peaks
:width: 100%
:align: center

Strength of the signal of water (left), carbon monoxide (centre) and both together (right) in WASP-127 b, against the velocity relative to the planet. The vertical axis (CCF) shows how well the data match a model spectrum that is shifted by each velocity, in units of the noise. The dotted lines mark the two peaks near −8 and +8 km/s. A negative velocity points toward us. Without a jet, one peak near zero would be expected. Reproduced from {cite:t}`Nortmann2025`.
```

## How sure are we?

```{table} Four claims of this week with their evidence.
:name: tab:w7-evidence

| Claim | What was measured | What was assumed | How sure |
|---|---|---|---|
| LHS 3844 b has no thick atmosphere {cite:p}`Kreidberg2019,Zieba2026`. | The light at 4.5 micrometres during 100 hours: a day side of 1040 ± 40 K, a night side that is not detected, and no shift of the peak. The spectrum of the day side from 5 to 12 micrometres, with 985 K (+16, −17 K). | The rotation is locked. The limit of 10 bar is for oxygen or nitrogen with carbon dioxide. The limit of about 1 bar is for carbon dioxide or oxygen, both with at least 1 ppm of sulfur dioxide and without clouds. The step to "no air at all" needs a model of the wind of the star. | **High** for more than 10 bar, which the light of a full orbit excludes. The day side in the JWST data also looks like dark rock. The limit of about 1 bar holds only for these mixtures. Thinner air of some gases still fits, and 1 bar of pure oxygen or nitrogen was not tested. |
| TRAPPIST-1 b and c have no thick atmosphere with a strong greenhouse effect {cite:p}`Gillon2026,Greene2023,Zieba2023`. | Eclipses and one phase curve at 15 micrometres, and for planet b also an eclipse at 12.8 micrometres. Day sides: 490 ± 17 K for b and 369 ± 23 K for c. | The rotation is locked, the flares of the star and the slow changes of the signal that come from the detector are removed correctly, and one or two wavelength bands represent the heat of the planet. | **Medium.** Strong for planet b, weaker for planet c, where the errors are larger. The result depends on climate models and, for planet c, on one wavelength band. |
| 55 Cancri e has an atmosphere {cite:p}`Hu2024,Patel2024,Snellen2026,Zhan2026`. | The spectrum of the eclipse from 4 to 12 micrometres, with 1796 ± 88 K instead of 2511 K, and five eclipses at 4.5 micrometres with depths from about 0 to 119 ppm. Lines of carbon monoxide, strong in one of these five. | The noise at short wavelengths does not change the shape of the spectrum, two dates four months apart can be combined, and molten rock is dark. | **Medium** for an atmosphere. The low temperature is hard to explain without air, and carbon monoxide makes the case stronger, but its lines are strong in only one visit. **Low** for the type of gas. One study finds hydrogen and carbon monoxide with almost no carbon dioxide, and another finds at least 1 percent carbon dioxide, with a rest of carbon monoxide or nitrogen. |
| WASP-43 b has clouds on its night side {cite:p}`Bell2024`. | The spectrum from 5 to 10.5 micrometres during a full orbit: 1524 ± 35 K on the day side and 863 ± 23 K on the night side. | The 31 model runs contain the important physics, and the dark night side does not come from stronger friction {cite:p}`Komacek2016` or another composition. | **Medium.** Models with clouds fit better, but no model fits all data, and the clouds are not detected directly. |
```

## Where beginners get lost

- **"No thick atmosphere" does not mean "no atmosphere".** The data exclude thick air, for example more than 10 bar on LHS 3844 b. Thinner air is often still possible, and on this planet perhaps even 1 bar of pure oxygen or nitrogen, which leaves no bands in the spectrum.
- **A cold day side does not always mean that winds carry heat away.** A bright surface or clouds also make the day side colder, and a gas that absorbs in the observed band makes it look colder. TOI-561 b is an example where heat transport alone may not be enough: at 1800 to 2150 K it looks colder than a dark planet with full heat transport, which would be at 2310 K.
- **East and west, morning and evening are easy to mix up.** A hot spot in the east makes the peak come before the eclipse. During a transit, the leading edge is the morning edge with air from the night side, and the trailing edge is the evening edge with air from the day side.
- **The black body equation does not work for every star.** It works for LHS 3844 b at 4.5 micrometres. For TRAPPIST-1 b at 15 micrometres it gives a depth that is much too small, because this cool star is fainter there than a black body of 2566 K {cite:p}`Greene2023`.

## Open questions

- **Does any rocky planet of a small red star have an atmosphere, and what observation would prove it?** Start with {cite:t}`Hammond2025`, {cite:t}`Gillon2026`, {cite:t}`Koll2019` and {cite:t}`Zahnle2017`.
- **Which gas surrounds 55 Cancri e, why does its light change within days, and can very hot rocky planets keep an atmosphere for billions of years?** Start with {cite:t}`Patel2024`, {cite:t}`Snellen2026`, {cite:t}`Zhan2026` and {cite:t}`Teske2025`.
- **What are the clouds on hot planets made of, and why do models still not reproduce the night side of WASP-43 b and the two edges of WASP-39 b?** Start with {cite:t}`Bell2024` and {cite:t}`Espinoza2024`.

```{admonition} Links to the other weeks
:class: seealso
- {ref}`Week 1 <week1>` explains the albedo, the equilibrium temperature, the transit and locked rotation.
- {ref}`Week 2 <week2>` explains the spectra, the temperature profile, the eclipse and clouds.
- {ref}`Week 4 <week4>` explains the escape of gas and the cosmic shoreline.
- {ref}`Week 5 <week5>` explains the greenhouse effect, the magma ocean and outgassing, which can refill the atmospheres of 55 Cancri e and TOI-561 b.
- {ref}`Week 6 <week6>` explains lava planets and the density of a planet, the first hint for the atmosphere of TOI-561 b.
- {ref}`Week 8 <week8>` uses the result for TRAPPIST-1 b and c when it turns to planet e, which lies in the habitable zone.
```

## References

```{bibliography}
:filter: docname in docnames
```

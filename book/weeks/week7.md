---
myst:
  html_meta:
    description: "Which rocky planets have air, and how the atmospheres of hot planets move, with eclipses, phase curves and spectra from JWST."
---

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

- explain how a secondary eclipse measures the temperature of the day side, and calculate this temperature for a dark rock without air and for a planet whose air spreads the heat evenly,
- read the day side, the night side and the shift of the hottest point from a phase curve,
- judge for a rocky planet whether the data exclude thick air, also exclude thin air, or show that there is air,
- describe how the heating of one side drives winds, and how clouds change what we see.
```

The last three weeks explained how a rocky planet loses its air and how its interior can replace it, and now we look for this air.
In {ref}`week 2 <week2>` we used spectra to find gases, and here we also use them to compare places on a planet.
The day side and the night side can differ by hundreds of degrees.
The James Webb Space Telescope (JWST) can now compare the day side with the night side, and the morning with the evening.
Two questions lead through the chapter: which rocky planets have air, and how does the air of hot planets move?
The rocky planets that we test in this chapter are hotter than Earth, so they test whether a rocky planet keeps its air, but they cannot tell us how common air like ours is.

## Which rocky planets have atmospheres?

Many of the best rocky planets to study orbit small red stars, the M dwarfs of {ref}`week 1 <week1>`, because a small star makes the signals of its planets relatively large.
These planets are very close to their star, where the rotation is expected to be locked: one side always sees the star, and the other side has permanent night.
Rock cannot move heat to the night side, whereas air can, so the temperatures of the two sides tell us whether a planet has enough air to move heat.

### An eclipse is a thermometer

A planet that transits its star often also passes behind it half an orbit later.
The drop of the light in this secondary eclipse is the light of the day side alone ({ref}`week 2 <week2>`, {numref}`fig:w7-orbit-light-curve`).

```{figure} ../figures/week7/orbit_light_curve.avif
:name: fig:w7-orbit-light-curve
:alt: Drawing of a planet at four places around its star, next to a light curve that rises toward phase 0.5 and drops there in the eclipse, with deeper transits at both ends.
:width: 100%
:align: center

One orbit of a planet with locked rotation. Left: four positions, seen from above, with the day side in the bright colour. Right: the light of star and planet together against the orbital phase, which counts from 0 at one transit to 1 at the next. The disks show the side of the planet that we see. The changes are drawn far too large. Course-original figure ({script}`week7/orbit_light_curve`).
```

The depth of the drop is stated in parts per million (ppm), because it is usually smaller than one part in a thousand for a rocky planet.
We measure it in the infrared, where the star is less bright and the planet emits most of its heat.
If planet and star are black bodies, the depth of the eclipse is {cite:p}`Cowan2011`

```{math}
:label: eq:w7-eclipse
\begin{aligned}
\delta_{\rm ecl} &= \left(\frac{R_{\rm p}}{R_\star}\right)^{2} \frac{B_\lambda(T_{\rm day})}{B_\lambda(T_\star)}\\[4pt]
&= \left(\frac{R_{\rm p}}{R_\star}\right)^{2} \frac{\exp\left(hc/\lambda k_{\rm B}T_\star\right)-1}{\exp\left(hc/\lambda k_{\rm B}T_{\rm day}\right)-1}
\end{aligned}
```

Here $R_{\rm p}$ and $R_\star$ are the radii of planet and star, and $B_\lambda$ is the brightness of a black body at the wavelength $\lambda$.
The constants are those of Planck ($h$) and Boltzmann ($k_{\rm B}$) and the speed of light $c$.
$T_{\rm day}$ is the temperature of the day side, and $T_\star$ is the surface temperature of the star.
The transit determines the first factor, so the depth of the eclipse determines $T_{\rm day}$.
A real star is not exactly a black body, so careful studies use its measured or modelled spectrum instead.

A temperature that we obtain in this way is a **brightness temperature**, which means the temperature of a black body with the same brightness at the same wavelength.
It is not always the temperature of the ground, because we see a higher and often colder layer if the air absorbs at this wavelength.

### How hot is a rock without air?

To interpret a measured temperature, we compare it with an expected one.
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
Air of medium thickness moves a part of the heat to the night side.
Thick air can make both sides almost equally warm, so that the light of the planet hardly changes, but on very hot planets the difference can stay large, as we see below for hot Jupiters.

```{figure} ../figures/week7/three_planets.avif
:name: fig:w7-three-planets
:alt: Three planets coloured by temperature above their light curves, where the planet without air has a black night side and a strongly varying curve and the one with thick air has an almost flat curve.
:width: 100%
:align: center

Three dark planets that receive the same starlight. Top: temperature of the planet, seen from the side, with the star on the left. Bottom: light of the planet against the orbital phase, with the eclipse at phase 0.5. Schematic: a fixed part of the heat (0, 50 and 95 percent) is spread evenly. Course-original figure ({script}`week7/three_planets`).
```

{numref}`fig:w7-day-side` compares five rocky planets with a dark rock (upper line) and a dark planet with full heat transport (lower line).
LHS 3844 b and TRAPPIST-1 b lie on or near the upper line, and TRAPPIST-1 c lies between the lines.
However, 55 Cancri e and TOI-561 b, the two hottest planets, lie below the lower line, although for 55 Cancri e the difference is only about twice the error.
These five planets were chosen because they differ, so they do not show how common air is: other rocky planets of small stars, such as GJ 486 b and GJ 1132 b in {ref}`week 2 <week2>`, also look like rock without thick air {cite:p}`WeinerMansfield2024,Bennett2025`.

```{figure} ../figures/week7/day_side_temperature.avif
:name: fig:w7-day-side
:alt: Plot of day side temperature against received energy, with LHS 3844 b and TRAPPIST-1 b near the upper line, TRAPPIST-1 c between the lines, and 55 Cancri e and TOI-561 b below both lines.
:width: 75%
:align: center

Temperature of the day side against the received energy for five rocky planets. Lines: Eq. {eq}`eq:w7-day-side` with an albedo of 0, for no heat transport (solid) and full heat transport (dashed). Points: brightness temperatures, measured at different wavelengths, with their errors {cite:p}`Kreidberg2019,Gillon2026,Hu2024,Teske2025`. TOI-561 b: middle and range of three analyses. Orange squares: probably no thick air. Green diamond: unclear. Blue circles: evidence for air. NASA Exoplanet Archive {cite:p}`Christiansen2025`, 24 December 2026. Course-original figure ({script}`week7/day_side_temperature`).
```

A cold day side has more than one possible reason.
A bright rock that reflects much light can imitate air, because Eq. {eq}`eq:w7-day-side` contains the factor $1-A_{\rm B}$.
Such bright surfaces are unlikely on rocky planets of M dwarfs with equilibrium temperatures between 300 and 880 K, as one study argues {cite:p}`Koll2019`.
However, in simulated eclipses of thirty rocky planets, surfaces and atmospheres are harder to tell apart than earlier work suggested {cite:p}`Hammond2025`.
Even a hot day side does not prove that air is missing, because some thick atmospheres can look as bright as a black body in one wavelength band.
The authors of these simulations therefore propose to search for light from the night side.
If the rotation is locked and the heat from the interior is small, such light is strong evidence for air, because solid rock cannot carry heat to the night side.

### LHS 3844 b: a dark bare rock

LHS 3844 b has 1.3 Earth radii and orbits a small red star in only 11 hours {cite:p}`Christiansen2025`.
The space telescope Spitzer observed it for 100 hours ({numref}`fig:w7-kreidberg-curve`) {cite:p}`Kreidberg2019`.
Three results agree with a rock without air.
The day side is at 1040 ± 40 K, which is the temperature of a dark bare rock.
The night side is not detected, and the data allow any temperature from 0 to 710 K.
The light is strongest around the eclipse, which means that the hottest point lies directly below the star, where the star stands overhead.
The measured shift from this point is consistent with zero, with an error of 6 degrees.

<!-- Fig. 1 of Kreidberg et al. 2019 -->
```{figure} ../figures/week7/kreidberg_2019_curve.avif
:name: fig:w7-kreidberg-curve
:alt: Light curve that rises to about 420 parts per million on both sides of the eclipse and falls to nearly zero near the transits, next to a map with a bright spot in its centre.
:width: 100%
:align: center

(a) Light of LHS 3844 b at 4.5 micrometres against the orbital phase. Black points: data. Red line: best model, with the eclipse at phase 0.5 and the transit near the phases 0 and 1. (b) Temperature map of the model, with about 1200 K in the centre and 1040 K for the whole day side. The night side and the latitudes are not measured. Reproduced from {cite:t}`Kreidberg2019`.
```

How much air does this exclude?
{numref}`fig:w7-kreidberg-pressure` compares the measured depth with model atmospheres of oxygen and carbon dioxide.
More carbon dioxide makes the eclipse shallower, because it absorbs light at 4.5 micrometres.
For oxygen with little carbon dioxide, more air also makes it shallower, because air moves heat to the night side.
All model atmospheres with more than 10 bar are excluded, which includes air as thick as on Venus (about 90 bar, {ref}`week 5 <week5>`).
An atmosphere of pure carbon dioxide is excluded down to 0.006 bar, the pressure on Mars, but thin oxygen with little carbon dioxide still fits.
In a model of the same study, however, the wind of the star removes such thin air, unless gas from the interior replaces it.

<!-- Fig. 3 of Kreidberg et al. 2019 -->
```{figure} ../figures/week7/kreidberg_2019_pressure.avif
:name: fig:w7-kreidberg-pressure
:alt: Line plot in which the predicted eclipse depth mostly falls with rising surface pressure, so that only thin oxygen with little carbon dioxide reaches the grey band of the measured depth.
:width: 80%
:align: center

Predicted eclipse depth of LHS 3844 b against the surface pressure. Black line with grey band: measured depth with its error. Solid blue line: pure carbon dioxide, partly covered by the legend. Other blue lines: oxygen with a little carbon dioxide. Orange arrow: pressures that the data exclude. Pink arrow: thin air that the wind of the star removes in a model. Reproduced from {cite:t}`Kreidberg2019`.
```

In three eclipses between 5 and 12 micrometres, JWST measured a day side of 985 K (+16, −17 K) {cite:p}`Zieba2026`.
This is colder than the Spitzer value but consistent with it.
Together with the Spitzer data, the JWST spectrum lowers the limit from 10 bar to about 1 bar, the pressure on Earth.
This limit holds for carbon dioxide or oxygen, both with a trace of the volcanic gas sulfur dioxide and without clouds.
Pure oxygen or nitrogen was not tested, and 1 bar of them may still be possible, because these gases absorb almost nothing at the observed wavelengths.

### TRAPPIST-1 b and c: one clear case and one open case

The small star TRAPPIST-1 has seven rocky planets ({ref}`week 1 <week1>`).
JWST observed five eclipses of the innermost planet at 15 micrometres, a wavelength at which carbon dioxide absorbs, and found a depth of 861 ± 99 ppm ({numref}`fig:w7-greene-eclipse`) {cite:p}`Greene2023`.
This depth corresponds to 503 ± 27 K, which is close to the 508 K of a black rock without heat transport.
Full heat transport would lead to about 400 K, which does not agree with the data.
A later study added an eclipse at 12.8 micrometres, and two possibilities were left, which {cite:t}`Gillon2026` summarise.
The first is a rock without air, and the second is a thick atmosphere of carbon dioxide, in which haze heats the upper air so that the gas adds light instead of removing it.

<!-- Fig. 1a of Greene et al. 2023 -->
```{figure} ../figures/week7/greene_2023_eclipse.avif
:name: fig:w7-greene-eclipse
:alt: Many scattered grey points with black averages, where a red line drops from about 900 parts per million to zero for a short time around phase 0.5 and then returns.
:width: 95%
:align: center

Eclipse of TRAPPIST-1 b at 15 micrometres, from five observations together: light of the planet in parts per million of the starlight against the orbital phase. Grey points: single measurements. Black points: averages. Red line: one of two fits, with a drop of about 900 ppm, whereas the adopted value of 861 ppm is the mean of both. The second panel of the original figure is left out. Reproduced from {cite:t}`Greene2023`.
```

TRAPPIST-1 c receives about half as much light as planet b.
Its eclipse at the same wavelength corresponds to 380 ± 31 K {cite:p}`Zieba2023`.
This lies between the 430 K of a dark rock and the 340 K of a planet with full heat transport.
However, the error is so large that the temperature alone excludes neither.
Without clouds, the data exclude pure carbon dioxide of 0.1 bar or more, which would make the eclipse shallower.

To search for light from the night side, {cite:t}`Gillon2026` observed the system for 59 hours without a break ({numref}`fig:w7-gillon-curve`).
The day side of planet b is at 490 ± 17 K, with no clear light from its night side and no shift of the peak.
These data no longer favour the thick air with haze, so the planet is unlikely to have a substantial atmosphere.
Planet c is less clear.
Its day side is at 369 ± 23 K, and its night side is not clearly detected either, although some heat transport remains possible.
A surface that reflects more light than that of planet b agrees with these data.
So does 1 bar of pure oxygen, or thinner air (below 0.1 bar) with traces of carbon dioxide and water.
Atmospheres of 1 bar or more with a strong greenhouse effect are disfavoured for both planets, although the errors for planet c are too large to exclude every such model.

<!-- Fig. 1b of Gillon et al. 2026 -->
```{figure} ../figures/week7/gillon_2026_curve.avif
:name: fig:w7-gillon-curve
:alt: Light curve in which black points and a red model line rise slowly to a maximum, fall again to a minimum, and show narrow deep drops and a few steep peaks.
:width: 75%
:align: center

Light of the TRAPPIST-1 system at 15 micrometres, relative to the star, against time in days (BJD). Black points: data. Red line: model of the star with planets b and c. Its slow wave exists because the day sides of the planets turn toward us and away from us. Single letters: transits. "b+c": eclipse of both planets. "c/b": one planet may cover the other. "i": possible planet that is not confirmed. Steep peaks: short bursts of light from the star. The word "occultation" in the figure means eclipse. Reproduced from {cite:t}`Gillon2026`.
```

### Two hot planets that are colder than bare rock

The day sides of 55 Cancri e and TOI-561 b, which orbit stars like the Sun, are much colder than a dark rock without air would be.
Is an atmosphere the reason?
With about 1.9 Earth radii, 55 Cancri e has the size of a small sub-Neptune ({ref}`week 1 <week1>`), but its density of 6.7 g/cm³ {cite:p}`Christiansen2025` fits a planet that is mostly rock.
The equilibrium temperature is about 2000 K, and the day side is expected to be molten rock, as on the lava planets of {ref}`week 6 <week6>`.
Molten rock is dark, and a dark planet without heat transport would have a day side of 2511 K.
However, JWST measured only 1796 ± 88 K, and a thin vapour of hot rock is not enough to explain this difference {cite:p}`Hu2024`.
Currents in the molten rock are also too slow to carry enough heat to the night side {cite:p}`Koll2019,Hu2024`.

The spectrum in {numref}`fig:w7-hu-spectrum` combines two instruments of JWST.
One recorded 4 to 5 micrometres on 24 November 2022, with strong noise of unknown origin, whereas the other recorded longer wavelengths on 24 March 2023.
This spectrum is much closer to models with carbon dioxide or carbon monoxide than to the model with only a vapour of rock.
Hu and colleagues conclude that the planet has an atmosphere that is probably rich in one of these gases.
In their models, a magma ocean can produce and refill such an atmosphere by outgassing ({ref}`week 5 <week5>`).

<!-- Fig. 3 of Hu et al. 2024 -->
```{figure} ../figures/week7/hu_2024_spectrum.avif
:name: fig:w7-hu-spectrum
:alt: Spectrum in which the black measured points lie far below the red curve for a lava world with rock vapour and close to several curves for air with carbon or nitrogen gases.
:width: 85%
:align: center

Eclipse depth of 55 Cancri e against wavelength. Black points with errors: JWST. Grey: two older measurements with Spitzer. Red: model with only a vapour of rock. Other colours: models with carbon or nitrogen gases. Coloured dots: averages of the models. Dashed: black bodies. Between 4 and 5 micrometres, noise hides the absolute depth, so the authors moved these points to a mean of 60 ppm, and only their shape counts. In the legend, C/O is the ratio of carbon to oxygen atoms, and fO₂ is the available oxygen of {ref}`week 5 <week5>`. A smaller χ² means a better fit. Reproduced from {cite:t}`Hu2024`.
```

The picture became less simple when {cite:t}`Patel2024` compared five eclipses at 4.5 micrometres, including that of Hu and colleagues on 24 November.
Although four of the five lie within one week, the depth ranges from 7 ± 9 ppm, which is no detection, to 119 ppm ({numref}`fig:w7-cancri-eclipses`).
Both ends of this range depend on the data analysis, but the depth changes in each of the five methods that were compared.
A stable atmosphere does not change like this.
Possible reasons are gas that comes out of the magma ocean in bursts, or a patchy ring of dust around the star.

```{figure} ../figures/week7/cancri_eclipses.avif
:name: fig:w7-cancri-eclipses
:alt: Plot of five eclipse depths with error bars, which rise from 7 parts per million in the first visit to 119 in the fourth visit and then fall slightly.
:width: 65%
:align: center

Eclipse depth of 55 Cancri e at 4.5 micrometres for five visits of JWST, with errors. The first depth (orange) is consistent with zero. Values from Table 1 of {cite:t}`Patel2024`. Course-original figure ({script}`week7/cancri_eclipses`).
```

Two studies of 2026 disagree about the gas.
{cite:t}`Snellen2026`, in a preprint, searched the same five visits for the many bright lines of carbon monoxide that shift with the orbital motion of the planet.
The combined signal of these lines reaches about 8σ on 18 November, the visit with the smallest depth.
Two other visits show weak signs at about 3σ, and two show nothing.
Bright lines mean that the temperature rises with height, the thermal inversion of {ref}`week 2 <week2>`.
Lines this strong require a very steep rise, which models of a static atmosphere hardly produce.
Because the rise is steepest in gas with much hydrogen, the best models contain much of it.
In these models, carbon dioxide is at least 1000 times less abundant than carbon monoxide, because more of it would hide the lines.
In contrast, {cite:t}`Zhan2026` compared the spectrum of Hu and colleagues with models in three dimensions and found at least 10 bar of air.
In these models the air has at least 1 percent carbon dioxide, and the rest can be carbon monoxide or nitrogen.
A burst of gas could explain the changes only if the gas disappeared again within days.
So much air cannot escape this fast, so this study prefers other reasons, for example clouds.
Nevertheless, both studies support an atmosphere.

TOI-561 b is a second case.
Its density of 4.3 g/cm³, low for a rocky planet of about 1.4 Earth radii, was the first hint of a thick atmosphere, although its star contains little iron, so a small iron core could also explain a part of it.
The measured day side is between 1800 and 2150 K, depending on the analysis, whereas a dark rock without heat transport would be at 2950 K {cite:p}`Teske2025`.
No single gas is detected.
Therefore, the main evidence for an atmosphere is this low temperature.

### Back to the cosmic shoreline

The cosmic shoreline of {cite:t}`Zahnle2017` separates the bodies with air from those without air in the solar system ({ref}`week 4 <week4>`).
Gravity holds the air and the energy of the star removes it, so a planet with a higher escape velocity $v$ can keep its air at a higher received energy $I$.
The line follows $I \propto v^4$, and now we can test it with rocky exoplanets ({numref}`fig:w7-shoreline`).

```{figure} ../figures/week7/shoreline_today.avif
:name: fig:w7-shoreline
:alt: Logarithmic plot with a rising dashed line, where TOI-561 b and 55 Cancri e lie far above the line, LHS 3844 b close to it, and TRAPPIST-1 b and c below it near Venus.
:width: 85%
:align: center

Received energy against escape velocity for the solar system and for the five rocky planets of this section, with logarithmic axes. Dashed line: the cosmic shoreline, $I \propto v^4$, where {cite:t}`Zahnle2017` drew it by eye. Blue area: planets here can keep their air in the simple picture. Values of the exoplanets from the NASA Exoplanet Archive {cite:p}`Christiansen2025`, 24 December 2026. Course-original figure ({script}`week7/shoreline_today`).
```

LHS 3844 b lies close to the line on the side without air, which is consistent with the lack of thick air.
However, 55 Cancri e and TOI-561 b lie far on the same side and still show evidence for air, possibly because a magma ocean refills the atmosphere.
TRAPPIST-1 b seems to be the opposite case, because it lies on the side with air although the data show no thick air.
The vertical axis counts all light together, whereas small stars are estimated to emit a larger part of their light as X-rays and ultraviolet light, which can drive the escape {cite:p}`Zahnle2017`.
In a newer model, the border therefore also depends on the luminosity of the star, and it rises more steeply, with about $v^{5.9}$ ({ref}`week 4 <week4>`) {cite:p}`BertaThompson2026`.
For a star as faint as TRAPPIST-1 this border lies at much weaker light, so that planet b is on the side without air.
This agrees with the data.
The agreement is not an independent test, because the planet was part of the data for the model.
The two hot planets were not used for the fit, because a molten planet can replace the air that it loses.
If we extend the new border to them, 55 Cancri e falls on the side with air, and only TOI-561 b remains an exception.
Thus, the shoreline is a trend rather than a law.

## What do phase curves measure?

An eclipse shows one side of a planet, whereas a **phase curve** follows the light of the planet during a whole orbit.
A planet with locked rotation turns all its sides toward us in this time, so the curve is a scan around its equator.

### Three numbers from one curve

{numref}`fig:w7-read-phase-curve` shows the three numbers that we read from a phase curve.
The depth of the eclipse measures the brightness of the day side.
The light that remains just before and after the transit measures the brightness of the night side.
The time of the maximum shows where the hottest region lies, the **hot spot**.
Without winds, the hot spot lies directly below the star, and the curve has its peak at phase 0.5, where the eclipse hides it.
If the peak comes earlier, the hot spot lies east of this point, and the angle between the hot spot and this point is the **hot spot offset**.
This holds for infrared light, the heat of the planet, whereas in visible light bright clouds can also move the peak.

```{figure} ../figures/week7/read_phase_curve.avif
:name: fig:w7-read-phase-curve
:alt: Model light curve with arrows for the amplitude, the eclipse depth, the light of the night side and the shift of the peak, which lies a little before the eclipse at phase 0.5. Four disks above the curve show the side that we see. The hot spot is in the centre at the peak and out of sight on the last disk.
:width: 75%
:align: center

How to read a phase curve. The disks show the side of the planet that we see, with a bright day side, a dark night side, the hot spot in yellow and east on the right. The eclipse is at phase 0.5, and the night side faces us at the phases 0 and 1. The amplitude is the difference between maximum and minimum. The minimum also comes earlier, because the coldest region is shifted as well. Schematic, without the transit. Course-original figure ({script}`week7/read_phase_curve`).
```

Why does an early peak mean east?
The evening side, where air that moves east leaves the day, lies east of the point below the star.
Shortly before the eclipse, between the second and the third position in {numref}`fig:w7-orbit-light-curve`, we see most of the day side together with this evening side.
Therefore, a planet that is brightest at this time is hottest in the east (disks in {numref}`fig:w7-read-phase-curve`).

### The race between cooling and wind

What decides whether the hot spot moves?
The wind carries the heated gas toward the night side, while the gas loses its heat to space.
Two times compete: the time that the gas requires to cool, and the time that the wind requires to carry it over a distance of one planetary radius ({numref}`fig:w7-cooling-and-wind`).
If the gas cools much faster than the wind moves it, the heat never leaves the day side, so the night side is cold and the hot spot stays below the star.
The faster the wind, the further the hot spot moves to the east, and the smaller the contrast between day and night becomes.
If the wind is much faster than the cooling, the whole planet has nearly the same temperature.
Therefore, the shift is easiest to see when the two times are similar.

```{figure} ../figures/week7/cooling_and_wind.avif
:name: fig:w7-cooling-and-wind
:alt: Three rings coloured by temperature, where the hot region stays on the side of the star in the first, moves along with the wind in the second, and has almost vanished in the third.
:width: 100%
:align: center

Temperature around the equator of a planet with locked rotation, seen from above the north pole, with the star on the left. From left to right, the cooling time is 0.02, 1.5 and 40 times the wind time, and the hottest point lies 0, 31 and 70 degrees east. Schematic: calculated from starlight, heat loss and a steady wind. Idea from {cite:t}`Showman2011`. Course-original figure ({script}`week7/cooling_and_wind`).
```

Among nine hot Jupiters ({ref}`week 1 <week1>`), the hotter planets tend to have a larger contrast between day and night ({numref}`fig:w7-komacek-contrast`), although the sample is small and two values are lower limits.
One explanation comes from models, in which the uneven heating starts waves that travel toward the night side and level out the temperature {cite:p}`Komacek2016`.
Hotter planets lose their heat faster, because the emitted heat rises with the fourth power of the temperature.
This weakens the waves, so the contrast stays larger.
However, the night sides of twelve hot Jupiters are mostly near 1100 K and become only a little hotter in stronger light, which suggests that clouds there also control how much heat we see {cite:p}`Keating2019`.

Models predict that the contrast becomes smaller again above about 2300 K, because hydrogen molecules take up heat when they split on the day side and release it when they join again on the night side.
This can explain the small contrast of several very hot planets {cite:p}`Showman2020`, although WASP-12 b in the figure has a large one.

<!-- Fig. 1 of Komacek and Showman 2016 -->
```{figure} ../figures/week7/komacek_2016_contrast.avif
:name: fig:w7-komacek-contrast
:alt: Plot of nine hot Jupiters in which the contrast between day and night tends to rise with the equilibrium temperature, with large scatter and with two lower limits drawn as bare lines.
:width: 75%
:align: center

Contrast between day and night of nine hot Jupiters against the equilibrium temperature: the difference of the brightness temperatures, divided by that of the day side. A value of 0 means the same temperature on both sides, and 1 means a night side without any light. The two lines without a symbol are lower limits, green for WASP-43 b and blue for WASP-18 b. Reproduced from {cite:t}`Komacek2016`.
```

### HD 189733 b: one of the first maps

Spitzer observed the hot Jupiter HD 189733 b for 33 hours, slightly more than half an orbit ({numref}`fig:w7-knutson-map`) {cite:p}`Knutson2007`.
At 8 micrometres, the faintest side that turned toward us is at 973 ± 33 K and the brightest side 1212 ± 11 K.
Both values are averages over the half of the planet that we see.
The night side is thus far from cold, which requires an atmosphere that carries heat there.
The peak comes 2.3 ± 0.8 hours before the eclipse, or 16 ± 6 degrees in the orbit, so the map has its brightest region in the east.

<!-- Fig. 1b and Fig. 3a of Knutson et al. 2007 -->
```{figure} ../figures/week7/knutson_2007_map.avif
:name: fig:w7-knutson-map
:alt: Curve of points that rises toward a maximum just before the eclipse, next to an oval map of the planet whose brightest region lies to the right of the centre.
:width: 100%
:align: center

Phase curve of HD 189733 b at 8 micrometres (left) and the map of its brightness, where lighter colours mean more light (right). Solid line: best model. Dashed line: the star alone. In the map, the point below the star is in the centre and east is to the right. The brightest of its 12 slices lies 30 degrees east, a coarser value than the 16 degrees in the text. Reproduced from {cite:t}`Knutson2007`.
```

### GJ 1214 b: a mirror of haze or clouds

JWST extends this method to smaller and cooler planets such as GJ 1214 b, a sub-Neptune with about 2.7 Earth radii {cite:p}`Christiansen2025`.
Its transmission spectrum from Hubble is flat, which indicates that clouds or haze hide the gas ({ref}`week 2 <week2>`).
The observation lasted 41 hours, a little longer than one orbit ({numref}`fig:w7-kempton-curve`) {cite:p}`Kempton2023`.
The day side is at 553 ± 9 K and the night side at 437 ± 19 K.
Together, the two sides emit much less heat than a dark planet at the same distance would, so the planet must reflect about half of its starlight.
Its albedo is 0.51 ± 0.06, although choices in the data analysis can make the error as large as 0.12.

<!-- Fig. 1a and 1b of Kempton et al. 2023 -->
```{figure} ../figures/week7/kempton_2023_curve.avif
:name: fig:w7-kempton-curve
:alt: Two panels with the same light curve, of which the upper shows one deep transit and the lower shows a weak wave with a maximum before the eclipse at phase 0.5.
:width: 80%
:align: center

Phase curve of GJ 1214 b between 5 and 12 micrometres, in percent of the starlight. (a) The full curve with the deep transit at phase 0. (b) The same data with an axis about seven times finer and the eclipses at the phases −0.5 and 0.5. Black dots: data. Red: averages. Black line: best model. Dashed line: the star alone. Reproduced from {cite:t}`Kempton2023`.
```

To understand the curve, Kempton and colleagues compared it with a **general circulation model (GCM)**.
Such a model divides the atmosphere into a three-dimensional grid and calculates temperature, light and wind in each cell.
{numref}`fig:w7-kempton-models` shows that models with clear air absorb too much starlight and are too bright.
No model fits the whole curve.
A thick haze that reflects light comes closest, in an atmosphere where the heavy elements ({ref}`week 2 <week2>`) are more than 100 times as abundant as in the Sun.

<!-- Fig. 3 of Kempton et al. 2023 -->
```{figure} ../figures/week7/kempton_2023_models.avif
:name: fig:w7-kempton-models
:alt: Three panels with a black measured curve and coloured model curves, which mostly lie above the measurement for clear air and closer to it for reflective haze.
:width: 80%
:align: center

Measured phase curve of GJ 1214 b (black line, with grey error ranges) and models (coloured lines). (a) Clear air with different amounts of heavy elements, in units of the Sun. (b) Three kinds of haze, of which soot is the darkest and "max. refl." reflects most. (c) The most reflective haze with different amounts of heavy elements. Reproduced from {cite:t}`Kempton2023`.
```

### A map from the edge of an eclipse

A phase curve contains almost no information about latitude.
The edges of an eclipse show how far a bright region lies from the equator, although not whether it lies north or south.
When the planet slides behind the star, the star covers it strip by strip, and the strips are tilted if the planet does not cross behind the centre of the star.
Building a map from these strips is called **eclipse mapping**, and {cite:t}`Hammond2024` did this for the hot Jupiter WASP-43 b ({numref}`fig:w7-hammond-map`).
The map puts the hot spot 7.75 ± 0.36 degrees east.
This small error holds only for one way to build the map, and other ways lead to about 0 to 20 degrees.

<!-- Fig. 3, first panel, of Hammond et al. 2024 -->
```{figure} ../figures/week7/hammond_2024_map.avif
:name: fig:w7-hammond-map
:alt: Colour map of a planet in which nested rings brighten toward a hot spot slightly to the right of and below the centre, while the night side at both edges is dark blue.
:width: 65%
:align: center

Map of the brightness of WASP-43 b, in parts per million of the starlight, against longitude and latitude. The point below the star is at the crossing of the dashed lines, and east is to the right. Only the day side, between the longitudes −90 and 90 degrees, has information about latitude. The choice of which pole is north is arbitrary. Reproduced from {cite:t}`Hammond2024`.
```

## How do the atmospheres of hot planets move?

The large-scale wind pattern of a planet is its **atmospheric circulation**.
Because Earth rotates, the Sun heats all longitudes in turn, whereas on a planet with locked rotation the same side is heated without a break.

### One hot side makes a jet

One might expect that the air flows from the hot side to the cold side in all directions.
However, the heating pattern also creates waves in the atmosphere that are as large as the planet itself ({numref}`fig:w7-waves-make-jet`) {cite:p}`Showman2011`.
The waves near the equator are shifted to the east of the point below the star, while those at higher latitudes are shifted to the west.
Together they form a pattern with the opposite tilt north and south of the equator, which carries eastward momentum from high latitudes to the equator.
The air at the equator is pushed to the east until a strong wind, called a **jet**, blows all the way around the planet.

```{figure} ../figures/week7/waves_make_jet.avif
:name: fig:w7-waves-make-jet
:alt: Map with tilted ovals for wave crests and troughs north and south of the equator, dashed arrows that point toward the equator, and one thick arrow to the right along it.
:width: 100%
:align: center

How waves make a jet, on a map of the planet with the heated side in the centre. Ovals: tilted crest (high pressure) and trough (low pressure) of one wave as large as the planet, without its part at the equator, which is shifted to the east. Dashed arrows: eastward momentum that the wave brings to the equator. Thick arrow: the jet. Schematic, after Fig. 1 of {cite:t}`Showman2011`. Course-original figure ({script}`week7/waves_make_jet`).
```

This state is called **superrotation**, because the air at the equator moves around the planet faster than the planet itself rotates.
In models of hot Jupiters the jet typically reaches 2 to 4 km/s {cite:p}`Showman2020`.
Strong friction, for example by a magnetic field, can weaken the jet, and the air then flows mostly from the day side to the night side {cite:p}`Showman2020`.
{numref}`fig:w7-showman-jet` shows the jet in a GCM of HD 189733 b, where the hottest region lies east of the point below the star, as in the measured map ({numref}`fig:w7-knutson-map`).

<!-- Fig. 12, top panel, of Showman and Polvani 2011 -->
```{figure} ../figures/week7/showman_2011_jet.avif
:name: fig:w7-showman-jet
:alt: Temperature map with wind arrows that point to the right all along the equator, where the hottest region lies to the right of the centre and two cool spots lie on the night side.
:width: 80%
:align: center

Temperature in K (colour) and wind (arrows) in a three-dimensional model of HD 189733 b, against longitude and latitude. The point below the star is at longitude 0. The model shows the level with a pressure of 30 millibar, close to the layer that we see in the infrared. Reproduced from {cite:t}`Showman2011`.
```

### WASP-43 b: clouds on the night side

The hot Jupiter WASP-43 b is a good test for these models, because JWST measured its spectrum during a whole orbit ({numref}`fig:w7-bell-curve`) {cite:p}`Bell2024`.
The day side is at 1524 ± 35 K and the night side at 863 ± 23 K.
These temperatures correspond to a contrast of 0.43.
The limit for WASP-43 b in {numref}`fig:w7-komacek-contrast` is higher, but it comes from older data at other wavelengths and is not strict.

<!-- Fig. 1b, 1c and 1d of Bell et al. 2024 -->
```{figure} ../figures/week7/bell_2024_curve.avif
:name: fig:w7-bell-curve
:alt: Light curve of a planet that rises from a low level near the transit to a high level next to both eclipses, above two spectra that increase with wavelength.
:width: 100%
:align: center

WASP-43 b with JWST. (b) Light of the planet between 5 and 10.5 micrometres, in parts per million of the starlight, against the orbital phase. (c) Spectrum of the day side. (d) Spectrum of the night side. Grey points: data. Black points: averages. Red line: best model. Dotted lines: black bodies ("BB") chosen by eye. Hatched areas: not reliable. Reproduced from {cite:t}`Bell2024`.
```

Bell and colleagues compared the curve with 31 runs of GCMs ({numref}`fig:w7-bell-models`).
Models with a clear sky are too bright on the night side.
Models with clouds there fit better, because the clouds hide the warm layers below them and we see only the cold cloud tops.
This evidence for clouds is indirect.
The spectrum does not show the clouds themselves or their material, and no single model fits the curve and the spectra at the same time.
Stronger friction, which slows the wind, can also lead to a colder night side {cite:p}`Komacek2016`.

<!-- Fig. 2 of Bell et al. 2024 -->
```{figure} ../figures/week7/bell_2024_models.avif
:name: fig:w7-bell-models
:alt: Light curve with black data points, where a band of red model curves lies above the points near phase 0 and a wide band of blue model curves encloses them.
:width: 80%
:align: center

Phase curve of WASP-43 b (black points, processed with the software Eureka!) and 31 runs of circulation models. Red: models without clouds. Blue: models with clouds on the night side. The coloured areas show the full range of each group. The night side faces us near phase 0. The points with almost no light belong to the eclipses, which the models do not include. Reproduced from {cite:t}`Bell2024`.
```

### Morning is not evening

The jet also changes what we see during a transit, when starlight passes through the air along the edge of the planet.
This ring of air has two halves ({numref}`fig:w7-morning-evening`).
On the **evening edge**, where the day ends for the air, the jet brings air from the hot day side.
On the **morning edge**, the air comes from the cold night side.

```{figure} ../figures/week7/morning_evening.avif
:name: fig:w7-morning-evening
:alt: Drawing of a dark planet in front of its star, with an orange evening edge on the left, a blue morning edge on the right and a jet arrow that points to the right.
:width: 90%
:align: center

A planet with locked rotation in front of its star, as we see it, with north up and the night side toward us. The jet flows to the east, in the direction in which the planet moves, so the trailing edge is the evening edge and the leading edge is the morning edge. The coloured ring is drawn far too thick. Course-original figure ({script}`week7/morning_evening`).
```

{cite:t}`Espinoza2024` separated the two edges for WASP-39 b, the example planet of {ref}`week 2 <week2>`.
This is possible because the leading (morning) edge touches the star first, so two edges of different size make the transit slightly asymmetric.
However, a small error in the time of the transit has a similar effect, so the method requires a very precise orbit, which the authors took from other data.
The evening edge has a transit depth that is larger by 405 ± 88 ppm on average ({numref}`fig:w7-espinoza-edges`).
The best explanation is an evening edge that is hotter by about 180 K, with an error of about 60 K, because hot air extends further out.
Models suggest that the morning edge also has more clouds, but the data do not prove this.

<!-- Fig. 2b of Espinoza et al. 2024 -->
```{figure} ../figures/week7/espinoza_2024_edges.avif
:name: fig:w7-espinoza-edges
:alt: Two spectra of the same planet, where the red one of the evening edge lies above the blue one of the morning edge at most wavelengths, and both have a bump near 4.4 micrometres.
:width: 85%
:align: center

Spectra of the evening edge (red) and of the morning edge (blue) of WASP-39 b. The figure calls them terminators, or limbs. Vertical axis: the part of the transit depth that belongs to each half of the planet. Lines: best models. Large and small points: the same data in wide and in narrow wavelength bins. The bump between about 4.2 and 4.6 micrometres is the band of carbon dioxide from {ref}`week 2 <week2>`. Reproduced from {cite:t}`Espinoza2024`.
```

### The wind itself

So far we have seen the wind only through the temperature, whereas the Doppler effect of {ref}`week 1 <week1>` can measure it directly.
During a transit the night side faces us.
At the evening edge the jet comes from the day side behind the planet and blows toward us, and at the morning edge it returns to the day side and blows away from us.
A spectrograph with a very high resolution can therefore see two opposite shifts in the lines of the planet.
A transit of the hot Jupiter WASP-127 b, observed with the Very Large Telescope, shows water and carbon monoxide, each with two signals ({numref}`fig:w7-nortmann-peaks`) {cite:p}`Nortmann2025`.
One moves toward us and the other away from us, each at about 8 km/s.
In the best model the air moves at 9.3 km/s at the equator.
A locked rotation of the planet explains 1.6 km/s of this speed, so the jet moves at 7.7 ± 0.2 km/s relative to the planet.
The jet is much faster than the usual 2 to 4 km/s of the models, and faster than sound, which moves at about 3 km/s there.

<!-- Fig. 2, bottom row, of Nortmann et al. 2025 -->
```{figure} ../figures/week7/nortmann_2025_peaks.avif
:name: fig:w7-nortmann-peaks
:alt: Three panels with a noisy curve around zero that has two narrow peaks, a higher one at about minus 8 and a lower one at about plus 8 kilometres per second.
:width: 100%
:align: center

Signal of water (left), carbon monoxide (centre) and both together (right) in WASP-127 b, against the velocity relative to the planet. Vertical axis (CCF): agreement of the data with a model spectrum shifted by this velocity, in units of the noise. Dotted lines: peaks near −8 and +8 km/s. A negative velocity points toward us. Without a jet, one peak near zero is expected. Reproduced from {cite:t}`Nortmann2025`.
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

- **"No thick atmosphere" does not mean "no atmosphere".** The data exclude thick air, for example more than 10 bar on LHS 3844 b. Thinner air is often still possible, and on this planet perhaps even 1 bar of pure oxygen or nitrogen.
- **A cold day side does not always mean that winds carry heat away.** A bright surface or clouds also make the day side colder, and a gas that absorbs in the observed band makes it look colder. At 1800 to 2150 K, TOI-561 b looks colder than a dark planet with full heat transport, which would be at 2310 K {cite:p}`Teske2025`, so heat transport alone may not be enough.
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

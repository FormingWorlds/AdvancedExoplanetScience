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

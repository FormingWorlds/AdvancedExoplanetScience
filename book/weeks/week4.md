---
myst:
  html_meta:
    description: "How planets lose their atmospheres, and how this loss shapes the population of small planets."
---

(week4)=

# Week 4: Atmospheric escape

How planets lose their atmospheres, and how this loss shapes the population of small planets.

## Sessions

| Session | Date | Time | Room | Led by |
|---|---|---|---|---|
| Lecture | Tue 2 Mar (to be confirmed) | 13:00 to 15:00 | 5419.0257 | Mara Attia |
| Tutorial | Thu 4 Mar | 11:00 to 13:00 | 5419.0257 | Ioannis Panagiotou |
| Discussion | Fri 5 Mar | 11:00 to 13:00 | 5419.0257 | Emeline Decocq, Saphira Brandenberger |

The date of the lecture and the content of this page are still to be confirmed with the lecturer.

## Materials

| Material | Link |
|---|---|
| Lecture slides | [Slides of week 4 (PDF)](../_static/slides/week4.pdf) |
| Papers for the student talks | [Owen and Wu (2013)](https://scixplorer.org/abs/2013ApJ...775..105O/abstract), [Spake et al. (2018)](https://scixplorer.org/abs/2018Natur.557...68S/abstract), [Zhang et al. (2023)](https://scixplorer.org/abs/2023AJ....165...62Z/abstract) |
| Worksheet | Online on Tuesday 2 March, after the lecture |
| Solutions of the worksheet | Online on Thursday 4 March, after the tutorial |

```{admonition} Learning goals
:class: tip
After this week you can

- use the Jeans parameter to say which gases escape easily from the top of an atmosphere, and explain why the temperature high up in the atmosphere counts,
- estimate with the energy limit how much gas a planet loses in the X-ray and ultraviolet light of its star, and name the limits of this estimate,
- explain how a transit in a line of hydrogen or helium shows escaping gas, and why it does not measure the loss directly,
- judge which features of the known planets escape can explain: the radius valley, the Neptune desert and the cosmic shoreline.
```

An atmosphere has no sharp upper end, and gas leaves it into space at every moment, on Earth and on every other planet with air.
For some planets this loss is too slow to matter, whereas others have a tail of escaping gas that is longer than the diameter of their star.
Some planets have probably lost all the hydrogen that they were born with.
This week explains these differences.

The chapter builds on the equilibrium temperature ({ref}`week 1 <week1>`), the scale height ({ref}`week 2 <week2>`) and the radius valley ({ref}`week 3 <week3>`).

## Fast particles and the edge of an atmosphere

### Particles have many speeds

The particles of a gas collide with each other, and because each collision changes their speeds, they do not all move equally fast.
The result is a fixed distribution, in which many particles have a speed near the most probable one and a few are much faster ({numref}`fig:w4-speeds`).
A hotter gas has faster particles, and at the same temperature light particles are faster than heavy ones.
At 1000 K the most probable speed is 4.1 km/s for a hydrogen atom, but only 1.0 km/s for an oxygen atom, which is 16 times heavier.

```{figure} ../figures/week4/speeds_of_particles.avif
:name: fig:w4-speeds
:alt: Two curves of particle speeds at 1000 kelvin, a narrow peak for oxygen near 1 kilometre per second and a broad one for hydrogen near 4, whose thin tail reaches past the escape velocity.
:width: 75%
:align: center

Speeds of hydrogen and oxygen atoms in a gas of 1000 K, as the fraction of the atoms per interval of 1 km/s. The dashed line is the speed that an atom needs to leave Earth from a height of 500 km, 10.8 km/s. The small panel enlarges the fast end of the hydrogen curve, and the shaded area marks the atoms that are fast enough. Course-original figure ({script}`week4/speeds_of_particles`).
```

A particle that leaves a planet has to work against gravity.
The **escape velocity** is the speed that is just enough to get away and never fall back.
It is the same for every particle, grows with the mass of the planet and falls with its radius.
From the surface of Earth it is 11.2 km/s, from the Moon only 2.4 km/s, and from Jupiter about 60 km/s ({numref}`fig:w4-escape-velocities`).
Throughout this chapter we follow one more planet, a sub-Neptune ({ref}`week 1 <week1>`) with 5 Earth masses and 2.5 Earth radii, which has an escape velocity of 15.8 km/s.

```{figure} ../figures/week4/escape_velocities.avif
:name: fig:w4-escape-velocities
:alt: Dot chart of escape velocities that rise from 2.4 kilometres per second for the Moon through 11.2 for Earth and 15.8 for the example sub-Neptune to 60 for Jupiter.
:width: 70%
:align: center

Escape velocity of the Moon, Mars, Earth, the sub-Neptune of our example and Jupiter. The axis is logarithmic. Masses and radii of the solar system from the [NASA Planetary Fact Sheets](https://nssdc.gsfc.nasa.gov/planetary/planetfact.html). Course-original figure ({script}`week4/escape_velocities`).
```

### The exobase: where collisions become rare

High speed alone is not enough to escape.
Near the ground of Earth even a fast particle hits another one after a tiny fraction of a millimetre and loses its direction and its extra speed.
A particle escapes only if three conditions are true at the same time: it is fast enough, it moves outward, and nothing is in its way.
The third condition is fulfilled only high up, where the air is thin.
The **exobase** is the height where a particle can travel about one scale height without a collision, which is at roughly 500 km on Earth ({numref}`fig:w4-exobase`).
At 250 km, for example, a particle flies only about 1 km between two collisions, whereas the scale height is about 45 km ([U.S. Standard Atmosphere of 1976](https://www.ngdc.noaa.gov/stp/space-weather/online-publications/miscellaneous/us-standard-atmosphere-1976/us-standard-atmosphere_st76-1562_noaa.pdf)).
Below the exobase the gas behaves like a fluid, whereas above it, in the **exosphere**, each particle flies on its own path.
Most particles fall back like a ball that is thrown upward, and only the fastest leave.

```{figure} ../figures/week4/where_atmosphere_ends.avif
:name: fig:w4-exobase
:alt: Sketch of particles that collide often in dense air and fly freely above about 500 kilometres, beside a curve of the air temperature that climbs to about 1000 kelvin high up.
:width: 100%
:align: center

The upper atmosphere of Earth. Left: sketch of the particles below and above the exobase. Their number and the length of their paths are not to scale. Right: temperature of the air against height, from the [U.S. Standard Atmosphere of 1976](https://www.ngdc.noaa.gov/stp/space-weather/online-publications/miscellaneous/us-standard-atmosphere-1976/us-standard-atmosphere_st76-1562_noaa.pdf). The dashed line in this panel is the equilibrium temperature of Earth. Course-original figure ({script}`week4/where_atmosphere_ends`).
```

The equilibrium temperature of Earth is about 255 K, but the gas near the exobase is at about 1000 K (right panel of {numref}`fig:w4-exobase`).
X-rays and ultraviolet light with very short wavelengths carry only a small part of the energy of sunlight.
However, the thin gas high up absorbs almost all of this light, so it becomes hot and conducts heat down to the cooler air below {cite:p}`Watson1981`.
Hence, escape depends on the temperature at the exobase and not on the temperature of the ground.

## Slow escape: how Earth loses hydrogen

### The Jeans parameter

The **Jeans parameter** $\lambda$ is the gravitational energy that holds a particle, divided by its thermal energy {cite:p}`Hunten1973,Watson1981`:

```{math}
:label: eq:w4-jeans
\begin{aligned}
\lambda &= \frac{G M_{\rm p} m}{k_{\rm B} T r} = \left(\frac{v_{\rm esc}}{v_{\rm th}}\right)^{2} \\
v_{\rm esc} &= \sqrt{\frac{2GM_{\rm p}}{r}}, \quad v_{\rm th}=\sqrt{\frac{2k_{\rm B}T}{m}}
\end{aligned}
```

Here $M_{\rm p}$ is the mass of the planet, $r$ the distance from its centre, $T$ the temperature there and $m$ the mass of the particle.
$G$ is the constant of gravity and $k_{\rm B}$ the Boltzmann constant.
The second form expresses the same ratio with two speeds, the escape velocity at this distance $v_{\rm esc}$ and the most probable speed of the particles $v_{\rm th}$.
For slow escape we use the values at the exobase.
A planet with a large value retains the gas, whereas a value of only a few means that the gas is lost easily.

```{admonition} Example in numbers
:class: note
Exobase of Earth, 500 km above the ground, 1000 K.
The escape velocity at this height is 10.8 km/s.
Hydrogen atoms have a most probable speed of 4.1 km/s, so $\lambda = (10.8/4.1)^2 \approx 7$.
The Jeans parameter grows with the mass of the particle, so helium, which is 4 times heavier, has $\lambda = 28$, and oxygen, 16 times heavier, has $\lambda = 112$.
```

The number of particles in the fast tail falls very steeply with $\lambda$.
At any moment, about 3 of 1000 hydrogen atoms at the exobase of Earth are faster than the escape velocity.
For oxygen the fraction is so small that we do not expect a single atom in the whole atmosphere to be fast enough.
Heat alone can therefore remove hydrogen from Earth, but almost no oxygen ({numref}`fig:w4-jeans`).
Escape through the heat of the gas is called **thermal escape**, and its slow form, particle by particle, is **Jeans escape**.

```{figure} ../figures/week4/jeans_parameter.avif
:name: fig:w4-jeans
:alt: Line plot in which the Jeans parameter falls with temperature, with hydrogen lowest at 7 for 1000 kelvin, helium at 28 and oxygen highest at 112.
:width: 75%
:align: center

Jeans parameter at the exobase of Earth against the temperature there, for hydrogen, helium and oxygen atoms. The vertical axis is logarithmic. The points mark 1000 K. The height of the exobase is kept at 500 km. The shading shows where a gas is lost easily, without a sharp limit. Calculated with Eq. {eq}`eq:w4-jeans`. Course-original figure ({script}`week4/jeans_parameter`).
```

### A narrow path limits the loss

A higher temperature at the exobase makes it easier for hydrogen to escape.
However, on Earth this temperature does not determine the rate, because the hydrogen at the exobase comes from far below and arrives only slowly ({numref}`fig:w4-hydrogen-path`).
Most hydrogen near the ground is bound in water.
Where moist air rises in the tropics, it reaches a layer so cold that most of its vapour freezes and falls back.
Only a little water passes this cold layer, together with methane, and higher up sunlight splits both molecules.
Up to a height of about 100 km, winds and turbulence mix the hydrogen from these molecules with the other gases {cite:p}`Hunten1973`.
Above this height the hydrogen has to move up through the heavier gas by **diffusion**, the slow spreading of particles through many collisions.

```{figure} ../figures/week4/hydrogen_path.avif
:name: fig:w4-hydrogen-path
:alt: Sketch of the layers of the air. A wide column of water vapour narrows sharply at a cold layer, while a thin column of methane passes it. Higher up light splits both, and their hydrogen rises slowly from about 100 km and leaves to space.
:width: 100%
:align: center

Path of hydrogen from the ground of Earth to space. The cold layer and the slow diffusion above about 100 km are the narrow parts of the path, and they set the rate of the loss. The dashed line is the exobase. Schematic, heights not to scale. Course-original figure ({script}`week4/hydrogen_path`).
```

As long as the exobase is hot enough, this supply from below limits the loss of hydrogen from Earth {cite:p}`Hunten1973`.
Such a loss is called **diffusion-limited**.
It resembles a bath with a small tap and a large drain: the water leaves as fast as it comes in, whatever the size of the drain.
For the water and methane that pass the cold layer today, this limit corresponds to a loss of about 3 kg of hydrogen per second {cite:p}`CatlingKasting2017`.
Part of the gas leaves Earth in the form of **ions**, which are particles with an electric charge.
One study adds up the losses of neutral atoms and of ions, and finds about 0.8 kg of oxygen and 0.6 kg of hydrogen per second today {cite:p}`Gunell2018`.
The estimates for hydrogen therefore differ by a factor of about 5.

## A wind from a hot planet

### From single particles to a flow

When the gas becomes hotter or the gravity weaker, the Jeans parameter falls and more particles are fast enough to leave.
At a value of about 2, the picture of single particles breaks down, because the thermal energy is then enough to lift the whole gas.
The energy alone gives 1.5 for a gas of atoms and 2.5 for a gas of molecules with two atoms {cite:p}`Watson1981`, and simulations of atoms show the change between 2 and 3.
Below this limit the gas flows outward together, slowly at first and then faster, until at some distance from the planet it becomes faster than sound ({numref}`fig:w4-wind`).
This flow is called **hydrodynamic escape**, because the gas moves like a fluid.
Such a wind also leaves the Sun, where it is called the **solar wind**.

The Jeans parameter at one height does not always reveal a wind.
In a model of the hot Jupiter HD 209458 b ({ref}`week 1 <week1>`), the gas at 2 planet radii is at about 7000 K, so that a hydrogen atom has a Jeans parameter of about 8 there {cite:p}`MurrayClay2009`.
The exobase of Earth has nearly the same value, but collisions become rare there, so only the fast tail escapes.
At this height of HD 209458 b, by contrast, the gas still collides.
The light of the star heats this gas on its way up, so its pressure pushes it outward.
The light also splits most of the atoms into ions and electrons, which nearly halves the mean mass of a particle, so the planet holds the gas even more weakly.
In models of hot Jupiters the gas becomes faster than sound at 2 to 4 planet radii, and the exobase lies well outside this point.
The gas of HD 209458 b therefore leaves as a wind, although its Jeans parameter is larger than 2.

```{admonition} Example in numbers
:class: note
Hydrogen atoms at 2 planet radii around HD 209458 b, about 7000 K {cite:p}`MurrayClay2009`.
The escape velocity there is 31 km/s, and the most probable speed is 11 km/s, so $\lambda = (31/11)^2 \approx 8$.
The data of the Galileo probe lead to about 900 K in the upper atmosphere of Jupiter, and thus to a value of about 240 at its equatorial radius.
Jupiter therefore holds its hydrogen firmly.
```

```{figure} ../figures/week4/particles_to_wind.avif
:name: fig:w4-wind
:alt: Two sketches of a planet, one with three single particles that leave from the exobase, the other with gas that streams away on all sides and becomes faster than sound.
:width: 100%
:align: center

Two ways to lose an atmosphere. Left: above the exobase, a few fast particles leave one by one. Right: the whole upper gas flows outward and becomes faster than sound at the dashed line. The exobase of the wind lies farther out and is not shown. Schematic, not to scale. Course-original figure ({script}`week4/particles_to_wind`).
```

A wind requires a permanent supply of energy, because each kilogram of gas has to be lifted out of the gravity of the planet.

### Young stars emit strong X-ray and UV light

The light that can drive a wind also heats the upper air of Earth: X-rays and ultraviolet light with a wavelength so short that it can ionise hydrogen.
Below, UV light means this short-wavelength ultraviolet, and XUV means X-rays and UV light together.
A loss of gas that is driven by this light is called **photoevaporation**.
Planets with very short orbits receive much of this light, and young planets receive even more.

A young star rotates fast, which makes it magnetically active, so that its hot outer gas shines in X-rays.
Over time the star rotates more slowly, and its X-rays fade.
{cite:t}`Tu2015` calculated this history for stars with the mass of the Sun and compared it with stars in clusters of known age ({numref}`fig:w4-tu`).
At the highest level, X-rays carry somewhat less than a thousandth of the light of the star.
The rotation at birth determines how long a star stays there: about 10 million years for a slow rotator, but about 300 million years for a fast one.
The calculated histories differ most between 20 and 500 million years and come together later.
Therefore, the present light of an old star does not tell us how strong its X-rays were in its youth.

<!-- Fig. 2 (right panel) of Tu et al. 2015 -->
```{figure} ../figures/week4/tu_2015_xray.avif
:name: fig:w4-tu
:alt: Line plot of X-ray light against age, in which three curves for slow, medium and fast rotation start together, lie far apart near 100 million years and meet again after more than a billion years.
:width: 75%
:align: center

Calculated X-ray light (lines) of a star with the mass of the Sun against its age, for a slow (red), a medium (green) and a fast (blue) rotation at the start. The right axis gives the UV light. The crosses are stars in clusters (triangles: upper limits), and the short bars are the low, middle and high values of each cluster. The arrows at 300 million years mean that these three values are upper limits. The two circles are the Sun at low and high activity. Reproduced from {cite:t}`Tu2015`.
```


### The energy limit

The simplest estimate of the loss uses only energy.
A planet with mass $M_{\rm p}$ and radius $R_{\rm p}$ catches XUV light on the area of a disk, $\pi R_{\rm p}^{2}$.
A fixed part of this energy, the **efficiency** $\varepsilon$, lifts gas out of the gravity of the planet.
The rest is lost, mostly as radiation.
To lift 1 kg from the planet to a place far away takes the energy $G M_{\rm p}/R_{\rm p}$.
The useful energy per second, divided by this energy per kilogram, is the **energy limit** {cite:p}`MurrayClay2009`:

```{math}
:label: eq:w4-energy
\dot{M} \simeq \varepsilon \, \frac{\pi F_{\rm XUV} R_{\rm p}^{3}}{G M_{\rm p}}
```

Here $\dot{M}$ is the mass that the planet loses per second, and $F_{\rm XUV}$ is the XUV light that arrives per second and square metre at the distance of the planet.
Very close to a star, the gravity of the star also pulls on the gas, which raises the loss of HD 209458 b by about half.
A large and light planet loses the most, because it catches much light and holds its gas weakly.
However, strong light does not guarantee such a loss.
In calculations for the early Earth and Venus, the slow supply by diffusion sets the rate even of a wind when the air contains less than a few percent of hydrogen {cite:p}`Watson1981`.

```{admonition} Example in numbers
:class: note
We assume a young star that emits 0.001 of the light of the Sun as X-ray and UV light for 100 million years.
This is a cautious value, because {cite:t}`Tu2015` calculate about 0.0025 for X-ray and UV light together, for a star with fast rotation at this age.
The planets orbit at 0.1 au.
This light is spread over a sphere around the star, so $F_{\rm XUV} = 0.001\,L_\odot/(4\pi a^2) = 136$ W/m² with the light of the Sun $L_\odot = 3.83\times10^{26}$ W.
The efficiency is 0.1.
The radius stays fixed, although a planet that loses its envelope shrinks and then loses less.
The sub-Neptune with 5 Earth masses and 2.5 Earth radii loses $8.7\times10^{7}$ kg per second, or 0.9 percent of its mass in 100 million years.
The hot Jupiter HD 209458 b, with 0.73 Jupiter masses and 1.39 Jupiter radii ([NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/)), loses $4.5\times10^{8}$ kg per second in the same light.
This is only 0.1 percent of its mass.
```

A loss of 0.9 percent sounds small, but for a sub-Neptune it can be almost all of its hydrogen ({numref}`fig:w4-mass-lost`).
Hydrogen is so light that an envelope with about 1 percent of the mass of the core doubles the radius of the planet {cite:p}`Owen2019`.
If a planet of 2.5 Earth radii loses this gas, only a bare core of rock remains.
A hot Jupiter consists mostly of hydrogen and hardly notices the loss.
The model of {cite:t}`MurrayClay2009` for such planets predicts a total loss below 1 percent of their mass, even over billions of years.

```{figure} ../figures/week4/mass_lost.avif
:name: fig:w4-mass-lost
:alt: Bar chart in which the sub-Neptune loses 0.9 percent of its mass, just below a dashed line at 1 percent, and the hot Jupiter loses only 0.1 percent.
:width: 72%
:align: center

Part of its mass that a planet loses in 100 million years, from Eq. {eq}`eq:w4-energy` with an efficiency of 0.1 and the same light for both planets. The dashed line at 1 percent is a typical assumed hydrogen envelope of the sub-Neptune. Course-original figure ({script}`week4/mass_lost`).
```

However, the energy limit is only an estimate, because the efficiency is uncertain.
In calculations, about 0.1 is typical for small planets {cite:p}`Owen2019`.
Observations of seven giant planets, translated with a model of the wind, lead to a mean of about 0.4 for five of them, which have 0.06 to 0.5 Jupiter masses {cite:p}`Vissapragada2022`.
The other two, which have a much weaker wind than expected, were left out.
For heavy and compact giant planets, models give far lower values, even below 0.001, because the hot gas radiates almost all the energy away before it can escape.
The energy limit also overestimates the growth of the loss in strong light, because the hot gas then radiates more and more of the energy {cite:p}`MurrayClay2009`.
The light in our example is so strong that this happens at a hot Jupiter, which makes the value for HD 209458 b especially uncertain.
For HD 209458 b in the same light, a full wind model corresponds to an efficiency of about 0.2 in our formula, so our example with 0.1 gives about half of its loss {cite:p}`MurrayClay2009`.

### A wind can sort atoms

Young rocky planets may also have had a wind of hydrogen.
A strong hydrogen wind drags other atoms along, but light atoms follow more easily than heavy ones.
This effect was calculated for the noble gases, which hardly react with other atoms and therefore retain a memory of the past ({numref}`fig:w4-neon`) {cite:p}`Zahnle1990`.
The neon in the air of Earth is heavier than some neon from the mantle, and an early escape of hydrogen is one possible reason.

```{figure} ../figures/week4/wind_separates_atoms.avif
:name: fig:w4-neon
:alt: Sketch in which a hydrogen wind carries light neon atoms far up and heavy ones only a little, so that heavy atoms make up a larger part of the neon that stays.
:width: 100%
:align: center

How a hydrogen wind separates neon atoms. The wind carries light atoms (small, blue) away more easily than heavy ones (large, orange), so the neon that stays is heavier on average. Schematic, after the calculation of {cite:t}`Zahnle1990`. Course-original figure ({script}`week4/wind_separates_atoms`).
```

## How we see escaping gas

### A deep transit at one wavelength

Escaping gas is thin, but it can fill a very large volume.
In visible light such a cloud is transparent, whereas at the wavelength of a strong line of the gas it absorbs light, so the transit becomes deeper there.
For hydrogen the best line is the **Lyman-alpha line** in the ultraviolet, at 122 nm.
Ultraviolet light does not pass through the air of Earth, so the observations need a telescope in space.
The line led to the first detection of hydrogen that escapes from an exoplanet, HD 209458 b {cite:p}`VidalMadjar2003`.

A very clear case is **GJ 436 b**, a planet with about the mass of Neptune around a small star ({numref}`fig:w4-ehrenreich`).
In visible light it blocks 0.69 percent of the light of its star, but in the part of the hydrogen line that comes from gas moving toward us it blocks about 56 percent {cite:p}`Ehrenreich2015`.
During a transit the planet is between its star and us, so gas that moves away from the star comes toward us.
The ultraviolet transit starts about 2 hours before the visible one and ends more than 3 hours after it.
The planet therefore drags a cloud shaped like a comet with a tail.

<!-- Fig. 2 of Ehrenreich et al. 2015 -->
```{figure} ../figures/week4/ehrenreich_2015_lyman_alpha.avif
:name: fig:w4-ehrenreich
:alt: Two plots of starlight against time, the upper one falling to less than half around the transit and recovering slowly, the lower one staying almost flat.
:width: 60%
:align: center

Brightness of the star GJ 436 in the hydrogen line against the time from the middle of the transit. Panel a: the blue side of the line, where gas moves toward us. Panel b: the red side, without a clear transit. Dotted lines: start and end of the visible transit. Thin black line: depth of the visible transit. Green curve: model of the cloud. The symbols are four visits, and the time axis is interrupted before the last points, about 30 hours after a transit. Reproduced from {cite:t}`Ehrenreich2015`.
```

However, a large cloud does not mean that the planet will soon lose its atmosphere.
GJ 436 b loses an estimated $10^{5}$ to $10^{6}$ kg of gas per second {cite:p}`Ehrenreich2015`.
A value in the middle of this range needs only about 1 percent of the energy in X-ray and UV light that reaches the planet.
It removes only about 0.1 percent of the atmosphere per billion years, if the atmosphere has a tenth of the planet's mass.

### Helium: a second window

The hydrogen line has one large disadvantage: hydrogen between the stars and in the air around Earth hides the centre of the line ({numref}`fig:w4-why-helium`).
Most of the escaping gas leaves the planet at about 10 km/s and would absorb exactly there, so we see only the fast gas.
This gas moves at about 100 km/s, probably because the light and the wind of the star push the escaped atoms {cite:p}`Owen2019`.

Helium avoids this problem.
Its line at 1083 nm, in the near infrared, is hardly blocked between the stars and passes through the air of Earth, so that telescopes on the ground can observe it.
However, only helium atoms in a state with extra energy absorb this line.
UV light of very short wavelength leads to such atoms, whereas UV light of longer wavelength destroys them, so the type of the star also decides how strong the signal is.
A weak signal therefore does not always mean that little gas escapes.
In the centre of the line, the predicted extra absorption is about 8 percent for a planet like GJ 436 b and about 2 percent for one like HD 209458 b {cite:p}`Oklopcic2018`.
Later observations found less: about 0.9 percent at HD 209458 b, and nothing above about 0.4 percent at GJ 436 b {cite:p}`OrellMiquel2024`.

```{figure} ../figures/week4/why_helium.avif
:name: fig:w4-why-helium
:alt: Two sketches of lines, a hydrogen line whose centre is hidden by a grey band and whose signal lies on one side, and a helium line that shows its full dip.
:width: 100%
:align: center

Two lines that show escaping gas. The blue and orange areas are the light that this gas blocks during a transit. Left: the hydrogen line, with the part that other gas hides (grey band) and the light of the star without the hiding gas (dashed). Right: the helium line, which stays visible in full. Schematic, the depths are not to scale. Course-original figure ({script}`week4/why_helium`).
```

The space telescope JWST followed the helium of the very hot Jupiter **WASP-121 b** without a break over more than one orbit ({numref}`fig:w4-allart`) {cite:p}`Allart2025`.
Helium absorbs light during nearly 60 percent of the orbit, in one tail behind the planet and one ahead of it, which are probably shaped by the gravity of the star.
A simplified model matches most of the curve, but no model that calculates the outflow from physical laws reproduces it yet.

<!-- Fig. 2 of Allart et al. 2025 -->
```{figure} ../figures/week4/allart_2025_helium.avif
:name: fig:w4-allart
:alt: Plot of helium absorption over about 36 hours, with a deep dip during the transit and a shallow one that begins more than five hours earlier and ends about eleven hours after it.
:width: 85%
:align: center

Absorption by helium around WASP-121 b against the time from the middle of the transit, in parts per million of the starlight. Absorption increases downward. Black points: the helium line. Blue and red points: the wavelengths next to it, which also catch a part of the signal. Dashed curves: a simple model. Green bands: noise. The bars mark the signal before, during and after the transit (bottom), and the transit and the eclipses (top). Reproduced from {cite:t}`Allart2025`.
```

### What the signal does not tell us

A transit measures absorption, so a model is required to translate it into a loss of mass.
This model has to describe how hot the gas is, how fast it flows, how much of it the star ionises, and how the wind of the star pushes it.
Different combinations of these properties can produce the same absorption.
For GJ 436 b, models with different rates of loss and ionisation fit the data equally well.
The estimate of its loss therefore covers a factor of 10.

Young stars emit more X-ray and UV light, so young planets are expected to show more escape.
However, observations of 70 planets in the helium line or in H-alpha, a hydrogen line in visible light, show no such trend ({numref}`fig:w4-orell`).
Planets with ages of 0.1 to 1 billion years do not have more detections than older planets {cite:p}`OrellMiquel2024`.
The sample contains very few planets younger than 100 million years, which is the time when the loss is expected to be strongest.
Whether young planets lose gas faster therefore remains untested at this age.

<!-- Fig. 9 of Orell-Miquel et al. 2024 (arXiv version) -->
```{figure} ../figures/week4/orell_miquel_2024_ages.avif
:name: fig:w4-orell
:alt: Scatter plot of planet radius against stellar age, in which planets with and without a detection are mixed at ages above 100 million years, with the number of both in a panel on top.
:width: 80%
:align: center

Search for escaping gas at planets of different age. Lower panel: radius of the planet against the age of the star, with detections (blue circles), no detection (red crosses) and unclear cases (orange triangles). The grey points are other known planets. Upper panel: number of planets with (blue) and without (red) a detection at each age. Reproduced from {cite:t}`OrellMiquel2024`.
```

## Loss through particles from the star: how Mars lost its air

So far, the heat of the gas and the light of the star have driven the loss, but a star also emits particles.
The solar wind is a stream of charged particles with a magnetic field, and when it meets the upper atmosphere of a planet, it can carry ions away.
Mars is the best place to observe this, because it has no global magnetic field that keeps the solar wind at a distance, and because a spacecraft studies its upper air on site.

Mars loses gas in several ways at once ({numref}`fig:w4-mars`).
Hydrogen escapes because it is light, as on Earth, whereas oxygen is too heavy for this.
However, UV light starts chemical reactions in the upper air, some of which provide an oxygen atom with enough speed to leave.
Finally, the solar wind takes ions.

The spacecraft MAVEN observed Mars for a full Martian year.
It counts the ions that escape, whereas the loss of hydrogen and of fast oxygen atoms is calculated from the gas and the ions that it finds in the upper air.
In total, Mars loses about 2 to 3 kg of hydrogen and oxygen per second today {cite:p}`Jakosky2018`.
Of this, about 1.5 kg/s are oxygen.
Chemical reactions cause most of this loss, about 1.3 kg/s, while the ions carry away only about 0.13 kg/s.
At this rate, and if the oxygen came from carbon dioxide, Mars would have lost only about 0.08 bar of this gas in 4.2 billion years.
This cannot explain the loss of a thick atmosphere, which early Mars probably had, because much liquid water existed at its surface.
However, the young Sun emitted more UV light and a stronger wind.
A recent model describes how the loss depends on these conditions.
With it, the loss of today can be extrapolated into the past, and this leads to about 0.8 bar of carbon dioxide for the time from 4.2 to 3.5 billion years ago.
In this model the ions, which matter little today, cause about two thirds of the loss.
An older model, in which ions that fall back knock far more atoms out of the air, leads to almost 8 bar, so the amount is uncertain by a factor of 10.
The value of 0.8 bar is probably a lower limit, and even this is more than 100 times the 0.006 bar of Mars today.
The noble gas argon supports a large loss: the share of its heavy form shows that nearly 70 percent of the argon escaped, probably knocked out by ions {cite:p}`Jakosky2018`.

```{figure} ../figures/week4/mars_loss.avif
:name: fig:w4-mars
:alt: Sketch of Mars losing hydrogen, fast oxygen and ions, beside a bar chart with 0.006 bar of air today and losses of 0.8 bar and 7.7 bar in two models.
:width: 100%
:align: center

How Mars loses its air. Left: three ways in which gas leaves the planet today (schematic). Right: pressure of the air today, from the [NASA Mars Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/marsfact.html), and the loss of carbon dioxide from 4.2 to 3.5 billion years ago, extrapolated from the present with a recent and an older model {cite:p}`Jakosky2018`. Course-original figure ({script}`week4/mars_loss`).
```

A common explanation says that Earth retained its air because its magnetic field protects it, but this protection is disputed.
The field keeps the solar wind away from most of the atmosphere, but ions can leave along the field lines near the poles.
Earth, Venus and Mars lose similar amounts today, between about 0.5 and 4 kg per second, although only Earth has a strong global field {cite:p}`CatlingKasting2017,Gunell2018,Jakosky2018`.
In one model, a planet with a field loses even more gas than a planet without one over a wide range of field strengths ({numref}`fig:w4-gunell`) {cite:p}`Gunell2018`.
For a very strong field like that of Jupiter, the loss falls back to about the value without a field.
For exoplanets, a magnetic field is therefore not a simple sign that an atmosphere survives.

<!-- Fig. 2 of Gunell et al. 2018 -->
```{figure} ../figures/week4/gunell_2018_magnetic.avif
:name: fig:w4-gunell
:alt: Line plots in which the calculated loss of gas jumps to peaks at some magnetic field strengths, and falls below the value without a field when the field is very strong.
:width: 65%
:align: center

Calculated loss of gas from planets like Venus, Earth and Mars against the strength of their magnetic field (the magnetic moment). Panel a: total loss. Panel b: neutral atoms only. The arrows mark Earth (E), Jupiter (J), and the range of Venus and Mars (V, M). For Mars, the solid and the dotted line are a high and a low estimate. Reproduced from {cite:t}`Gunell2018`.
```

## What escape explains, and what it does not

### The radius valley

Escape provides a natural explanation of the radius valley, the small number of planets between about 1.5 and 2 Earth radii ({ref}`week 3 <week3>`).
Assume that most small planets are born with a rocky core and a thin hydrogen envelope.
Planets in strong starlight or with a small core lose the whole envelope, so that a bare core remains.
Other planets retain about a percent of hydrogen, which is enough to double their radius.
Almost nothing remains in between.
A very thin envelope hardly changes the size of the planet, so the planet loses gas at the same rate while less and less is left, and the rest disappears quickly.
A thicker envelope also loses mass fast, because it swells the planet, which then catches so much more light that the extra gas does not last longer.
Hence, an envelope of about 1 percent survives longer than a thinner or a somewhat thicker one {cite:p}`Owen2019`.

In a different explanation, the larger planets were born with much water, and escape plays a smaller role ({ref}`week 3 <week3>`).
A survey of stars below 0.4 solar masses finds no valley there, and its authors see this as support for planets with much water {cite:p}`Gillis2026`.

{cite:t}`Rogers2021` calculated a population of planets that lose gas by photoevaporation, and compared it with planets that the Kepler telescope found ({numref}`fig:w4-rogers`).
The valley of the model has the correct place and a similar slope.
This agreement does not prove that escape made the valley, because a mixture of rocky and water-rich planets can produce a valley too ({ref}`week 3 <week3>`).

<!-- Fig. 1 (top row, left panel) of Rogers et al. 2021 -->
```{figure} ../figures/week4/rogers_2021_valley.avif
:name: fig:w4-rogers
:alt: Contour map of planet radius against starlight with two dark areas near 1.3 and 2.4 Earth radii and a lighter band between them, and black model points concentrated in the same two areas.
:width: 60%
:align: center

A model of photoevaporation and the radius valley. Horizontal axis: starlight that a planet receives, in units of Earth, with strong light on the left. Vertical axis: radius of the planet. The green is darker where more planets are observed. The black points are model planets that lost gas through X-ray and UV light. Reproduced from {cite:t}`Rogers2021`.
```

### The Neptune desert

A second gap lies at very short periods, where planets with a mass like Neptune and a period below 2 to 4 days are almost missing ({numref}`fig:w4-desert`).
This is not a detection bias, because our surveys find many such planets with longer periods, which are harder to detect.
This gap is the **Neptune desert** {cite:p}`Mazeh2016`: smaller planets exist below its lower border, and hot Jupiters exist above its upper border.

Escape is a plausible reason for the lower border, because so close to the star a small planet loses its hydrogen envelope and becomes a bare core {cite:p}`Owen2019`.
For the upper border this explanation fails.
A search for helium at seven planets with much gas, six of them near this border, found clear signals at three planets and weak signals at two {cite:p}`Vissapragada2022`.
The loss that follows from these signals is small: even with the mean efficiency of 0.4 during their whole life, planets at this border have lost less than 10 percent of their mass.
Such a slow loss cannot have carved the upper border.
Therefore, this border probably comes from the way in which giant planets form and move toward their star.

```{figure} ../figures/week4/neptune_desert.avif
:name: fig:w4-desert
:alt: Scatter plot of planet mass against orbital period with a nearly empty wedge at periods below a few days, between heavy hot Jupiters above it and light planets below it.
:width: 80%
:align: center

Mass of the known planets with a measured mass or minimum mass against their orbital period. The lines are the borders of the Neptune desert from {cite:t}`Mazeh2016`, the upper one sharp and the lower one blurred. The shading ends at 5 days, where planets are frequent again. The comment on the upper border follows {cite:t}`Vissapragada2022`. Values from the [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/), 24 December 2026. Course-original figure ({script}`week4/neptune_desert`).
```

### The cosmic shoreline

Which rocky planets have an atmosphere at all?
To answer this for the solar system, {cite:t}`Zahnle2017` plotted the starlight that each world receives against its escape velocity ({numref}`fig:w4-shoreline`).
Worlds with strong gravity and weak light have an atmosphere, whereas worlds with weak gravity and strong light have none.
A single line divides them in the solar system, and the hot giant exoplanets lie close to its extension.
The authors drew this line by eye and call it the **cosmic shoreline**.
Along the line, the starlight grows with the fourth power of the escape velocity.
The energy limit predicts a different slope if the border marks the planets that lose a fixed part of their mass.
Nevertheless, the pattern suggests that escape decides which planets retain their air.

<!-- Fig. 1 of Zahnle and Catling 2017 -->
```{figure} ../figures/week4/zahnle_2017_shoreline.avif
:name: fig:w4-shoreline
:alt: Scatter plot of starlight against escape velocity, in which a rising diagonal line leaves the small airless bodies on its upper left and the planets with air on its lower right.
:width: 90%
:align: center

The cosmic shoreline (turquoise line). Filled symbols in the solar system are worlds with an atmosphere, open symbols are worlds without one, and half-filled squares are unclear cases. The small coloured symbols are exoplanets, from the largest (blue) to the smallest (red). The other curves are models of escape and the limit above which oceans evaporate completely. TRAPPIST-1 f and Proxima b are drawn for three ages of their stars. Names such as 138b mean Kepler-138 b. Reproduced from {cite:t}`Zahnle2017`.
```

Whether rocky planets around other stars follow the same line is an open question.
A planet can also lack air because it received little gas when it formed, although the pattern in the solar system looks as if escape were the main reason {cite:p}`Zahnle2017`.
An M dwarf ({ref}`week 1 <week1>`) emits a larger part of its light as X-ray and UV light, and it does so for a longer time.
Thus, two planets with the same starlight today can have very different histories.
In a newer model, which was fitted to the solar system and to exoplanets together, a probability that also depends on the luminosity of the star replaces the line ({numref}`fig:w4-shoreline-3d`) {cite:p}`BertaThompson2026`.
Around a star that is ten times fainter, a planet with the same escape velocity has to receive about 15 times less light to retain its air.
The fitted border is broad: between a chance of 95 percent and a chance of 5 percent for an atmosphere, the starlight changes by a factor of about 29.
In this fit, exoplanets clearly larger than 2.2 Earth radii count as worlds with an atmosphere, because rock alone cannot explain their low density.
Many of them probably hold hydrogen, whereas a rocky planet would hold heavier gases, so one border may not describe both.
The joint fit leads to a steeper line, with a power of about 5.9 instead of 4, although the solar system alone and the exoplanets alone each still agree with 4.

<!-- Fig. 2 (top row) of Berta-Thompson et al. 2026 -->
```{figure} ../figures/week4/berta_thompson_2026_shoreline.avif
:name: fig:w4-shoreline-3d
:alt: Four maps of starlight against escape velocity with a blurred diagonal border between brown for no air and blue for air, which moves to weaker light from the first map to the last.
:width: 100%
:align: center

Probability that a planet has an atmosphere, from near 0 (brown) to near 1 (blue). From panel a (stars like the Sun) to panel d (very small M dwarfs) the star becomes fainter. The dashed lines mark a chance of 5, 50 and 95 percent. Dark blue symbols are worlds with an atmosphere or much frozen gas at the surface, brown symbols are worlds without them, and grey symbols are unknown. Planets above the upper horizontal line are hot enough for a magma ocean, a deep layer of molten rock ({ref}`week 5 <week5>`), and were not used for the fit. Reproduced from {cite:t}`BertaThompson2026`.
```

Few rocky exoplanets have been tested.
The tests and their results follow in {ref}`week 7 <week7>`.

## How sure are we?

```{table} Four claims of this week with their evidence.
:name: tab:w4-evidence

| Claim | What was measured | What was assumed | How sure |
|---|---|---|---|
| Some planets close to their stars lose gas to space today {cite:p}`Ehrenreich2015,Allart2025`. | A transit in a line of hydrogen that is much deeper than in visible light (GJ 436 b: about 56 percent against 0.69 percent), and an extra absorption by helium of about 0.3 percent during the transit and below 0.1 percent for hours before and after it, together nearly 60 percent of the orbit (WASP-121 b). | The rate needs a model of the wind, of the light that ionises the gas and of the wind of the star. | **High for the escape, low to medium for the rates.** Two gases and different telescopes show gas far from the planets. The estimate for GJ 436 b covers a factor of 10, and no model that calculates the outflow from physical laws reproduces the data of WASP-121 b. |
| Loss of hydrogen made the radius valley {cite:p}`Owen2019,Rogers2021,Gillis2026`. | Radii and periods of planets from transit surveys, with few planets between about 1.5 and 2 Earth radii. | Most small planets formed with a rocky core and a thin hydrogen envelope, and the light of the star removed it. The masses of most of them are not used directly. | **Low to medium.** A model of photoevaporation fits the valley, but a fit does not prove the cause. Planets that are born with much water are another possible explanation. |
| Mars lost much of an early thick atmosphere to space {cite:p}`Jakosky2018`. | The escaping ions and the gas in the upper air of Mars, during one Martian year (MAVEN). | Most of the present loss of 2 to 3 kg/s is calculated from these data. We know how the loss depends on sunlight and solar wind, and how both changed since 4.2 billion years ago. The lost oxygen came from carbon dioxide. | **Medium.** The present rate held constant gives only about 0.08 bar, so the value of 0.8 bar depends on the stronger loss in the past. An older model leads to almost 8 bar, so the amount is uncertain by a factor of 10. |
| A cosmic shoreline separates rocky exoplanets with and without atmospheres {cite:p}`Zahnle2017,BertaThompson2026`. | Escape velocity and received starlight of planets, and the presence or absence of an atmosphere in the solar system and for a few rocky exoplanets. | One border holds for all planets and stars, and the light of today tells us enough about the X-ray and UV light of the past. Hundreds of exoplanets above 2.2 Earth radii count as worlds with an atmosphere because of their low density. | **Low.** The pattern is clear in the solar system, but few rocky exoplanets have been tested, the amount of gas at the start is unknown, and the slope is uncertain. |
```

## Where beginners get lost

- **The average speed does not decide.** The average hydrogen atom at the exobase of Earth is much slower than the escape velocity, and hydrogen still escapes. Only the fast tail leaves, but collisions fill it again and again, so a slow loss can matter over billions of years.
- **The equilibrium temperature does not belong in the Jeans parameter.** The temperature at the exobase counts, and X-ray and UV light can make it much higher. For Earth it is about 1000 K, whereas the equilibrium temperature is about 255 K.
- **The energy limit is not an exact law.** It is an estimate with an uncertain efficiency. Our example assumes 0.1, one study of giant planets finds a mean of about 0.4, and the mean loss of GJ 436 b needs only about 0.01 {cite:p}`Vissapragada2022,Ehrenreich2015`.
- **Do not assume that Mars lost its air only because it has no magnetic field.** This common explanation is disputed, because Earth, Venus and Mars lose similar amounts today, and a field can also open new paths for ions {cite:p}`CatlingKasting2017,Gunell2018,Jakosky2018`.

## Open questions

- **How much of the absorbed X-ray and UV light lifts gas into space, and is this efficiency the same for small and giant planets?** Start with {cite:t}`MurrayClay2009`, {cite:t}`Owen2019` and {cite:t}`Vissapragada2022`.
- **Is there one cosmic shoreline for all stars, and on which side are the rocky planets of small stars?** Start with {cite:t}`Zahnle2017` and {cite:t}`BertaThompson2026`.
- **Why do we not detect escaping gas more often at planets with ages of 0.1 to 1 billion years than at older ones, although their stars emit more X-ray and UV light?** Start with {cite:t}`OrellMiquel2024`, {cite:t}`Tu2015` and {cite:t}`Allart2025`.

```{admonition} Links to the other weeks
:class: seealso
- {ref}`Week 1 <week1>` introduced the transit depth, the equilibrium temperature, hot Jupiters, sub-Neptunes and M dwarfs. A cloud of escaping gas is a very deep transit at one wavelength.
- {ref}`Week 2 <week2>` explained the scale height, the temperature profile and the transmission spectrum.
- {ref}`Week 3 <week3>` showed the disk, the growth of planets and the radius valley. This week gives one explanation of the valley, and an origin with much water is the other one.
- {ref}`Week 5 <week5>` asks how molten planets cool, and the escape of hydrogen explains there how Venus could lose its water.
- {ref}`Week 7 <week7>` searches for air on rocky planets. The cosmic shoreline is the background of this search.
- {ref}`Week 8 <week8>` returns to the loss of hydrogen from water. It can leave oxygen behind, and this can imitate a sign of life.
```

## References

```{bibliography}
:filter: docname in docnames
```

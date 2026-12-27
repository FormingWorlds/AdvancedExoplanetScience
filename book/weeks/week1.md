---
myst:
  html_meta:
    description: "Which planets we know around other stars, how they were found, and how our methods select them. Lecture notes for MSc students without earlier knowledge of exoplanets."
---

(week1)=

# Week 1: Introduction and brief history of exoplanets

How the first exoplanets were found, which questions the field asks today, and how this course works.

## Sessions

| Session | Date | Time | Room | Led by |
|---|---|---|---|---|
| Lecture | Tue 9 Feb | 13:00 to 15:00 | 5419.0257 | Tim Lichtenberg |
| Tutorial | Thu 11 Feb | 11:00 to 13:00 | 5419.0257 | Ioannis Panagiotou |
| Discussion | Fri 12 Feb | 11:00 to 13:00 | 5419.0257 | Emeline Decocq, Saphira Brandenberger |

In the first lecture you choose the paper for your {doc}`talk <../talks>`. In the tutorial you learn how to search the literature and how to write a {doc}`response paper <../response_papers>`.
For the first response paper you choose one of {ref}`three papers <first-papers>` about the first discoveries of exoplanets.

## Materials

| Material | Link |
|---|---|
| Lecture slides | [Slides of week 1 (PDF)](../_static/slides/week1.pdf) |
| Form for the response papers | {download}`Response paper form (Word file) <../_static/documents/response_paper_form.docx>` |
| Papers for the first response paper | {ref}`Three papers to choose from <first-papers>` |

```{admonition} Learning goals
:class: tip
After this week you can

- describe a planet with its mass, radius, density and equilibrium temperature, and compare it with the planets of the solar system,
- explain how the radial velocity method and the transit method find a planet, and what each of them really measures,
- name the main classes of known planets, and say which planets our surveys miss,
- read a discovery paper and separate what was measured from what was assumed.
```

You do not need an earlier course on exoplanets for this chapter.
It uses only stars and their spectra, the laws of Kepler, the radiation of a black body and simple statistics.
An **exoplanet** is a planet that orbits a star other than the Sun, and all other terms are explained where they first appear.
The page {doc}`Words of the course <../glossary>` lists the terms of all weeks.

## The question of the course: how unique is Earth?

People have asked for more than two thousand years whether other worlds like ours exist, but only since the 1990s have there been measurements that can answer the question.
On 24 December 2026 the NASA Exoplanet Archive {cite:p}`Christiansen2025`, which lists the confirmed planets, contained 6488 of them, and most do not look like any planet of the solar system.
{numref}`fig:w1-earth-among-thousands` shows the planets with a known size and orbit, and Earth as one more point.
Earth stands almost alone, either because planets like Earth are rare, or because our methods rarely find them, or for both reasons.
A large part of this chapter is about telling these explanations apart.

```{figure} ../figures/week1/earth_among_thousands.avif
:name: fig:w1-earth-among-thousands
:alt: Scatter plot of planet radius against orbital period in which thousands of grey points fill the region of short periods, while Earth stands almost alone at the lower right.
:width: 70%
:align: center

Known planets with an orbital period and a radius (only values with an uncertainty, and without planets seen in direct images, whose radii come from models), and Earth. For a few planets that do not transit, the radius is estimated from the mass. Both axes are logarithmic. Values from the NASA Exoplanet Archive {cite:p}`Christiansen2025`, 24 December 2026. Course-original figure ({script}`week1/earth_among_thousands`).
```

Before we can say how unique Earth is, we have to say what "like Earth" means.
A planet can have the size of Earth, its mass, its temperature or its air, and these are four different statements that need four different methods ({numref}`fig:w1-four-meanings`).
The size of a small planet can be measured today.
Its mass can be measured if the star is small or the orbit is very short.
The heat of its day side can be measured if the planet is much hotter than Earth, most easily next to a very small star.
However, the composition of an atmosphere like that of Earth is still out of reach.
No confirmed planet has the size, the mass and the orbit of Earth and also a star like the Sun.
When a news article reports an "Earth-like planet", the first question is therefore: like Earth in what?

```{figure} ../figures/week1/four_meanings.avif
:name: fig:w1-four-meanings
:alt: Four panels for a planet with the size, the mass, the temperature or the air of Earth, marked as possible today, only for some planets, only for hot planets and not yet.
:width: 100%
:align: center

Four meanings of "like Earth", the method that tests each one, and how far this method is today for a planet of the size of Earth: possible (green), possible for some planets (yellow) or not yet possible (red). Blue is Earth, and orange is the planet that we compare with it. The yellow arrows are light of the star that passes through the air. Course-original figure ({script}`week1/four_meanings`).
```

Each week of the course answers one part of the question, from the search for planets to the signs of life, and each week builds on the one before ({numref}`fig:w1-course-path`).

```{figure} ../figures/week1/course_path.avif
:name: fig:w1-course-path
:alt: Flow chart of eight boxes, one for each week, linked by arrows from the question what is out there to the question where life can exist.
:width: 100%
:align: center

The questions of the eight weeks. The words at the arrows are terms that one week explains and the next week needs. Course-original figure ({script}`week1/course_path`).
```

The field is young and has grown quickly, as {numref}`fig:w1-planets-per-year` shows for each method.
In the first two decades most planets were found because they move their star a little.
The space telescope Kepler then made the transit method, which finds a planet when it passes in front of its star, the most successful one: about three of four known planets were found in this way.
All methods are explained below.

```{figure} ../figures/week1/planets_per_year.avif
:name: fig:w1-planets-per-year
:alt: Step lines of the number of known planets from 1992 to 2026, in which the total rises to 6488 and transits overtake radial velocities after the start of Kepler.
:width: 100%
:align: center

Number of known planets at the end of each year, for all methods together and for five of them. The first planets, in 1992, were found with another method, the timing of a pulsar. The vertical axis is logarithmic. The dashed lines mark the start of the space telescopes Kepler and TESS. Values from the NASA Exoplanet Archive {cite:p}`Christiansen2025`, 24 December 2026. Course-original figure ({script}`week1/planets_per_year`).
```

## Planets in numbers: the solar system as the ruler

Astronomers describe planets in units of Earth and Jupiter, because kilograms and kilometres give numbers that nobody can picture.
Distances are given in **astronomical units** (au), where 1 au is the mean distance between Earth and the Sun.
The Sun has a radius of 109 Earth radii ({numref}`fig:w1-sun-planets-scale`), so Earth covers less than one part in ten thousand of its disk, which is one reason why a second Earth is so hard to find.

```{figure} ../figures/week1/sun_planets_scale.avif
:name: fig:w1-sun-planets-scale
:alt: Drawing in which a part of the Sun fills the left side, Jupiter is a small ball, Neptune is smaller still, and Earth and Mars are tiny dots.
:width: 100%
:align: center

The Sun, Jupiter, Neptune, Earth and Mars at the same scale. The numbers are radii in units of the radius of Earth. Course-original figure ({script}`week1/sun_planets_scale`).
```

{numref}`tab:w1-solar-system` lists the values of the solar system that we use as a ruler for all other planets, and the rows for Earth, Neptune and Jupiter are worth learning by heart.

```{table} The planets of the solar system. The equilibrium temperature is explained below and calculated from the measured fraction of light that each planet reflects. The last column is the mean temperature of the surface, or for the four giant planets of the level with a pressure of 1 bar, about the air pressure at the surface of Earth. This level is warmer than the equilibrium temperature, partly because it lies below the level from which most of the heat escapes to space. Mercury has almost no air, so its surface has no single temperature: the side toward the Sun reaches 590 to 725 K, and the night side is far colder. Values from the [NASA Planetary Fact Sheets](https://nssdc.gsfc.nasa.gov/planetary/planetfact.html).
:name: tab:w1-solar-system

| Planet | Mass (Earth = 1) | Radius (Earth = 1) | Density (g/cm³) | Distance from the Sun (au) | Equilibrium temperature (K) | Measured temperature (K) |
|---|---|---|---|---|---|---|
| Mercury | 0.055 | 0.38 | 5.4 | 0.39 | 440 | no single value |
| Venus | 0.82 | 0.95 | 5.2 | 0.72 | 227 | 737 |
| Earth | 1 | 1 | 5.5 | 1 | 255 | 288 |
| Mars | 0.11 | 0.53 | 3.9 | 1.5 | 210 | 214 |
| Jupiter | 318 | 11.0 | 1.3 | 5.2 | 110 | 165 |
| Saturn | 95 | 9.1 | 0.7 | 9.5 | 81 | 134 |
| Uranus | 14.5 | 4.0 | 1.3 | 19 | 58 | 76 |
| Neptune | 17.1 | 3.9 | 1.6 | 30 | 47 | 72 |
```

### Density: the first hint of what a planet is made of

The **bulk density** of a planet is its mass divided by its volume.
It is the first hint of the material inside, and for an exoplanet often the only one.
The four inner planets are small and dense with 3.9 to 5.5 g/cm³, whereas the four outer planets are large and light with only 0.7 to 1.6 g/cm³ ({numref}`fig:w1-density-bars`).

```{figure} ../figures/week1/density_bars.avif
:name: fig:w1-density-bars
:alt: Bar chart in which Earth, Mercury, Venus and Mars are denser than rock, whereas the four giant planets are far less dense than rock, and Saturn is even lighter than water.
:width: 70%
:align: center

Bulk density of the eight planets. The dashed lines show liquid water, a common mineral of rock (MgSiO₃) and iron, all at low pressure. The values of the mineral and of iron are from {cite:t}`Seager2007`. Course-original figure ({script}`week1/density_bars`).
```

Three building materials are enough for a first sketch of every planet ({numref}`fig:w1-building-materials`).
The first is rock and metal, which make up almost all of Earth.
The second is water with other compounds of light elements, which planetary scientists call **ice**.
The word describes a material and not a state: the ice inside Neptune is hot, and much of it is a fluid.
When we discuss the formation of planets ({ref}`week 3 <week3>`), however, ice means frozen material.
The third is hydrogen and helium, which make up most of Jupiter and Saturn.

```{figure} ../figures/week1/building_materials.avif
:name: fig:w1-building-materials
:alt: Three round planets cut open, a small one of iron and rock, a larger one with a thick layer of water, and the largest with a thick shell of hydrogen and helium.
:width: 100%
:align: center

Three simple planets, cut open on their right side: a planet of rock and metal, a planet with much water, and a planet with thick hydrogen and helium. Real planets do not always have such sharp borders, as {ref}`week 5 <week5>` shows. Not to scale. Course-original figure ({script}`week1/building_materials`).
```

The density of a planet cannot be compared directly with the density of a stone in the laboratory, because the weight of the outer layers compresses the inside.
The same material is therefore denser in a more massive planet.
{numref}`fig:w1-seager-curves` shows this effect for cold planets of a single material, as calculated by {cite:t}`Seager2007`.
At the same mass, a planet of iron is smaller than a planet of rock, and a planet of water is larger.
All curves become flatter toward high mass, because more mass also means more pressure.
Hence, a fair comparison uses the curve at the mass of the planet.

<!-- Fig. 4 of Seager et al. 2007 -->
```{figure} ../figures/week1/seager_2007_curves.avif
:name: fig:w1-seager-curves
:alt: Line plot of radius against mass with curves that rise and then become flat, where hydrogen planets are far larger than planets of water, rock and iron, in this order.
:width: 75%
:align: center

Calculated radius of cold planets of different materials against their mass, both in units of Earth. From top to bottom: hydrogen, hydrogen with helium, water ice, rock (silicate) and iron, with layered planets in between. Triangles: planets of the solar system. Squares: exoplanets with a known mass and radius in 2007. Many of them lie above all curves, because hot giant planets are larger than cold ones. Reproduced from {cite:t}`Seager2007`.
```

### Temperature: a balance with an unknown

A planet receives light from its star and sends heat back into space ({numref}`fig:w1-energy-balance`).
It reflects a part of the light, and this fraction is the **albedo**.
The temperature at which the emitted heat equals the absorbed light is the **equilibrium temperature**, which depends on the star, on the distance and on the albedo.
For a planet that has the same temperature everywhere and no heat source of its own, it is

```{math}
:label: eq:w1-teq
T_{\rm eq} = T_\star \sqrt{\frac{R_\star}{2a}} \left(1-A\right)^{1/4}
```

Here $T_\star$ and $R_\star$ are the temperature and the radius of the star, $a$ is the distance of the planet and $A$ is its albedo.
One page collects the {doc}`equations of all weeks <../equations>` with the constants that they need.

```{admonition} Example in numbers
:class: note
The Sun has a temperature of 5772 K and a radius of 695,700 km.
A planet at a distance of 1 au (149.6 million km) that reflects 30 percent of the light has $T_{\rm eq} = 255$ K.
```

The equation does not include the **greenhouse effect**: many gases let the light of the star pass but absorb the heat from the ground, so the surface becomes warmer than the balance alone predicts.
It also does not include the heat from the inside of a planet, which matters for Jupiter, Saturn and Neptune.

```{figure} ../figures/week1/energy_balance.avif
:name: fig:w1-energy-balance
:alt: Diagram of a planet that receives parallel light from a star on one side, reflects a part of it, and sends out heat in all directions.
:width: 85%
:align: center

Energy balance of a planet with radius $R$. The planet absorbs light on the area of a disk and emits heat from its whole surface, which is four times larger. Course-original figure ({script}`week1/energy_balance`).
```

On Earth the greenhouse effect adds about 33 K.
On Venus it adds about 500 K ({numref}`fig:w1-temperatures`).
The clouds of Venus reflect 77 percent of the sunlight, and its equilibrium temperature of 227 K is therefore lower than that of Earth, although Venus is closer to the Sun.
Its surface, however, is at 737 K.
For most exoplanets we know neither the albedo nor the greenhouse effect.
A published equilibrium temperature is thus a calculated number that helps to compare planets, but it does not give the temperature of a surface.

```{figure} ../figures/week1/temperatures.avif
:name: fig:w1-temperatures
:alt: Plot of temperature against distance from the Sun in which the surface is about 500 kelvin above the equilibrium temperature on Venus, a little above it on Earth, and almost equal on Mars.
:width: 70%
:align: center

Equilibrium temperature and measured surface temperature of Venus, Earth and Mars. The dashed line is the equilibrium temperature of a planet that reflects 30 percent of the light. Course-original figure ({script}`week1/temperatures`).
```

## How to find a planet that we cannot see

In visible light, a star like the Sun is about ten billion times brighter than a planet like Earth next to it.
Almost all known planets were therefore found through their effect on the star, and more than nine of ten with one of the following two methods.

### Radial velocity: the star moves too

A planet does not move around a fixed star, because both bodies move around their common centre of mass ({numref}`fig:w1-star-moves`).
The star is much heavier, so its circle is much smaller, but it needs the same time for one orbit as the planet.
During one half of this time the star comes toward us, and during the other half it moves away.

```{figure} ../figures/week1/star_moves.avif
:name: fig:w1-star-moves
:alt: Four drawings of one orbit in which the star moves on a small circle and the planet on a large one, always on opposite sides of the common centre of mass.
:width: 100%
:align: center

A star and its planet at four times of one orbit, seen from above the orbit. We are far away, beyond the lower edge of the picture. The arrows show the motion of the star. The circle of the star is drawn far too large. Course-original figure ({script}`week1/star_moves`).
```

The motion shifts the lines in the spectrum of the star, to the blue when the star approaches and to the red when it moves away.
This is the **Doppler effect**, and the part of the velocity that points toward us or away from us is the **radial velocity**.
Repeated measurements give a curve, from which we read the period of the orbit and the amplitude of the velocity ({numref}`fig:w1-line-to-velocity`).
The shift is tiny.
Jupiter moves the Sun by 12.5 m/s, which changes a wavelength by only 4 parts in 100 million, far less than the width of a spectral line.
Astronomers reach this precision because they combine thousands of lines and compare them with a very stable reference.

```{figure} ../figures/week1/line_to_velocity.avif
:name: fig:w1-line-to-velocity
:alt: Two panels in which a spectral line shifts first to blue and later to red, while the velocity of the star follows a wave between minus and plus 12.5 metres per second.
:width: 100%
:align: center

Left: one line in the spectrum of the star at the four times of {numref}`fig:w1-star-moves`. The shift is drawn far too large, and the dashed line marks the wavelength without a motion. Right: the velocity of the star at the same times. A positive velocity points away from us. The numbers are those of the Sun and Jupiter. Course-original figure ({script}`week1/line_to_velocity`).
```

The amplitude $K$ of the velocity curve follows from the law of gravity {cite:p}`WrightGaudi2013`:

```{math}
:label: eq:w1-rv
K = \left(\frac{2\pi G}{P}\right)^{1/3} \frac{m_{\rm p}\sin i}{\left(M_\star+m_{\rm p}\right)^{2/3}} \frac{1}{\sqrt{1-e^{2}}}
```

Here $P$ is the orbital period, $m_{\rm p}$ the mass of the planet, $M_\star$ the mass of the star, $e$ the eccentricity of the orbit, which is 0 for a circle, $G$ the constant of gravity and $i$ the tilt of the orbit.
The tilt is 90° when we see the orbit from the side and 0° when we see it from above.

```{admonition} Example in numbers
:class: note
The example is a star with the mass of the Sun and an orbit that is seen from the side.
Jupiter with a period of 11.86 years gives $K = 12.5$ m/s.
Earth with a period of 1 year gives $K = 0.089$ m/s, or 9 cm/s.
A person walks about 15 times faster.
One measurement with the best instruments of today has an error of about 0.3 m/s {cite:p}`Luhn2023`, which is enough for Jupiter but more than three times the effect of Earth.
Hundreds of measurements reduce a random error below the effect of Earth, but the changes of the star itself are much harder to average out.
```

The formula predicts which planets are easy to find: heavy planets, planets with short periods, and planets of stars with a low mass.
The effect of Earth is about 140 times smaller than that of Jupiter, so it is almost a flat line on an axis that fits Jupiter ({numref}`fig:w1-earth-jupiter-velocity`).

```{figure} ../figures/week1/earth_jupiter_velocity.avif
:name: fig:w1-earth-jupiter-velocity
:alt: Two line plots in which Jupiter moves the Sun in a wave of 12.5 metres per second, while the wave of Earth is almost flat and only visible on an enlarged axis.
:width: 100%
:align: center

Velocity of the Sun caused by Jupiter alone and by Earth alone. Left: both effects during 12 years. Right: Earth during 3 years, with the velocity axis enlarged 100 times. The amplitudes follow Eq. {eq}`eq:w1-rv`, and the curves are drawn for circular orbits. Course-original figure ({script}`week1/earth_jupiter_velocity`).
```

The method has one basic limit: it measures the product $m_{\rm p}\sin i$ and not the mass itself, because the tilt of the orbit is unknown.
This product is called the **minimum mass**.
A planet seen from the side and a heavier body on a tilted orbit produce exactly the same curve ({numref}`fig:w1-minimum-mass`).
In most cases the difference is small.
The true mass is more than twice the minimum mass only when the tilt is below 30°, which holds for about 13 percent of all orbits with random directions.

```{figure} ../figures/week1/minimum_mass.avif
:name: fig:w1-minimum-mass
:alt: Three orbits seen from the side, at an angle and from above, with a planet, a heavier planet and a small star that all produce the same velocity curve.
:width: 100%
:align: center

Three orbits with different tilt that give the same velocity curve. The same minimum mass of 1 Jupiter mass can belong to a planet with 1 or 2 Jupiter masses, or in a rare case to a small star. Not to scale. Course-original figure ({script}`week1/minimum_mass`).
```

Some bodies, however, are so much heavier than their minimum mass that they are not planets.
A body above about 13 Jupiter masses is usually called a brown dwarf and not a planet, and above about 80 Jupiter masses it is a star, because it fuses hydrogen {cite:p}`Hatzes2015`.
The space telescope Gaia can find such cases: it measures the positions of stars on the sky, and the motion of a star on the sky shows how strongly the orbit is tilted.
The first Gaia data gave no orbits for these stars, but only a number for how much their positions scatter more than expected.
From this scatter, one study estimated the true mass of published planets that had only a minimum mass {cite:p}`Kiefer2021` ({numref}`fig:w1-kiefer-true-mass`).
The study confirmed 27 bodies as planets, but found seven that are too heavy for a planet and two more that probably are, while about 200 others had no clear answer.
One of the seven is 30 Ari B b, which has a minimum mass of 9.9 Jupiter masses but an estimated true mass of about 147, so it is a star.
(A planet is named after its star with a small letter, and the first one gets the letter b. The capital B in 30 Ari B b marks the second star of a pair.)
However, such an indirect estimate can also be wrong: for another of the seven, HIP 65891 b, the newest data of Gaia show a much smaller motion than even the minimum mass would cause.
The changes of its velocity may have another cause than a companion {cite:p}`GaiaCollaboration2026`.

<!-- Fig. 13 of Kiefer et al. 2021 -->
```{figure} ../figures/week1/kiefer_2021_true_mass.avif
:name: fig:w1-kiefer-true-mass
:alt: Scatter plot of true mass against minimum mass in which most symbols are arrows for upper limits, and six black points lie above the diagonal line of equal masses.
:width: 75%
:align: center

True mass, estimated with data of Gaia, against minimum mass. Only the round points are estimated masses, and the arrows are upper limits. Black: Gaia detected a motion of the star, blue: it did not. Black line: equal masses. Green line: 13.5 Jupiter masses. Two of the seven bodies that are too heavy are not shown, and the lowest round point is only probably too heavy. Reproduced from {cite:t}`Kiefer2021`.
```

### Transit: the planet blocks some light

When we see an orbit almost from the side, the planet passes in front of its star once per orbit, and the star becomes a little fainter for some hours ({numref}`fig:w1-transit-steps`).
This is a **transit**.
The time between two transits is the orbital period, and the depth of the transit tells us how much of the star is covered.

```{figure} ../figures/week1/transit_steps.avif
:name: fig:w1-transit-steps
:alt: Drawing of a dark planet at five positions along a line across its star, above a brightness curve that drops, has a round bottom and rises again.
:width: 90%
:align: center

A planet at five positions in front of its star, and the brightness that we measure at these times. The bottom of the curve is round because the edge of a star looks darker than its centre. At points 2 and 4 the centre of the planet crosses the edge of the star, and the time between them is the duration of the transit. Course-original figure ({script}`week1/transit_steps`).
```

If we ignore that the edge of a star is darker than its centre, the depth $\delta$ is the ratio of the areas of the two disks {cite:p}`Fressin2013`:

```{math}
:label: eq:w1-depth
\delta \simeq \left(\frac{R_{\rm p}}{R_\star}\right)^{2}
```

$R_{\rm p}$ is the radius of the planet and $R_\star$ the radius of the star.

```{admonition} Example in numbers
:class: note
The Sun has a radius of 695,700 km.
Jupiter with 69,911 km blocks 1.0 percent of the light.
Neptune with 24,622 km blocks 0.13 percent.
Earth with 6371 km blocks 0.0084 percent, or 84 parts per million.
```

Next to a transit of Jupiter, a transit of Earth is invisible ({numref}`fig:w1-transit-depths`).
Telescopes on the ground cannot see it for a star like the Sun, because the air above them changes the brightness of a star by more than these 84 parts per million.
Kepler was therefore built as a space telescope.

```{figure} ../figures/week1/transit_depths.avif
:name: fig:w1-transit-depths
:alt: Four brightness curves in which the transit of Jupiter is deep, that of Neptune shallow and that of Earth almost a flat line, which becomes a dip only on an enlarged axis.
:width: 100%
:align: center

Calculated transits of Jupiter, Neptune and Earth in front of the Sun. The first three panels have the same axis. The number $k$ is the radius of the planet divided by that of the star, so $k^2$ is the depth from Eq. {eq}`eq:w1-depth`. The curves are about a fifth deeper in the middle, because the centre of the Sun is brighter than its edge. Course-original figure ({script}`week1/transit_depths`).
```

The transit method also needs luck, because we see a transit only when our direction lies in a narrow zone around the plane of the orbit ({numref}`fig:w1-transit-geometry`).
The probability is about the radius of the star divided by the distance of the planet.
For a star like the Sun it is about 9 percent for a planet at 0.05 au, but only about 0.5 percent at 1 au.
For every transiting planet like Earth there are therefore about 200 others that never pass in front of their star.
The solution is to watch very many stars at once.

```{figure} ../figures/week1/transit_geometry.avif
:name: fig:w1-transit-geometry
:alt: Two stars with a planet on each side, where the coloured zone of observers is wide for a planet at 0.05 au and very narrow for a planet at 1 au.
:width: 100%
:align: center

Observers in the coloured zone see the transit of the planet. The zone is wide for a planet close to its star and narrow for a distant planet. Not to scale. Course-original figure ({script}`week1/transit_geometry`).
```

The two methods complement each other.
The transit gives the radius and shows that the tilt is close to 90°, so the radial velocity then gives the true mass, and mass and radius together give the density.
In a system with several planets close together, such as TRAPPIST-1 (more below), the planets also pull on each other and shift the times of their transits, which gives their masses without radial velocities ({ref}`week 6 <week6>`).

### Signals that are not planets

A dip in the light of a star does not prove a planet, because pairs of stars can produce almost the same signal ({numref}`fig:w1-impostors`).
In a pair of stars, one star may cover just the edge of the other, which causes a small dip with the shape of a V.
A pair of stars that eclipse each other can also stand close to the observed star, the target, on the sky, and the light of the target then makes their deep eclipse look weak.

```{figure} ../figures/week1/impostors.avif
:name: fig:w1-impostors
:alt: Three drawings with brightness curves that dip by about one percent. A planet gives a dip with an almost flat bottom, two stars that overlap at the edge give a V shape, and a star pair near the target gives a wide dip with sloping sides.
:width: 100%
:align: center

A transit of a planet and two pairs of stars that imitate it. Top: what happens on the sky. Bottom: the brightness that we measure. The most frequent case in the calculation of {cite:t}`Fressin2013` for Kepler is not drawn: a larger planet that passes in front of an unseen second star, which forms a pair with the target star. Course-original figure ({script}`week1/impostors`).
```

A signal that looks like a planet is called a **candidate**.
According to one calculation, about 9 percent of all candidates of Kepler and about 18 percent of the candidates of giant size are false {cite:p}`Fressin2013` ({numref}`fig:w1-false-positive-rates`).
When velocity measurements tested giant candidates with periods below 25 days, about 35 percent were false, which agrees with the 29 percent that the calculation gives for the same selection {cite:p}`Fressin2013`.
A later survey of giant candidates with periods up to 400 days, however, found about 55 percent {cite:p}`Santerne2016`.
Its list of candidates was different, but its authors also conclude that the calculation was too low, partly because it left out pairs of stars that cover each other only at the edge.
A rate of false signals therefore has no meaning without its sample and its assumptions.

```{figure} ../figures/week1/false_positive_rates.avif
:name: fig:w1-false-positive-rates
:alt: Bar chart of the false signals in five classes of size, highest for giant planets with 17.7 percent and lowest for small Neptunes with 6.7 percent.
:width: 70%
:align: center

Calculated fraction of false signals among the planet candidates of Kepler, for five classes of size. The class limits of the study differ a little from those in {numref}`fig:w1-period-radius`. The uncertainties are 1 to 4 percentage points, and signals that come from noise are not included. Values from Table 1 of {cite:t}`Fressin2013`. Course-original figure ({script}`week1/false_positive_rates`).
```

The star itself can also imitate a planet, and it can hide one.
The surface of a star moves, and it carries **active regions**, where strong magnetic fields produce dark spots and bright patches.
One side of a rotating star moves toward us and the other side away from us, so a dark spot on one side removes light with the velocity of that side and shifts the mean position of a spectral line.
On the Sun, the bright patches have a larger effect, because their magnetic field slows the hot gas that rises toward us {cite:p}`Luhn2023`.
The motion and the active regions change the lines of the spectrum by more than a planet like Earth does.
Simulated surveys that watch Sun-like stars for ten years show how large this problem is {cite:p}`Luhn2023` ({numref}`fig:w1-luhn-noise`).
For a planet like Earth, the changes of the star make the ratio of signal to noise between four and nine times smaller than for a quiet star, depending on the telescopes.
Most of this comes from the active regions.
Even the best survey measured only 17 percent of the masses to within 10 percent after ten years, and about a third after 15 years, although all orbits were seen from the side.
These regions last for days to weeks, so measurements that are close together in time have similar errors, and their mean improves only slowly.
Better instruments alone therefore do not solve this problem.

<!-- Fig. 6 of Luhn et al. 2023 -->
```{figure} ../figures/week1/luhn_2023_noise.avif
:name: fig:w1-luhn-noise
:alt: Grid of histograms for five telescope designs, in which the orange bars of a realistic star lie at much lower signal to noise than the grey bars of a quiet star.
:width: 95%
:align: center

Simulated surveys of planets like Earth with five telescope designs (columns). Horizontal axis: signal divided by noise. Grey (only in the top row): quiet star. Blue: noise that is new at each measurement. Orange: noise that lasts, as on a real star. Brownish grey: the blue and the orange bars overlap. Numbers: percentage of masses known to 10 percent or better, right of the red line (in brackets: 20 percent). Rows: all noise, active regions (AR), moving gas (Gran), vibrations (Osc). Reproduced from {cite:t}`Luhn2023`.
```

Astronomers use different words for how sure they are.
A **validated** planet is a candidate for which every false explanation is very improbable, but whose mass has not been measured.
A **confirmed** planet has a second, independent proof, which is usually its mass, although many lists, such as the NASA Exoplanet Archive, use this word for both.

### The other methods

Three other methods have found fewer confirmed planets, but they reach planets that the first two cannot reach ({numref}`fig:w1-all-methods`).
**Astrometry** measures the motion of the star on the sky, and it gives the true mass.
In **microlensing**, the gravity of a star bends the light of a more distant star, which becomes brighter for some weeks.
A planet of the nearer star can add a short extra peak.
Microlensing finds cold planets far away in the Galaxy, but each event happens only once and usually gives only the mass compared with the star.
A **direct image** shows the planet itself, and today this works mostly for young, hot giant planets on wide orbits.

```{figure} ../figures/week1/all_methods.avif
:name: fig:w1-all-methods
:alt: Five panels with a small picture for transit, radial velocity, motion on the sky, microlensing and direct image, each with the quantity that the method measures.
:width: 100%
:align: center

Five methods to find a planet, and the main quantity that each one measures. For the radial velocity, we are beyond the lower edge of the picture. For the direct image, a mask in the camera covers the star. Course-original figure ({script}`week1/all_methods`).
```

## A brief history: from false alarms to thousands of planets

The history of this field begins with errors that are still possible today ({numref}`fig:w1-history-timeline`).

```{figure} ../figures/week1/history_timeline.avif
:name: fig:w1-history-timeline
:alt: Time line from 1960 to 2026 with four claims and doubts above the line and seven accepted discoveries and missions below it.
:width: 100%
:align: center

Claims, doubts and accepted discoveries in the history of exoplanets. The text describes these events. Course-original figure ({script}`week1/history_timeline`).
```

The best known false alarm is **Barnard's star**, one of the nearest stars.
In 1963, Peter van de Kamp reported that a small regular motion of this star on the sky showed a planet.
In van de Kamp's analysis of 1969, the motion had an amplitude of 0.028 seconds of arc.
With two other telescopes, however, a study of 1973 found only $0.004 \pm 0.003$ seconds of arc, which is consistent with no motion at all.

{cite:t}`Campbell1988` followed 16 stars for six years with a precision of 13 m/s.
One of them, **gamma Cephei**, which has a second star as a companion, showed a small extra signal with a period of about 2.7 years ({numref}`fig:w1-campbell-gamma-cephei`).
They listed it as a probable third body with at least 1.7 Jupiter masses and continued to observe it.
Four years later, however, a new analysis found that the activity of the star seemed to change with the same period.
Active regions turn with the star and can change the measured velocity once per rotation.
The authors of this new analysis took the star for a giant, and such a large star can need years for one rotation.
They therefore preferred the rotation as the cause, although a planet was still possible.

<!-- Fig. 5 of Campbell et al. 1988 -->
```{figure} ../figures/week1/campbell_1988_gamma_cephei.avif
:name: fig:w1-campbell-gamma-cephei
:alt: Plot of velocity against time from 1981 to 1987 in which about two dozen points with error bars rise and fall by some tens of metres per second.
:width: 75%
:align: center

An early hint of a planet. Velocity of gamma Cephei against time, after the authors removed the slow change that a second star probably causes. Reproduced from {cite:t}`Campbell1988`.
```

{cite:t}`Hatzes2003` added more years, and with 21 years of data the signal was still there with a period of 906 days, or 2.5 years, while the activity of the star did not follow this period ({numref}`fig:w1-hatzes-gamma-cephei`).
The signal was a planet after all.
Barnard's star and gamma Cephei are thus two sides of the same problem: one claimed planet did not exist, and the other was real but could not be proven at first.
In both cases only independent data gave the answer.

<!-- Hatzes et al. 2003, residual velocities with the orbital solution -->
```{figure} ../figures/week1/hatzes_2003_gamma_cephei.avif
:name: fig:w1-hatzes-gamma-cephei
:alt: Plot of velocity against time over 21 years in which coloured points with error bars follow a regular wave that repeats about every 2.5 years.
:width: 80%
:align: center

Velocity of gamma Cephei during 21 years, without the motion caused by the second star. The curve is the planet with a period of 906 days and an amplitude of 27.5 m/s. The lower axis is a running count of days, the Julian date (JD). The colours are four data sets from two observatories. Reproduced from {cite:t}`Hatzes2003`.
```

The first planets that the community accepted do not even orbit a normal star.
{cite:t}`Wolszczan1992` found them around a **pulsar**, the rotating remnant of a star that exploded, which sends radio pulses with the precision of a clock.
Two planets move the pulsar forward and back, so the pulses arrive a little early and a little late ({numref}`fig:w1-wolszczan-periods`).
Their orbits take 66.6 and 98.2 days.

<!-- Fig. 3 of Wolszczan and Frail 1992 -->
```{figure} ../figures/week1/wolszczan_1992_periods.avif
:name: fig:w1-wolszczan-periods
:alt: Plot of the pulse period against time in which the points follow a wave whose height changes from one peak to the next, as expected from two planets.
:width: 75%
:align: center

The first accepted planets. Period of the pulses of the pulsar PSR 1257+12 against time. The vertical axis shows only the last digits of the period, so the changes are a few hundredths of a nanosecond. The line is a model with two planets. Reproduced from {cite:t}`Wolszczan1992`.
```

In 1995 {cite:t}`Mayor1995` found the first planet around a star like the Sun, **51 Pegasi b** ({numref}`fig:w1-mayor-51-pegasi`).
Its mass is at least about half that of Jupiter, and its orbit takes only 4.2 days.
By the third law of Kepler a short period means a small distance: the planet is at 0.05 au, far inside the orbit of Mercury.
The giant planets of the solar system, however, are far from the Sun and need years for one orbit.
The authors wrote that this orbit was "certainly not predicted by current models of giant planet formation".
Such planets are now called **hot Jupiters**.

<!-- Fig. 4 of Mayor and Queloz 1995 -->
```{figure} ../figures/week1/mayor_1995_51_pegasi.avif
:name: fig:w1-mayor-51-pegasi
:alt: Plot of velocity against orbital phase in which the points follow one smooth wave between about plus and minus 59 metres per second.
:width: 60%
:align: center

Velocity of the star 51 Pegasi against the phase of the orbit: all measurements are folded onto one period of 4.23 days. The amplitude is 59 m/s. Reproduced from {cite:t}`Mayor1995`.
```

Some astronomers still doubted that such signals came from planets, because a star that pulsates can change its velocity in a similar way.
However, a pulsation would also change the shape of the spectral lines, whereas a planet moves the whole star and only shifts them.
The discovery paper had found no such change {cite:p}`Mayor1995`.
The direct proof came in September 1999.
Radial velocities had revealed a planet around the star HD 209458 and predicted when it could pass in front of the star, and {cite:t}`Charbonneau2000` saw the star become fainter at two of these times ({numref}`fig:w1-charbonneau-transit`).
A second team independently observed a part of a transit of the same planet.
The two full transits and the velocities together showed a planet with 0.63 Jupiter masses and 1.27 Jupiter radii, and thus with a density of only about 0.4 g/cm³ {cite:p}`Charbonneau2000`.
No rock and no ice is so light, so the planet has to be a gas giant.

<!-- Figs. 1 and 2 of Charbonneau et al. 2000 -->
```{figure} ../figures/week1/charbonneau_2000_transit.avif
:name: fig:w1-charbonneau-transit
:alt: Brightness curves of two single nights and of both nights together, which all show a clear dip of between one and two percent that lasts some hours.
:width: 100%
:align: center

The first transits of an exoplanet, HD 209458 b, in September 1999. Left: brightness of the star against time for two nights, with the second night shifted down by 0.05. Right: both nights together, with the best model and with models for a slightly smaller and a slightly larger planet (dashed). Time is counted from the middle of the transit. Reproduced from {cite:t}`Charbonneau2000`.
```

The next step was the change from single planets to large samples.
Kepler started on 6 March 2009 and watched about 156,000 stars at the same time, with the goal of finding planets of the size of Earth.
Since 2018 the space telescope TESS has searched almost the whole sky for transits, and its stars are 10 to 100 times brighter than those of Kepler.
Other telescopes can therefore study its planets in detail.

Astrometry needed more time, because the motion of a star on the sky is tiny, and only 17 of the confirmed planets were found with it.
This changed on 2 December 2026, when the fourth data release of Gaia (DR4) published about 9600 candidates, of which [about 8600 are new](https://www.cosmos.esa.int/web/gaia/dr4-exoplanets).
Before, about 7700 candidates of Kepler, its second mission K2 and TESS were waiting for a confirmation, so Gaia more than doubled the list ({numref}`fig:w1-gaia-counts`).

The number of confirmed planets, however, has hardly changed, because most candidates still require a second proof, for example with radial velocities.
In addition, the list goes up to 30 Jupiter masses, whereas a common upper limit for a planet is about 13.
Of the about 8200 candidates from the motion of the star on the sky, only 3654 can be below this limit, and of the eight new objects that the catalogue confirms, four are above it {cite:p}`GaiaCollaboration2026`.
A pair of two similar stars can also imitate the small motion, because both of them shine and the centre of their light hardly moves.
In an earlier release of Gaia, about 30 to 50 percent of the tested candidates around small, cool stars were such pairs {cite:p}`GaiaCollaboration2026`.
In a sample of nearby stars, a second study of the Gaia team could almost exclude such a pair for 566 giant planets {cite:p}`Segransan2026`.

{numref}`fig:w1-gaia-candidates` shows why these candidates are important.
Almost all of the 2110 probable planets in it have more than 1 Jupiter mass and are at 1 to 4 au from their star.
In this region, the NASA Exoplanet Archive contains only about 500 confirmed giant planets with a known mass or minimum mass {cite:p}`Christiansen2025`.

```{figure} ../figures/week1/gaia_counts.avif
:name: fig:w1-gaia-counts
:alt: Bar chart with 6488 confirmed planets, about 7700 earlier candidates, and about 9600 candidates of Gaia, of which 3654 can be below 13 Jupiter masses, 2303 are probably planets, and for 566 a pair of stars is almost excluded.
:width: 85%
:align: center

Confirmed planets and candidates in December 2026. The lower three bars are parts of the list of Gaia: candidates with a lower mass limit below 13 Jupiter masses, those of them that are planets with a probability above 50 percent, and giant planets for which a pair of stars is almost excluded. This last test was made only for a sample of nearby stars, so the other candidates did not necessarily fail it. The candidates from transits and radial velocities are only in the bar "all", and about 1000 objects in it were known before. Data: {cite:t}`Christiansen2025`, 26 December 2026, [ESA](https://www.cosmos.esa.int/web/gaia/dr4-exoplanets), the catalogue {cite:p}`GaiaCollaboration2026` and a second study of the Gaia team {cite:p}`Segransan2026`. Course-original figure ({script}`week1/gaia_counts`).
```

```{figure} ../figures/week1/gaia_candidates.avif
:name: fig:w1-gaia-candidates
:alt: Scatter plot of mass against distance in which the golden candidates of Gaia form a dense cloud of giant planets at a few au, a region where grey confirmed planets are less dense.
:width: 85%
:align: center

Mass and distance from the star of the confirmed planets with a known mass or minimum mass (grey, and from models for planets seen in direct images) and of the candidates of Gaia that are planets with a probability above 50 percent (gold). For the candidates, the mass is a lower limit, and limits above 13 Jupiter masses are left out, which causes the sharp upper edge. Black: the solar system. Data: {cite:t}`GaiaCollaboration2026` and {cite:t}`Christiansen2025`, 24 December 2026. Course-original figure ({script}`week1/gaia_candidates`).
```

Two more space telescopes will extend the search.
[Roman](https://science.nasa.gov/mission/roman-space-telescope/exoplanets/), which was launched on 30 August 2026, will look for cold planets with microlensing.
[PLATO](https://www.esa.int/missions/about-us/directorates/science/plato), with a launch planned for April 2027, will look for transits of small planets around bright stars like the Sun.

## The planets that we know

### The period-radius diagram

{numref}`fig:w1-period-radius` is the most used diagram of the field, and we need it in almost every week.
Four groups are important in this course: hot Jupiters, cold giants, sub-Neptunes and super-Earths.
Hot Jupiters are in the upper left corner.
**Cold giants**, which need years for one orbit like Jupiter and Saturn, are in the upper right.
Only few cold giants appear here, because a planet on a wide orbit rarely transits and its radius then stays unknown, but other methods have found hundreds of them ({numref}`fig:w1-survey-limits`).
The lower part belongs to the small planets.
**Sub-Neptunes** have radii between about 1.75 and 3.5 Earth radii {cite:p}`Fulton2017`, and in this course **super-Earths** have radii between about 1.25 and 1.75 Earth radii.
Two of three planets with a measured radius have a size between that of Earth and that of Neptune, although the solar system has no such planet.
This count alone does not show that such planets are common, because it also depends on what our methods can find, but {ref}`week 3 <week3>` shows that they remain frequent after a correction for the missed planets.

```{figure} ../figures/week1/period_radius.avif
:name: fig:w1-period-radius
:alt: Scatter plot of radius against period with a cloud of hot Jupiters at the upper left, a larger cloud of sub-Neptunes and super-Earths below, and the solar system planets at the right.
:width: 85%
:align: center

Radius of the known planets against their orbital period, for the same planets as in {numref}`fig:w1-earth-among-thousands`. Orange: the solar system. The limits at 1.75 and 3.5 Earth radii follow {cite:t}`Fulton2017`, who count super-Earths from 1 Earth radius. The one at 1.75 lies in a real gap ({ref}`week 3 <week3>`), and the other limits are a convention. Values from the NASA Exoplanet Archive {cite:p}`Christiansen2025`, 24 December 2026. Course-original figure ({script}`week1/period_radius`).
```

The names super-Earth and sub-Neptune describe a size and nothing else.
For almost all super-Earths we do not know whether they have land, water or air.

```{admonition} When is a body a planet?
:class: note
There is no single answer.
A common limit is about 13 Jupiter masses, above which a body becomes hot enough inside to fuse deuterium, a heavy form of hydrogen.
{cite:t}`Hatzes2015` found no change at this mass in the relation between mass and density, and proposed to call everything between 0.3 and 60 Jupiter masses a giant planet.
The NASA Exoplanet Archive accepts bodies up to 30 Jupiter masses {cite:p}`Christiansen2025`.
The number of known planets therefore depends on the list.
```

### The mass-radius diagram

For planets with a measured mass and radius we can compare the data with the curves for iron, rock and water ({numref}`fig:w1-mass-radius`).
Many planets below about 1.6 Earth radii follow the curve of rock, whereas most larger planets lie above it and must contain something lighter.

```{figure} ../figures/week1/mass_radius.avif
:name: fig:w1-mass-radius
:alt: Scatter plot of radius against mass in which small planets lie near the rock curve, larger ones rise above the water curve, and giant planets form a flat cloud.
:width: 85%
:align: center

Radius against mass for planets with good data (errors below 25 percent for the mass and 8 percent for the radius, and without planets seen in direct images), with the planets of the solar system in black. The curves are cold planets of water, rock and iron from {cite:t}`Seager2007`. Planet values from the NASA Exoplanet Archive {cite:p}`Christiansen2025`, 24 December 2026. Course-original figure ({script}`week1/mass_radius`).
```

Mass and radius alone, without any model of the inside, divide 688 planets with good data into three groups {cite:p}`Mueller2024` ({numref}`fig:w1-mueller-groups`).
Below about 4.4 Earth masses the radius grows slowly with the mass, and between 4.4 and about 127 Earth masses it grows quickly.
Above 127 Earth masses it hardly changes, because the gravity of a gas giant compresses the added gas.
The density also changes its behaviour at a radius of $1.64 \pm 0.05$ Earth radii.
It increases with the radius for smaller planets, where gravity compresses similar material, and it decreases for larger ones up to about 7 Earth radii.
This suggests that larger planets contain more light material, but it does not prove the composition of a single planet.
The limit at 4.4 Earth masses is not sharp either: some rocky planets are heavier, and some planets with much gas are lighter.
A planet between the curves of rock and water can contain much water, or rock with a little hydrogen.

<!-- Fig. 1 of Mueller et al. 2024 -->
```{figure} ../figures/week1/muller_2024_groups.avif
:name: fig:w1-mueller-groups
:alt: Scatter plot of radius against mass with a line of three parts, which rises slowly, then steeply, and then stays almost flat for the giant planets.
:width: 75%
:align: center

Radius against mass in units of Earth for 688 planets (purple points). The black line is the fit, and the dashed lines mark the masses at which its slope changes. The grey areas show the uncertainty of the fit and of these masses. Reproduced from {cite:t}`Mueller2024`.
```

### Small planets are easier to find around small stars

The equations {eq}`eq:w1-rv` and {eq}`eq:w1-depth` contain the mass and the radius of the star, and a smaller star makes both signals stronger.
An **M dwarf** is a star with less than about 0.6 solar masses, and most stars of the Galaxy are M dwarfs.
The smallest of them have only about a tenth of the radius of the Sun.
In front of a star with 0.12 solar radii, a planet like Earth blocks 0.58 percent of the light instead of 0.0084 percent ({numref}`fig:w1-small-star`).

```{figure} ../figures/week1/small_star.avif
:name: fig:w1-small-star
:alt: Drawing of the large Sun and a much smaller star, next to two brightness curves in which the same planet makes a deep dip only for the small star.
:width: 100%
:align: center

Earth in front of the Sun and in front of a star with 0.12 solar radii. Left: the three bodies at the same scale. Right: the two transits, without the darker edge of the star, each with its own unit of time. Course-original figure ({script}`week1/small_star`).
```

The best known example is **TRAPPIST-1** {cite:p}`Gillon2017`, a small star with seven planets that all pass in front of it and have radii between 0.76 and 1.13 Earth radii ({numref}`fig:w1-gillon-trappist`).
The whole system would fit inside the orbit of Mercury, and in size it resembles Jupiter with its moons more than the solar system ({numref}`fig:w1-compact-systems`).

<!-- Fig. 1 of Gillon et al. 2017 -->
```{figure} ../figures/week1/gillon_2017_trappist.avif
:name: fig:w1-gillon-trappist
:alt: Four panels with the brightness of the star and its many short dips, seven separate transit curves, and a map of seven orbits around the star.
:width: 80%
:align: center

The seven planets of TRAPPIST-1. Panels a and b: brightness of the star, with coloured diamonds at the transits. Panel c: the transits of the planets, each shifted down. Panel d: the orbits. The grey ring and the two dashed lines show where liquid water could exist under two different assumptions. Planet h had only one transit in these data, so its orbit was still uncertain. Reproduced from {cite:t}`Gillon2017`.
```

```{figure} ../figures/week1/compact_systems.avif
:name: fig:w1-compact-systems
:alt: Three rows of points on a distance axis, in which the planets of TRAPPIST-1 lie a few times farther out than the large moons of Jupiter and far inside the orbit of Mercury.
:width: 100%
:align: center

Distances in three systems: the large moons of Jupiter, the planets of TRAPPIST-1 and the inner solar system. The axis is logarithmic. Values from the NASA Exoplanet Archive {cite:p}`Christiansen2025` and the NASA fact sheets. Course-original figure ({script}`week1/compact_systems`).
```

The star that is nearest to the Sun, **Proxima Centauri**, is also an M dwarf.
It has a planet with a period of 11.2 days, which changes the velocity of the star by only 1.4 m/s {cite:p}`AngladaEscude2016` ({numref}`fig:w1-anglada-proxima`).
The discovery paper gives a minimum mass of 1.3 Earth masses, and newer data in the NASA Exoplanet Archive give a slightly lower value of about 1.1 {cite:p}`Christiansen2025`.
No transit is known, and the radius of the planet is therefore unknown.

<!-- Fig. 2 of Anglada-Escude et al. 2016 -->
```{figure} ../figures/week1/anglada_2016_proxima.avif
:name: fig:w1-anglada-proxima
:alt: Plot of velocity against orbital phase in which many points with large error bars scatter around a weak wave of 1.4 metres per second.
:width: 75%
:align: center

Velocity of Proxima Centauri against the phase of the orbit of 11.2 days, with data from three sets of observations: UVES and HARPS are instruments, and PRD is the campaign of 2016 with HARPS. The amplitude of the curve is 1.4 m/s. Reproduced from {cite:t}`AngladaEscude2016`.
```

Many planets of small stars differ from Earth in one more way: they are so close to their star that its gravity deforms them.
These deformations are called **tides**, and for an orbit that is almost a circle theory predicts that they change the rotation of the planet until it rotates once per orbit.
This is called **locked rotation** or tidal locking.
The planet then always shows the same side to the star, as the Moon does to Earth, so one side has permanent day and the other permanent night ({numref}`fig:w1-locked-rotation`).
For most planets on such close orbits this is expected, but it has not been measured.

```{figure} ../figures/week1/locked_rotation.avif
:name: fig:w1-locked-rotation
:alt: Two orbits with a marked planet at six positions, where the mark keeps its direction in space without rotation, but always points to the star with one rotation per orbit.
:width: 100%
:align: center

Left: a planet without rotation. The orange mark points always in the same direction in space, so it sees the star only for a part of the orbit. Right: a planet with locked rotation. It rotates once per orbit, and the mark always sees the star. Course-original figure ({script}`week1/locked_rotation`).
```

### What the surveys miss

Why does Earth stand alone in {numref}`fig:w1-earth-among-thousands`?
{numref}`fig:w1-survey-limits` shows planets with their distance and mass, coloured by method, and each method covers its own region.
Transits find planets close to the star, radial velocities find heavy planets out to several au, microlensing finds planets at a few au, and direct images find giant planets far outside.
Earth lies outside the main part of all these regions.
Besides a large enough signal, most methods require a large part of an orbit, so they miss most planets with orbits that take much longer than the survey.
Only three planets in this diagram are within a factor of about two of Earth in mass and distance, and all three were found by microlensing.
None of them orbits a star like the Sun.
Two orbit stars with about a tenth of the mass of the Sun, and the third probably orbits a white dwarf, which is the remnant of a dead star.
If every star had a copy of the solar system, most of its planets would escape the surveys of today.

```{figure} ../figures/week1/survey_limits.avif
:name: fig:w1-survey-limits
:alt: Scatter plot of mass against distance in which transits fill the left, radial velocities and microlensing the middle, and direct images the upper right, while Earth lies below almost all points.
:width: 85%
:align: center

Known planets with a mass or minimum mass, which are about half of all, against the distance from their star, coloured by the method that found them. A few planets found by other methods are not shown, and the masses of planets seen in direct images come from models. The dashed lines show the planets that move a star like the Sun by 1 m/s and by 0.1 m/s. Black: the solar system. Values from the NASA Exoplanet Archive {cite:p}`Christiansen2025`, 24 December 2026. Course-original figure ({script}`week1/survey_limits`).
```

This difference between the planets that exist and the planets that we find is called **detection bias**.
Hot Jupiters, for example, are rare, but they are frequent in the list because they are easy to find.
To count planets correctly, a survey has to know what it misses.
The software of Kepler searches for signals and then tests each signal automatically.
The team therefore put artificial transits into the data and counted how many of them the software found.
It also turned the data upside down or changed their order, so that no real transit remained, and counted how often the software still reported a planet {cite:p}`Thompson2018`.
The final catalogue has 4034 candidates, and for most of them the result of these tests is good ({numref}`fig:w1-thompson-tests`).
At periods of 200 to 500 days, where a planet like Earth would be, the results are much worse for weak signals (MES below 10 in the figure).
Only 37 percent of these candidates are real signals and not noise, and for stars like the Sun alone, which the figure does not show, the value is 50.5 percent.

<!-- Fig. 8 of Thompson et al. 2018 -->
```{figure} ../figures/week1/thompson_2018_tests.avif
:name: fig:w1-thompson-tests
:alt: Three grids of nine boxes with percentages, which are all above 85 except for weak signals with long periods, where they fall to 73.5 on the left and 37 on the right.
:width: 100%
:align: center

Tests of the last Kepler catalogue for all stars, by orbital period and strength of the signal (MES). Left: percentage of the artificial transits found by the search that also pass the automatic test. Middle: percentage of the false alarms, made from inverted or scrambled data, that the test removes. Right: percentage of the candidates that are not noise. The lower numbers count the signals. Reproduced from {cite:t}`Thompson2018`.
```

## How to read a paper in this field

A paper about a planet is much easier to read if you ask four questions ({numref}`fig:w1-paper-questions`).
What was measured?
What was assumed?
What was calculated from both?
What would make the result wrong?
Read the conclusion only after you have answered the first three.

```{figure} ../figures/week1/paper_questions.avif
:name: fig:w1-paper-questions
:alt: Abstract of a paper with coloured marks on the measured, the assumed and the calculated parts, next to the four questions with short answers.
:width: 100%
:align: center

Four questions to ask of each paper, here for the abstract of {cite:t}`Charbonneau2000`. Course-original figure with the abstract of the paper ({script}`week1/paper_questions`).
```

What a paper assumes is most often a property of the star.
A transit gives only the ratio of two radii, so an error of 5 percent in the radius of the star is an error of 5 percent in the radius of the planet.
In the same way, a velocity curve leads to a minimum mass only when the mass of the star is known.
Some published numbers do not come from a detection.
An upper limit says what the data exclude, and an extrapolated value says what a model expects where no data exist.
{numref}`fig:w1-fernandes-eta` shows how much the assumptions matter: the published numbers of Earth-like planets per Sun-like star range from about 0.02 to about 1.
Almost all of these studies use data of Kepler, but they use different catalogues, different values for the stars and different definitions of "Earth-like", and they extrapolate in different ways.
One planet more or less in the sample can change the result by a factor of 2 or 3 {cite:p}`Fernandes2025`.

<!-- Fig. 2 of Fernandes et al. 2025 -->
```{figure} ../figures/week1/fernandes_2025_eta.avif
:name: fig:w1-fernandes-eta
:alt: Chart of twelve studies, each with one or two points and error bars, whose values spread from about 0.02 to about 1 planet per star.
:width: 100%
:align: center

Published numbers of Earth-like planets per star, called $\eta_\oplus$ (eta Earth), on a logarithmic axis. Each row is one study (Bryson et al. give two values, for two ways to extend the measured detection rate to planets like Earth), with its definition of an Earth-like planet on the right: $P$ is the orbital period, $R$ the radius and $S$ the received light. In the habitable zone, liquid water could exist on the surface. SAG13 is a study group of NASA. Reproduced from {cite:t}`Fernandes2025`.
```

## How sure are we?

```{table} Four claims of this week with their evidence.
:name: tab:w1-evidence

| Claim | What was measured | What was assumed | How sure |
|---|---|---|---|
| HD 209458 b is a gas giant that passes in front of its star {cite:p}`Charbonneau2000`. | Two dips in the brightness at the times that the radial velocities had predicted, and the velocity of the star. | The mass and the radius of the star (1.1 solar masses and 1.1 solar radii), which come from models of stars. | **High.** Two independent methods agree, and the density is too low for rock or ice. |
| Most planet candidates of Kepler are real planets {cite:p}`Fressin2013,Thompson2018`. | Repeated dips in the brightness of thousands of stars. | The number of star pairs that imitate a planet, and tests of the software. | **High** for the list as a whole: about 3 percent are noise, and in the calculation about 9 percent are other false signals, such as star pairs. **Low to medium** for giant candidates, and for weak signals with long periods, of which about half can be noise for stars like the Sun. |
| Planets below about 1.6 Earth radii consist mostly of rock and metal, and most larger planets also contain lighter material {cite:p}`Mueller2024,Seager2007`. | Mass and radius of 688 planets, and a change of the density with radius. | The calculated curves for rock and iron, and that the change is a change of material. | **Medium.** The change is clear, but mass and radius do not give a unique composition. |
| Planets with the size and the orbit of Earth are common around stars like the Sun. This claim is still open {cite:p}`Fernandes2025,Thompson2018`. | A few weak candidates at the limit of Kepler, and many planets that are larger or closer to their star. | That the number of planets changes smoothly toward planets like Earth. | **Low.** The published values differ by more than a factor of 10. |
```

## Common misconceptions

- **The diagram of known planets is not a map of what exists.** It shows what exists multiplied by what we can detect.
- **The equilibrium temperature is not the temperature of the surface.** It uses an assumed albedo and no greenhouse effect. The equilibrium temperature of Venus is lower than that of Earth, although its surface is far hotter.
- **A planet with locked rotation does rotate.** It rotates exactly once per orbit. Its night side also does not have to be frozen, because an atmosphere can carry heat there.
- **The density of a planet cannot be compared with the density of a stone.** Pressure makes the inside of a planet denser, so only the curve at the same mass is a fair comparison.

## Open questions

- **How many planets with the size and the orbit of Earth does a star like the Sun have on average?** Start with {cite:t}`Fernandes2025` and {cite:t}`Thompson2018`.
- **Can we measure the mass of a planet like Earth when the motions on the surface of its star are larger than the signal?** Start with {cite:t}`Luhn2023`.
- **Is the order of the solar system, with small planets inside and giant planets outside, common or rare?** A survey in {ref}`week 3 <week3>` measured how often giant planets occur at each distance, which is one half of the answer.

```{admonition} Links to the other weeks
:class: seealso
- {ref}`Week 2 <week2>` uses the transit and the radius of the star to explain the signal of an atmosphere. The spots of the star return there.
- {ref}`Week 3 <week3>` turns the number of detected planets into the number of existing planets, and explains hot Jupiters.
- {ref}`Week 4 <week4>` asks which hot Jupiters and sub-Neptunes lose their gas.
- {ref}`Week 5 <week5>` explains the gap between the equilibrium temperature and the temperature of the surface.
- {ref}`Week 6 <week6>` shows why two different planets can have the same mass and radius.
- {ref}`Week 7 <week7>` needs locked rotation, M dwarfs and TRAPPIST-1.
- {ref}`Week 8 <week8>` returns to the question of the course and to the lesson of the early false claims.
```

## References

```{bibliography}
:filter: docname in docnames
```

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
| Papers for the first response paper | {ref}`Three papers to choose from <first-papers>` |
| Worksheet | Coming soon |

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
On 24 December 2026 the NASA Exoplanet Archive {cite:p}`Christiansen2025`, which lists the confirmed planets, contained 6,488 of them, and most do not look like any planet of the solar system.
{numref}`fig:w1-earth-among-thousands` shows the planets with a measured size and orbit, and Earth as one more point.
Earth stands almost alone, either because planets like Earth are rare, or because our methods rarely find them, or for both reasons.
A large part of this chapter is about telling these explanations apart.

```{figure} ../figures/week1/earth_among_thousands.avif
:name: fig:w1-earth-among-thousands
:width: 70%
:align: center

Known planets with a measured orbital period and a measured radius (only values with an uncertainty, and without planets seen in direct images, whose radii come from models), and Earth. Both axes are logarithmic. Values from the NASA Exoplanet Archive {cite:p}`Christiansen2025`, 24 December 2026. Course-original figure ({script}`week1/earth_among_thousands`).
```

Before we can say how unique Earth is, we have to say what "like Earth" means.
A planet can have the size of Earth, its mass, its temperature or its air, and these are four different statements that need four different methods ({numref}`fig:w1-four-meanings`).
The size of a small planet can be measured today.
Its mass can be measured when the star is small or the orbit is very short, and the heat of its day side can be measured when the planet is much hotter than Earth, most easily next to a very small star.
However, the composition of an atmosphere like that of Earth is still out of reach.
No confirmed planet has the size, the mass and the orbit of Earth and also a star like the Sun.
When a news article reports an "Earth-like planet", the first question is therefore: like Earth in what?

```{figure} ../figures/week1/four_meanings.avif
:name: fig:w1-four-meanings
:width: 100%
:align: center

Four meanings of "like Earth", the method that tests each one, and how far this method is today for a planet of the size of Earth: possible (green), possible for some planets (yellow) or not yet possible (red). Course-original figure ({script}`week1/four_meanings`).
```

Each week of the course answers one part of the question, from the search for planets to the signs of life, and each week builds on the one before ({numref}`fig:w1-course-path`).
This first week gives you the vocabulary, the two most important methods and a map of the known planets.

```{figure} ../figures/week1/course_path.avif
:name: fig:w1-course-path
:width: 100%
:align: center

The questions of the eight weeks. The words at the arrows are terms that one week explains and the next week needs. Course-original figure ({script}`week1/course_path`).
```

The field is young and has grown quickly, as {numref}`fig:w1-planets-per-year` shows for each method.
In the first two decades most planets were found because they move their star a little.
The space telescope Kepler then made the transit method, which finds a planet when it passes in front of its star, the most successful one: about three of four known planets were found in this way.
Both methods are explained below.

```{figure} ../figures/week1/planets_per_year.avif
:name: fig:w1-planets-per-year
:width: 100%
:align: center

Number of known planets at the end of each year, for all methods together, for the four most frequent methods and for the motion of the star on the sky, which are explained later in this chapter. The candidates of the space telescope Gaia, which are not confirmed, are not included. The first planets, in 1992, were found with another method, the timing of a pulsar. The vertical axis is logarithmic. The dashed lines mark the start of the space telescopes Kepler and TESS. Values from the NASA Exoplanet Archive {cite:p}`Christiansen2025`, 24 December 2026. Course-original figure ({script}`week1/planets_per_year`).
```

## Planets in numbers: the solar system as the ruler

Astronomers describe planets in units of Earth and Jupiter, because kilograms and kilometres give numbers that nobody can picture.
One Jupiter mass is 318 Earth masses and one Jupiter radius is 11 Earth radii, while Neptune, with 17 Earth masses and 3.9 Earth radii, is between Earth and Jupiter in mass and size.
Distances are given in **astronomical units** (au), where 1 au is the mean distance between Earth and the Sun.
The Sun has a radius of 109 Earth radii ({numref}`fig:w1-sun-planets-scale`), so Earth covers less than one part in ten thousand of its disk, which is one reason why a second Earth is so hard to find.

```{figure} ../figures/week1/sun_planets_scale.avif
:name: fig:w1-sun-planets-scale
:width: 100%
:align: center

The Sun, Jupiter, Neptune, Earth and Mars at the same scale. The numbers are radii in units of the radius of Earth. Course-original figure ({script}`week1/sun_planets_scale`).
```

{numref}`tab:w1-solar-system` lists the values of the solar system that we use as a ruler for all other planets, and the rows for Earth, Neptune and Jupiter are worth learning by heart.

```{table} The planets of the solar system. The equilibrium temperature is explained below and calculated from the measured fraction of light that each planet reflects. The last column is the mean temperature of the surface, or of the level with a pressure of 1 bar for the four giant planets. This level lies below the level from which most of their heat escapes to space, which is one reason why it is warmer than the equilibrium temperature. Mercury has almost no air, so its surface has no single temperature: the side toward the Sun reaches 590 to 725 K, and the night side is far colder. Values from the [NASA Planetary Fact Sheets](https://nssdc.gsfc.nasa.gov/planetary/planetfact.html).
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
:width: 70%
:align: center

Bulk density of the eight planets. The dashed lines show liquid water, a common mineral of rock (MgSiO₃) and iron, all at low pressure. The values of the mineral and of iron are from {cite:t}`Seager2007`. Course-original figure ({script}`week1/density_bars`).
```

Three building materials are enough for a first sketch of every planet ({numref}`fig:w1-building-materials`).
The first is rock and metal, which make up almost all of Earth.
The second is water with other compounds of light elements, which planetary scientists call **ice**, although the word describes a material and not a state: the ice inside Neptune is hot, and much of it is a fluid.
In {ref}`week 3 <week3>`, which is about the birth of planets, ice means frozen material.
The third is hydrogen and helium, which make up most of Jupiter and Saturn.

```{figure} ../figures/week1/building_materials.avif
:name: fig:w1-building-materials
:width: 100%
:align: center

Three simple planets, cut open on their right side: a planet of rock and metal, a planet with much water, and a planet with thick hydrogen and helium. Real planets do not always have such sharp borders, as {ref}`week 5 <week5>` shows. Not to scale. Course-original figure ({script}`week1/building_materials`).
```

The density of a planet cannot be compared directly with the density of a stone in the laboratory, because the weight of the outer layers compresses the inside.
The same material is therefore denser in a more massive planet.
{numref}`fig:w1-seager-curves` shows this effect for cold planets of a single material, as calculated by {cite:t}`Seager2007`.
At the same mass, a planet of iron is smaller than a planet of rock and a planet of water is larger, and all curves become flatter toward high mass, because more mass also means more pressure.
Hence, a fair comparison uses the curve at the mass of the planet.

<!-- Fig. 4 of Seager et al. 2007 -->
```{figure} ../figures/week1/seager_2007_curves.avif
:name: fig:w1-seager-curves
:width: 75%
:align: center

Calculated radius of cold planets of different materials against their mass. From top to bottom: hydrogen, hydrogen with helium, water ice, rock (silicate) and iron, with layered planets of two or three materials in between. The triangles are planets of the solar system, and the squares are transiting exoplanets known in 2007. Mass and radius are in units of Earth. Many of these squares lie above all curves, because hot giant planets are larger than cold ones. Reproduced from {cite:t}`Seager2007`.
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

```{admonition} Example in numbers
:class: note
The Sun has a temperature of 5772 K and a radius of 695,700 km.
A planet at a distance of 1 au (149.6 million km) that reflects 30 percent of the light has $T_{\rm eq} = 255$ K.
```

The equation does not include the **greenhouse effect**: many gases let the light of the star pass but absorb the heat from the ground, so the surface becomes warmer than the balance alone predicts.
It also does not include the heat from the inside of a planet, which matters for Jupiter, Saturn and Neptune.

```{figure} ../figures/week1/energy_balance.avif
:name: fig:w1-energy-balance
:width: 85%
:align: center

Energy balance of a planet with radius $R$. The planet absorbs light on the area of a disk and emits heat from its whole surface, which is four times larger. Course-original figure ({script}`week1/energy_balance`).
```

For Earth the equilibrium temperature is about 255 K and the mean surface temperature is 288 K, so the greenhouse effect adds about 33 K.
On Venus it adds about 500 K ({numref}`fig:w1-temperatures`).
The clouds of Venus reflect 77 percent of the sunlight, and its equilibrium temperature of 227 K is therefore lower than that of Earth, although Venus is closer to the Sun.
Its surface, however, is at 737 K, which is hot enough to melt lead.
For most exoplanets we know neither the albedo nor the greenhouse effect.
A published equilibrium temperature is thus a calculated number that helps to compare planets, but it does not give the temperature of a surface.
{ref}`Week 5 <week5>` explains how Venus and Earth became so different.

```{figure} ../figures/week1/temperatures.avif
:name: fig:w1-temperatures
:width: 70%
:align: center

Equilibrium temperature and measured surface temperature of Venus, Earth and Mars. The dashed line is the equilibrium temperature of a planet that reflects 30 percent of the light. Course-original figure ({script}`week1/temperatures`).
```

## How to find a planet that we cannot see

In visible light, a star like the Sun is about ten billion times brighter than a planet like Earth next to it.
Almost all known planets were therefore found through their effect on the star, and more than nine of ten with one of two methods.
These two methods are the basis of the whole course.

### Radial velocity: the star moves too

A planet does not move around a fixed star, because both bodies move around their common centre of mass ({numref}`fig:w1-star-moves`).
The star is much heavier, so its circle is much smaller, but it needs the same time for one orbit as the planet.
During one half of this time the star comes toward us, and during the other half it moves away.

```{figure} ../figures/week1/star_moves.avif
:name: fig:w1-star-moves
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
:width: 100%
:align: center

Left: one line in the spectrum of the star at the four times of {numref}`fig:w1-star-moves`. The shift is drawn far too large, and the dashed line marks the wavelength without a motion. Right: the velocity of the star at the same times. A positive velocity points away from us. The numbers are those of the Sun and Jupiter. Course-original figure ({script}`week1/line_to_velocity`).
```

The amplitude $K$ of the velocity curve follows from the law of gravity {cite:p}`Lovis2010`:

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
The best instruments of today reach about 0.3 m/s {cite:p}`Luhn2023`, which is enough for Jupiter but more than three times the effect of Earth.
```

The formula predicts which planets are easy to find: heavy planets, planets with short periods, and planets of stars with a low mass.
The same formula shows why a second Earth is so hard to find: Earth has 318 times less mass than Jupiter, and on an axis that fits the effect of Jupiter, the effect of Earth is almost a flat line ({numref}`fig:w1-earth-jupiter-velocity`).

```{figure} ../figures/week1/earth_jupiter_velocity.avif
:name: fig:w1-earth-jupiter-velocity
:width: 100%
:align: center

Velocity of the Sun caused by Jupiter alone and by Earth alone. Left: both effects during 12 years. Right: Earth during 3 years, with the velocity axis enlarged 100 times. Calculated with Eq. {eq}`eq:w1-rv`. Course-original figure ({script}`week1/earth_jupiter_velocity`).
```

The method has one basic limit.
It measures the product $m_{\rm p}\sin i$ and not the mass itself, because the tilt of the orbit is unknown, and this product is called the **minimum mass**.
A planet seen from the side and a heavier body on a tilted orbit produce exactly the same curve ({numref}`fig:w1-minimum-mass`).
In most cases the difference is small.
The true mass is more than twice the minimum mass only when the tilt is below 30°, because $\sin 30° = 0.5$.
For random directions, we see only about 13 percent of all orbits so nearly from above.
Some cases, however, are extreme.

```{figure} ../figures/week1/minimum_mass.avif
:name: fig:w1-minimum-mass
:width: 100%
:align: center

Three orbits with different tilt that give the same velocity curve. The same minimum mass of 1 Jupiter mass can belong to a planet with 1 or 2 Jupiter masses, or in a rare case to a small star. Not to scale. Course-original figure ({script}`week1/minimum_mass`).
```

The space telescope Gaia measures the positions of stars on the sky, and the motion of a star on the sky shows how strongly the orbit is tilted.
The first Gaia data contained only how much the positions of a star scatter more than expected.
From this scatter, one study estimated the true mass of published planets that had only a minimum mass {cite:p}`Kiefer2021` ({numref}`fig:w1-kiefer-true-mass`).
A body above about 13 Jupiter masses is usually called a brown dwarf and not a planet, and above about 80 Jupiter masses it is a star, because it fuses hydrogen {cite:p}`Hatzes2015`.
The study confirmed 27 bodies as planets, but found seven that are too heavy for a planet and two more that probably are.
For about 200 others the data did not give a clear answer.
One body that is too heavy is 30 Ari B b, which has a minimum mass of 9.9 Jupiter masses but an estimated true mass of about 147, so it is a star.
However, such an indirect estimate can also be wrong: for another of the seven, HIP 65891 b, the newest data of Gaia show a much smaller motion than even the minimum mass would cause {cite:p}`GaiaCollaboration2026`.
(A planet is named after its star with a small letter, and the first one gets the letter b. The capital B in 30 Ari B b marks the second star of a pair.)

<!-- Fig. 13 of Kiefer et al. 2021 -->
```{figure} ../figures/week1/kiefer_2021_true_mass.avif
:name: fig:w1-kiefer-true-mass
:width: 75%
:align: center

True mass, estimated with data of Gaia, against minimum mass from the radial velocity, in Jupiter masses. Only the round points are measured masses, and the arrows are upper limits. For the black symbols Gaia detected a motion of the star, and for the blue ones it did not. A round point far above the diagonal line is a body that is much heavier than its minimum mass. Two of the seven bodies that are too heavy are not shown, and the lowest round point is a body that is only probably too heavy. The green line marks 13.5 Jupiter masses, a common limit between planets and heavier bodies. Reproduced from {cite:t}`Kiefer2021`.
```

### Transit: the planet blocks some light

When we see an orbit almost from the side, the planet passes in front of its star once per orbit, and the star becomes a little fainter for some hours ({numref}`fig:w1-transit-steps`).
This is a **transit**.
The time between two transits is the orbital period, and the depth of the transit tells us how much of the star is covered.

```{figure} ../figures/week1/transit_steps.avif
:name: fig:w1-transit-steps
:width: 90%
:align: center

A planet at five positions in front of its star, and the brightness that we measure at these times. The bottom of the curve is round because the edge of a star looks darker than its centre. The time between points 2 and 4 is the duration of the transit. Course-original figure ({script}`week1/transit_steps`).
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
Earth with 6,371 km blocks 0.0084 percent, or 84 parts per million.
```

Next to a transit of Jupiter, a transit of Earth is invisible ({numref}`fig:w1-transit-depths`).
Telescopes on the ground cannot see it for a star like the Sun, because the air above them changes the brightness of a star by more than these 84 parts per million, and Kepler was built as a space telescope for this reason.

```{figure} ../figures/week1/transit_depths.avif
:name: fig:w1-transit-depths
:width: 100%
:align: center

Transits of Jupiter, Neptune and Earth in front of the Sun. The first three panels have the same axis, and the last panel shows Earth with an axis in parts per million. The number $k$ is the radius of the planet divided by the radius of the star, so $k^2$ is the depth from Eq. {eq}`eq:w1-depth`. In the middle the curves are about a fifth deeper than $k^2$, because the centre of the Sun is brighter than its edge. The darker edge follows a simple law with rounded values that we chose for a star like the Sun. Course-original figure ({script}`week1/transit_depths`).
```

The transit method also needs luck, because we see a transit only when our direction lies in a narrow zone around the plane of the orbit ({numref}`fig:w1-transit-geometry`).
The probability is about the radius of the star divided by the distance of the planet, which for a star like the Sun is about 9 percent for a planet at 0.05 au but only about 0.5 percent at 1 au.
For every transiting planet like Earth there are therefore about 200 others that never pass in front of their star.
The solution is to watch very many stars at once.

```{figure} ../figures/week1/transit_geometry.avif
:name: fig:w1-transit-geometry
:width: 100%
:align: center

Observers in the coloured zone see the transit of the planet. The zone is wide for a planet close to its star and narrow for a distant planet. Not to scale. Course-original figure ({script}`week1/transit_geometry`).
```

The two methods complement each other.
The transit gives the radius and shows that the tilt is close to 90°, so the radial velocity then gives the true mass, and mass and radius together give the density.
Most of what this course says about the composition of planets comes from this combination.

### Signals that are not planets

A dip in the light of a star does not prove a planet, because pairs of stars can produce almost the same signal ({numref}`fig:w1-impostors`).
In a pair of stars, one star may cover just the edge of the other, which causes a small dip with the shape of a V.
A pair of stars that eclipse each other can also stand close to the target star on the sky, and the light of the target then makes their deep eclipse look weak.

```{figure} ../figures/week1/impostors.avif
:name: fig:w1-impostors
:width: 100%
:align: center

A transit of a planet and two pairs of stars that imitate it. Top: what happens on the sky. Bottom: the brightness that we measure. The most frequent case in the calculation of {cite:t}`Fressin2013` for Kepler is not drawn: a larger planet that passes in front of an unseen second star, which forms a pair with the target star. Course-original figure ({script}`week1/impostors`).
```

A signal that looks like a planet is called a **candidate**.
According to one calculation, about 9 percent of all candidates of Kepler and about 18 percent of the candidates of giant size are false {cite:p}`Fressin2013` ({numref}`fig:w1-false-positive-rates`).
However, velocity measurements of giant candidates found about 35 percent for periods below 25 days {cite:p}`Fressin2013`, and later about 55 percent for periods up to 400 days {cite:p}`Santerne2016`.
For candidates of giant size the calculation was thus too low, partly because it left out pairs of stars that cover each other only at the edge.
A rate of false signals is therefore a result with its own assumptions, and it has no meaning without the sample that it belongs to.

```{figure} ../figures/week1/false_positive_rates.avif
:name: fig:w1-false-positive-rates
:width: 70%
:align: center

Calculated fraction of false signals among the planet candidates of Kepler, for five classes of size. The limits between the classes are those of the study and differ a little from the limits in {numref}`fig:w1-period-radius`. Values from Table 1 of {cite:t}`Fressin2013`. The uncertainties are 1 to 4 percentage points, so the difference between planets of Earth size and super-Earths is not certain. The calculation does not include signals that come from noise. Course-original figure ({script}`week1/false_positive_rates`).
```

The star itself can also imitate a planet, and it can hide one.
The surface of a star moves, and it carries **active regions**, where strong magnetic fields produce dark spots and bright patches.
Both change the lines of the spectrum by more than a planet like Earth does.
Simulated surveys that watch Sun-like stars for ten years show how large this problem is {cite:p}`Luhn2023` ({numref}`fig:w1-luhn-noise`).
For a planet like Earth, the changes of the star make the ratio of signal to noise between four and nine times smaller than for a quiet star, depending on the telescopes, and most of this comes from the active regions.
Even the best survey measured only 17 percent of the masses to within 10 percent after ten years, and about a third after 15 years, although all orbits were seen from the side.
Better instruments alone therefore do not solve this problem, and we also have to understand the stars.

<!-- Fig. 6 of Luhn et al. 2023 -->
```{figure} ../figures/week1/luhn_2023_noise.avif
:name: fig:w1-luhn-noise
:width: 95%
:align: center

How well simulated surveys measure the mass of a planet like Earth. Each column is a survey with another telescope design. The horizontal axis is the signal divided by the noise, so good measurements are on the right. Grey (only in the top row): a star without changes. Blue: noise that is new at each measurement. Orange: noise that lasts for some time, as on a real star. Where blue and orange overlap, the bars look brownish grey. The small drawings show the mirrors of the telescopes. Right of the dashed red line the mass is known to 10 percent or better, and the numbers give the share of these planets (in brackets: 20 percent or better). The top row includes all sources of noise, and each lower row only one of them: active regions (AR), rising and sinking gas at the surface (Gran) and vibrations of the star (Osc). Reproduced from {cite:t}`Luhn2023`.
```

Astronomers use different words for how sure they are.
A **validated** planet is a candidate for which every false explanation is very improbable, but whose mass has not been measured.
A **confirmed** planet has a second, independent proof, which is usually its mass, although many lists, such as the NASA Exoplanet Archive, use this word for both.

### The other methods

Three other methods have found fewer confirmed planets, but they reach planets that the first two cannot reach ({numref}`fig:w1-all-methods`).
**Astrometry** measures the motion of the star on the sky, and it gives the true mass.
In **microlensing**, the gravity of a star bends the light of a more distant star, which becomes brighter for some weeks.
A planet of the nearer star can add a short extra peak.
This finds cold planets far away in the Galaxy, but each event happens only once, and it usually gives only the mass compared with the star.
A **direct image** shows the planet itself, and today this works mostly for young, hot giant planets on wide orbits.
{ref}`Week 2 <week2>` explains what the light of a planet tells us.

```{figure} ../figures/week1/all_methods.avif
:name: fig:w1-all-methods
:width: 100%
:align: center

Five methods to find a planet, and the main quantity that each one measures. For the radial velocity, we are beyond the lower edge of the picture. For the direct image, a mask in the camera covers the star. Course-original figure ({script}`week1/all_methods`).
```

## A brief history: from false alarms to thousands of planets

The history of this field begins with errors ({numref}`fig:w1-history-timeline`).
These errors are worth knowing, because the same ones are possible today.

```{figure} ../figures/week1/history_timeline.avif
:name: fig:w1-history-timeline
:width: 100%
:align: center

Claims, doubts and accepted discoveries in the history of exoplanets. The references are in the text. Course-original figure ({script}`week1/history_timeline`).
```

The best known false alarm is **Barnard's star**, one of the nearest stars.
{cite:t}`vandeKamp1963` reported that a small regular motion of this star on the sky showed a planet, and a later analysis repeated the claim.
{cite:t}`Gatewood1973` measured the star again with two other telescopes.
The claimed motion had an amplitude of 0.028 seconds of arc in the analysis of 1969, but Gatewood and Eichhorn found $0.004 \pm 0.003$, which is consistent with no motion at all.
They could only speculate about the cause, for example small changes of the first telescope over the years.
Today four small planets with orbits of a few days are known around Barnard's star, the first since 2024 and the others since 2025 {cite:p}`Christiansen2025`, but they have nothing to do with the old claim.

{cite:t}`Campbell1988` followed 16 stars for six years with a precision of 13 m/s, which was good enough to find planets of several Jupiter masses.
One of their stars, **gamma Cephei**, which is a pair of two stars, showed a small extra signal with a period of about 2.7 years ({numref}`fig:w1-campbell-gamma-cephei`).
They listed it as a probable third body with at least 1.7 Jupiter masses and continued to observe it.
Four years later, however, {cite:t}`Walker1992` found that the activity of the star seemed to change with the same period.
Active regions turn with the star and can change the measured velocity once per rotation.
The authors took the star for a giant, and such a large star can need years for one rotation.
They therefore preferred the rotation as the cause, although a planet was still possible.

<!-- Fig. 5 of Campbell et al. 1988 -->
```{figure} ../figures/week1/campbell_1988_gamma_cephei.avif
:name: fig:w1-campbell-gamma-cephei
:width: 75%
:align: center

An early hint of a planet. Velocity of gamma Cephei against time, after the authors removed the slow change that a second star probably causes. Reproduced from {cite:t}`Campbell1988`.
```

{cite:t}`Hatzes2003` added more years, and with 21 years of data the signal was still there with a period of 906 days, or 2.5 years, while the activity of the star did not follow this period ({numref}`fig:w1-hatzes-gamma-cephei`).
The planet had been in the data all the time.
Its minimum mass is 1.7 Jupiter masses, but the archive now lists a true mass of about 9 Jupiter masses {cite:p}`Christiansen2025`.
Barnard's star and gamma Cephei are thus two sides of the same problem: one claimed planet did not exist, and the other was real but could not be proven at first.
In both cases only independent data gave the answer.

<!-- Hatzes et al. 2003, residual velocities with the orbital solution -->
```{figure} ../figures/week1/hatzes_2003_gamma_cephei.avif
:name: fig:w1-hatzes-gamma-cephei
:width: 80%
:align: center

The same star with 21 years of data. Velocity of gamma Cephei against time, without the motion caused by the second star. The curve is the planet with a period of 906 days and an amplitude of 27.5 m/s. The lower axis is the Julian date (JD), a running count of days, and the upper axis shows the year. The colours are four data sets from two observatories. Reproduced from {cite:t}`Hatzes2003`.
```

The first planets that the community accepted do not even orbit a normal star.
{cite:t}`Wolszczan1992` found them around a **pulsar**, the rotating remnant of a star that exploded, which sends radio pulses with the precision of a clock.
Two planets with at least 3.4 and 2.8 Earth masses move the pulsar forward and back, so the pulses arrive a little early and a little late ({numref}`fig:w1-wolszczan-periods`).
Later data gave true masses of 4.3 and 3.9 Earth masses {cite:p}`Christiansen2025`.
Their orbits take 66.6 and 98.2 days and are almost circles.

<!-- Fig. 3 of Wolszczan and Frail 1992 -->
```{figure} ../figures/week1/wolszczan_1992_periods.avif
:name: fig:w1-wolszczan-periods
:width: 75%
:align: center

The first accepted planets. Period of the pulses of the pulsar PSR 1257+12 against time. The vertical axis shows only the last digits of the period, so the changes are a few hundredths of a nanosecond. The line is a model with two planets. Reproduced from {cite:t}`Wolszczan1992`.
```

In 1995 {cite:t}`Mayor1995` found the first planet around a star like the Sun, **51 Pegasi b** ({numref}`fig:w1-mayor-51-pegasi`).
Its mass is at least about half that of Jupiter, and its orbit takes only 4.2 days.
By the third law of Kepler a short period means a small distance: the planet is at 0.05 au, far inside the orbit of Mercury.
The giant planets of the solar system, however, are far from the Sun and need years for one orbit.
The authors wrote that this orbit was "certainly not predicted by current models of giant planet formation".
Such planets are now called **hot Jupiters**, and {ref}`week 3 <week3>` asks how they came so close to their stars.

<!-- Fig. 4 of Mayor and Queloz 1995 -->
```{figure} ../figures/week1/mayor_1995_51_pegasi.avif
:name: fig:w1-mayor-51-pegasi
:width: 60%
:align: center

Velocity of the star 51 Pegasi against the phase of the orbit: all measurements are folded onto one period of 4.23 days. The amplitude is 59 m/s. Reproduced from {cite:t}`Mayor1995`.
```

Some astronomers still doubted that such signals came from planets {cite:p}`Gray1997`, because a star that pulsates can change its velocity in a similar way.
However, a pulsation would also change the shape of the spectral lines.
The discovery paper had found no such change {cite:p}`Mayor1995`, and by 1998 further studies of these shapes supported the planet {cite:p}`Hatzes2003`.
The direct proof came in September 1999.
Radial velocities had revealed a planet around the star HD 209458 and predicted when it could pass in front of the star, and {cite:t}`Charbonneau2000` saw the star become fainter at two of these times ({numref}`fig:w1-charbonneau-transit`).
{cite:t}`Henry2000` independently observed a part of a transit of the same planet.
The two full transits and the velocities together showed a planet with 0.63 Jupiter masses and 1.27 Jupiter radii, and thus with a density of only about 0.4 g/cm³ {cite:p}`Charbonneau2000`.
No rock and no ice is so light, so the planet has to be a gas giant.
Today the archive lists 0.73 Jupiter masses and 1.39 Jupiter radii {cite:p}`Christiansen2025`, because better data and better values for the star changed both numbers, but not the conclusion.

<!-- Figs. 1 and 2 of Charbonneau et al. 2000 -->
```{figure} ../figures/week1/charbonneau_2000_transit.avif
:name: fig:w1-charbonneau-transit
:width: 100%
:align: center

The first transits of an exoplanet, HD 209458 b, in September 1999. Left: brightness of the star against time for two nights, with the second night shifted down by 0.05. Right: both nights together, with the best model and with models for a slightly smaller and a slightly larger planet (dashed). Time is counted from the middle of the transit. Reproduced from {cite:t}`Charbonneau2000`.
```

The next step was the change from single planets to large samples.
Kepler started on 6 March 2009 and watched about 156,000 stars at the same time, with the goal of finding planets of the size of Earth {cite:p}`Borucki2010`.
Its first five planets had periods of 3 to 5 days, and thousands followed.
Since 2018 the space telescope TESS has searched almost the whole sky for transits, and its stars are 10 to 100 times brighter than those of Kepler {cite:p}`Ricker2015`.
Other telescopes can therefore study its planets in detail.

Astrometry needed more time, because the motion of a star on the sky is tiny, and only 17 of the confirmed planets were found with it.
On 2 December 2026 the fourth data release of Gaia added about 8,200 candidates with less than 30 Jupiter masses {cite:p}`GaiaCollaboration2026`.
About 3,600 of them have less than 13 Jupiter masses, and about 100 were known planets.
{numref}`fig:w1-gaia-candidates` shows 2,110 candidates that are probably planets.
Almost all of these have more than 1 Jupiter mass and are at 1 to 4 au from their star.
Only about 400 confirmed planets with 1 to 13 Jupiter masses are known in this region.
The objects of Gaia, however, are still candidates: a pair of two similar stars can imitate the small motion, and each planet requires a second proof.

```{figure} ../figures/week1/gaia_candidates.avif
:name: fig:w1-gaia-candidates
:width: 85%
:align: center

Mass and distance from the star of the confirmed planets with a measured mass or minimum mass (grey), about half of all known planets, and of the candidates of Gaia that are planets with a probability above 50 percent (gold). For the candidates, the figure shows the lower limit of the mass and leaves out all bodies with a limit above 13 Jupiter masses, which causes the sharp upper edge. Black points: planets of the solar system. Data: {cite:t}`GaiaCollaboration2026` and {cite:t}`Christiansen2025`, 24 December 2026. Course-original figure ({script}`week1/gaia_candidates`).
```

Two more space telescopes will extend the search.
[Roman](https://science.nasa.gov/mission/roman-space-telescope/exoplanets/), which was launched on 30 August 2026, will look for cold planets with microlensing.
[PLATO](https://www.esa.int/missions/about-us/directorates/science/plato), with a launch planned for April 2027, will look for transits of small planets around bright stars like the Sun {cite:p}`Rauer2025`.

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
:width: 85%
:align: center

Radius of the known planets against their orbital period, with the names of the size classes on the right, for the same planets as in {numref}`fig:w1-earth-among-thousands`. The orange points are the planets of the solar system. Neptune size means 3.5 to 8 Earth radii, and the lowest class is below 1.25 Earth radii. The limits between the classes are a convention: 1.75 and 3.5 Earth radii follow {cite:t}`Fulton2017`, who count super-Earths from 1 Earth radius, and other authors use slightly different ones. Values from the NASA Exoplanet Archive {cite:p}`Christiansen2025`, 24 December 2026. Course-original figure ({script}`week1/period_radius`).
```

The names super-Earth and sub-Neptune describe a size and nothing else.
A super-Earth is not a better Earth, and for almost all of them we do not know whether they have land, water or air.
The largest mass of a planet is also a matter of definition.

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
:width: 85%
:align: center

Radius against mass for planets with good data (errors below 25 percent for the mass and 8 percent for the radius), with the planets of the solar system in black. The curves are cold planets of water, rock and iron from {cite:t}`Seager2007`. Planet values from the NASA Exoplanet Archive {cite:p}`Christiansen2025`, 24 December 2026. Course-original figure ({script}`week1/mass_radius`).
```

Mass and radius alone, without any model of the inside, divide 688 planets with good data into three groups {cite:p}`Mueller2024` ({numref}`fig:w1-mueller-groups`).
Below about 4.4 Earth masses the radius grows slowly with the mass, between 4.4 and about 127 Earth masses it grows quickly, and above 127 Earth masses it hardly changes, because the gravity of a gas giant compresses the added gas.
The density also changes its behaviour at a radius of $1.64 \pm 0.05$ Earth radii: it increases with the radius for smaller planets, where gravity compresses similar material, and it decreases for larger ones up to about 7 Earth radii.
This suggests that larger planets contain more light material, but it does not prove the composition of a single planet: a planet between the curves of rock and water can contain much water, or rock with a little hydrogen.
{ref}`Week 6 <week6>` returns to this problem.

<!-- Fig. 1 of Mueller et al. 2024 -->
```{figure} ../figures/week1/muller_2024_groups.avif
:name: fig:w1-mueller-groups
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
:width: 100%
:align: center

Earth in front of the Sun and in front of a star with 0.12 solar radii. Left: the three bodies at the same scale. Right: the two transits, without the darker edge of the star, each with its own unit of time. Course-original figure ({script}`week1/small_star`).
```

The best known example is **TRAPPIST-1** {cite:p}`Gillon2017`, a small star with seven planets that all pass in front of it and have radii between 0.76 and 1.13 Earth radii ({numref}`fig:w1-gillon-trappist`).
The whole system would fit inside the orbit of Mercury, and in size it resembles Jupiter with its moons more than the solar system ({numref}`fig:w1-compact-systems`).

<!-- Fig. 1 of Gillon et al. 2017 -->
```{figure} ../figures/week1/gillon_2017_trappist.avif
:name: fig:w1-gillon-trappist
:width: 80%
:align: center

The seven planets of TRAPPIST-1. Panels a and b: brightness of the star during the observations. The coloured diamonds mark the transits. Panel c: the transits of the planets b to h, where each curve is shifted down so that the curves do not overlap. Panel d: the orbits. The grey ring and the two dashed lines show where liquid water could exist under two different assumptions. Planet h had only one transit in these data, so its orbit was still uncertain. Reproduced from {cite:t}`Gillon2017`.
```

```{figure} ../figures/week1/compact_systems.avif
:name: fig:w1-compact-systems
:width: 100%
:align: center

Distances in three systems: the large moons of Jupiter, the planets of TRAPPIST-1 and the inner solar system. The axis is logarithmic. Values from the NASA Exoplanet Archive {cite:p}`Christiansen2025` and the NASA fact sheets. Course-original figure ({script}`week1/compact_systems`).
```

The star that is nearest to the Sun, **Proxima Centauri**, is also an M dwarf.
It has a planet with a period of 11.2 days, which changes the velocity of the star by only 1.4 m/s {cite:p}`AngladaEscude2016` ({numref}`fig:w1-anglada-proxima`).
This amplitude corresponds to a minimum mass of 1.3 Earth masses, and newer data give a slightly lower value of about 1.1 {cite:p}`Christiansen2025`.
No transit is known, and the radius of the planet is therefore unknown.

<!-- Fig. 2 of Anglada-Escude et al. 2016 -->
```{figure} ../figures/week1/anglada_2016_proxima.avif
:name: fig:w1-anglada-proxima
:width: 75%
:align: center

Velocity of Proxima Centauri against the phase of the orbit of 11.2 days, with data from three sets of observations. The amplitude of the curve is 1.4 m/s. Reproduced from {cite:t}`AngladaEscude2016`.
```

Planets of small stars differ from Earth in one more way.
A planet that is so close to its star is deformed by the gravity of the star.
These deformations are called **tides**, and for an orbit that is almost a circle theory predicts that they change the rotation of the planet until it rotates once per orbit.
This is called **locked rotation** or tidal locking.
The planet then always shows the same side to the star, as the Moon does to Earth, so one side has permanent day and the other permanent night ({numref}`fig:w1-locked-rotation`).
For most planets on such close orbits this is expected, but it has not been measured.
{ref}`Week 7 <week7>` shows what an atmosphere does on such a planet.

```{figure} ../figures/week1/locked_rotation.avif
:name: fig:w1-locked-rotation
:width: 100%
:align: center

Left: a planet without rotation. The orange mark points always in the same direction in space, so it sees the star only for a part of the orbit. Right: a planet with locked rotation. It rotates once per orbit, and the mark always sees the star. Course-original figure ({script}`week1/locked_rotation`).
```

### What the surveys miss

Why does Earth stand alone in {numref}`fig:w1-earth-among-thousands`?
{numref}`fig:w1-survey-limits` shows planets with their distance and mass, coloured by method, and each method covers its own region.
Transits find planets close to the star, radial velocities find heavy planets out to several au, microlensing finds planets at a few au, and direct images find giant planets far outside.
Earth lies outside the main part of all these regions.
Only three planets in this diagram are within a factor of about two of Earth in mass and distance, and all three were found by microlensing.
None of them orbits a star like the Sun: two orbit stars with about a tenth of the mass of the Sun, and the third probably orbits a white dwarf, which is the remnant of a dead star {cite:p}`Zhang2024`.
If every star had a copy of the solar system, most of its planets would escape the surveys of today.

```{figure} ../figures/week1/survey_limits.avif
:name: fig:w1-survey-limits
:width: 85%
:align: center

Known planets with a measured mass or minimum mass against the distance from their star, coloured by the method that found them. These are about half of all known planets, because most transiting planets have no measured mass. The few planets found by other methods and those with only a limit for the mass are not shown. For radial velocity the mass is usually the minimum mass. The dashed lines show the planets that move a star like the Sun by 1 m/s and by 0.1 m/s, and the best instruments of today are between the two. The black points are the planets of the solar system. Values from the NASA Exoplanet Archive {cite:p}`Christiansen2025`, 24 December 2026. Course-original figure ({script}`week1/survey_limits`).
```

This effect is called **detection bias**.
Hot Jupiters, for example, are rare, but they are frequent in the list because they are easy to find.
To count planets correctly, a survey has to know what it misses.
The software of Kepler first searches for signals and then tests each signal automatically.
The team therefore put artificial transits into the data and counted how many of them the software found.
They also turned the real data upside down or changed their order, so that no real transit remained, and counted how often the software still reported a planet {cite:p}`Thompson2018`.
The final catalogue has 4,034 candidates, and for most of them the result of these tests is good ({numref}`fig:w1-thompson-tests`).
At periods of 200 to 500 days, where a planet like Earth would be, the results are much worse.
For weak signals (MES below 10 in the figure) from stars like the Sun, 76.7 percent of the artificial transits that the search had found also pass the automatic test, but only 50.5 percent of the candidates are real signals and not noise.
The figure shows all stars, for which 73.5 percent of the artificial transits pass the test and 37 percent of the candidates are real signals.

<!-- Fig. 8 of Thompson et al. 2018 -->
```{figure} ../figures/week1/thompson_2018_tests.avif
:name: fig:w1-thompson-tests
:width: 100%
:align: center

Tests of the last Kepler catalogue, for all stars. Each panel shows the orbital period against the strength of the signal (MES). Left: percentage of the artificial transits found by the search that also pass the automatic test. Middle: percentage of the false alarms, made from inverted or scrambled data, that the test removes. Right: percentage of the candidates that are not noise. The lower number in each box counts the tested signals (left and middle) or the candidates (right). Reproduced from {cite:t}`Thompson2018`.
```

## How to read a paper in this field

You will read many papers in this course, and a paper about a planet is much easier to read if you ask four questions ({numref}`fig:w1-paper-questions`).
What was measured?
What was assumed?
What was calculated from both?
What would make the result wrong?
Read the conclusion only after you have answered the first three.

```{figure} ../figures/week1/paper_questions.avif
:name: fig:w1-paper-questions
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
:width: 100%
:align: center

Published numbers of Earth-like planets per star, a number that is called $\eta_\oplus$ (eta Earth). Each row is one study, and its definition of an Earth-like planet is on the right. The axis is logarithmic, and the horizontal bars show the errors. In the definitions, $P$ is the orbital period, $R$ the radius and $S$ the received light compared with Earth. HZ is the habitable zone, where liquid water could exist on the surface, and SAG13 is a study group of NASA with its own definition. One study gives two values. Reproduced from {cite:t}`Fernandes2025`.
```

In the first lecture you also choose the paper of your {doc}`talk <../talks>`, and the four questions work for it as well.

## How sure are we?

```{table} Four claims of this week with their evidence.
:name: tab:w1-evidence

| Claim | What was measured | What was assumed | How sure |
|---|---|---|---|
| HD 209458 b is a gas giant that passes in front of its star {cite:p}`Charbonneau2000`. | Two dips in the brightness at the times that the radial velocities had predicted, and the velocity of the star. | The mass and the radius of the star (1.1 solar masses and 1.1 solar radii), which come from models of stars. | **High.** Two independent methods agree, and the density is too low for rock or ice. |
| Most planet candidates of Kepler are real planets {cite:p}`Fressin2013,Thompson2018`. | Repeated dips in the brightness of thousands of stars. | The number of star pairs that imitate a planet, and tests of the software. | **Medium.** The rate of false signals is low for most candidates, but for stars like the Sun about half of the weak signals with long periods can be noise. |
| Planets below about 1.6 Earth radii consist mostly of rock and metal, and most larger planets also contain lighter material {cite:p}`Mueller2024,Seager2007`. | Mass and radius of 688 planets, and a change of the density with radius. | The calculated curves for rock and iron, and that the change is a change of material. | **Medium.** The change is clear, but mass and radius do not give a unique composition. |
| Planets with the size and the orbit of Earth are common around stars like the Sun. This claim is still open {cite:p}`Fernandes2025,Thompson2018`. | A few weak candidates at the limit of Kepler, and many planets that are larger or closer to their star. | That the number of planets changes smoothly toward planets like Earth. | **Low.** The published values differ by more than a factor of 10. |
```

## Where beginners get lost

- **The diagram of known planets is not a map of what exists.** It shows what exists multiplied by what we can detect.
- **The equilibrium temperature is not the temperature of the surface.** It uses an assumed albedo and no greenhouse effect. The equilibrium temperature of Venus is lower than that of Earth, although its surface is far hotter.
- **A planet with locked rotation does rotate.** It rotates exactly once per orbit. Its night side also does not have to be frozen, because an atmosphere can carry heat there.
- **The density of a planet cannot be compared with the density of a stone.** Pressure makes the inside of a planet denser, so only the curve at the same mass is a fair comparison.

## Open questions

- **How many stars like the Sun have a planet with the size and the orbit of Earth?** Start with {cite:t}`Fernandes2025` and {cite:t}`Thompson2018`.
- **Can we measure the mass of a planet like Earth when the motions on the surface of its star are larger than the signal?** Start with {cite:t}`Luhn2023`.
- **Is the order of the solar system, with small planets inside and giant planets outside, common or rare?** {cite:t}`Fulton2021` measured how often giant planets occur at each distance, which is one half of the answer.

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

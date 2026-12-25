---
myst:
  html_meta:
    description: "How planets grow in disks around young stars, how we count the planets that we miss, and what the radius valley means."
---

(week3)=

# Week 3: Planet formation and demographics

How planets form in disks around young stars, and what the observed population of exoplanets tells us about this process.

## Sessions

| Session | Date | Time | Room | Led by |
|---|---|---|---|---|
| Lecture | Tue 23 Feb | 13:00 to 15:00 | 5419.0257 | Tim Lichtenberg |
| Tutorial | Thu 25 Feb | 11:00 to 13:00 | 5419.0257 | Ioannis Panagiotou |
| Discussion | Fri 26 Feb | 11:00 to 13:00 | 5419.0257 | Emeline Decocq, Saphira Brandenberger |

## Materials

| Material | Link |
|---|---|
| Lecture slides | [Slides of week 3 (PDF)](../_static/slides/week3.pdf) |
| Papers for the student talks | Coming soon |
| Worksheet | Coming soon |

```{admonition} Learning goals
:class: tip
After this week you can

- describe a disk around a young star, and explain why its lifetime and its snow line matter for planets,
- follow the steps from dust to a planet, and compare the two models for the growth of Earth with three tests,
- name three routes to a hot Jupiter and an observation that would support each route,
- turn a number of detected planets into a number of planets per star,
- describe the radius valley, and compare the ideas that can explain it.
```

{ref}`Week 1 <week1>` showed which planets we know and how strongly our methods select them, and {ref}`week 2 <week2>` showed how we study their air.
This week asks how these planets formed and how common they really are.
The two questions belong together, because a model of planet formation is only convincing if it produces the planets that exist, and in the right numbers.

## Disks around young stars

Stars form when cold clouds of gas and dust collapse under gravity.
Because the cloud rotates, a part of the material cannot fall directly onto the star and instead forms a flat, rotating **disk** of gas and dust around it.
Planets grow in this disk.
Most of its mass is hydrogen and helium gas.
Even in the cold outer part, only one to two percent is solid material, if the disk has the composition of the Sun {cite:p}`Johansen2009`.
{numref}`fig:w3-time-line` shows the plan of this chapter: planets have to grow while their disk changes and disappears.

```{figure} ../figures/week3/time_line.avif
:name: fig:w3-time-line
:alt: Time line with three bars in which the gas disk fades away between about 3 and 10 million years, giant planets grow within its lifetime, and giant impacts continue beyond 100 million years. Dashed lines mark half of the disks gone at 3 million years and almost all at 6 million years.
:width: 100%
:align: center

Three stages of planet formation on a logarithmic time axis. Giant planets grow before the gas disk is gone, whereas giant impacts, which are collisions between large rocky bodies, go on for much longer. Only the two dashed lines come from data {cite:p}`Haisch2001`, and the rest is a scheme. A bar that fades has no sharp end. Course-original figure ({script}`week3/time_line`).
```

### The disk lives for a few million years

The lifetime of disks follows from a comparison of star clusters with different ages, because the stars of one cluster formed at almost the same time.
Warm dust close to a star emits infrared light, which makes a star with a disk brighter in the infrared than a star without one.
{cite:t}`Haisch2001` counted such stars in six young clusters ({numref}`fig:w3-disk-lifetime`).
In the youngest clusters at least 80 percent of the stars have a disk.
About half of the stars have lost it after 3 million years or less, and almost all of them after about 6 million years.
In distant clusters, however, faint stars are easily missed, and a study of only the nearest clusters finds that half of the small stars keep their disk for 5 to 10 million years {cite:p}`Pfalzner2022`.

```{figure} ../figures/week3/disk_lifetime.avif
:name: fig:w3-disk-lifetime
:alt: Point plot of six star clusters in which the share of stars with a disk falls from about 85 percent at 0.3 million years to about 3 percent at 30 million years.
:width: 70%
:align: center

Percentage of stars with infrared light from warm dust in six young star clusters. The horizontal axis is logarithmic, and the vertical lines show the errors. The shaded zone shows the uncertainty of the age at which almost all disks are gone. The open point is not fully comparable, because only stars heavier than the Sun were observed. Values from {cite:t}`Haisch2001`. Course-original figure ({script}`week3/disk_lifetime`).
```

The age of 6 million years could also be 4 or 8 million years, because the ages of young clusters have large errors.
The method records only the warm dust near the star.
If the gas disappears at about the same time, as we assume, a giant planet has only a few million years to collect it.

### Hot inside, cold outside: the snow line

A disk is hot near its star and cold far away, and this temperature determines which materials are solid.
Rock and metal are solid almost everywhere in the disk, whereas water is a vapour in the inner part and ice in the outer part.
The distance where water starts to freeze is the **snow line**.
In a calculation for a typical disk ({numref}`fig:w3-snow-line`), water freezes at about 135 K and therefore at 1.9 au {cite:p}`Oberg2011`.
Farther out, carbon dioxide freezes near 10 au and carbon monoxide near 41 au.
Each frozen gas adds to the solid material, so more material for planets exists outside the snow line than inside.

```{figure} ../figures/week3/snow_line.avif
:name: fig:w3-snow-line
:alt: Line plot in which the temperature of a disk falls from about 300 kelvin at 0.5 au to about 10 kelvin at 100 au, with coloured zones where water, carbon dioxide and carbon monoxide are ice.
:width: 100%
:align: center

Temperature of a typical disk against the distance from the star, with a logarithmic horizontal axis. The points mark where water, carbon dioxide and carbon monoxide freeze. The words at the top say which solid materials exist in each zone. The arrows show the present distances of Earth and Jupiter. Temperature law and freezing temperatures from {cite:t}`Oberg2011`. Course-original figure ({script}`week3/snow_line`).
```

The same calculation suggests a test for the birthplace of a planet.
Between the distances where water and carbon monoxide freeze, water ice removes oxygen from the gas while the carbon monoxide stays behind.
This gas therefore contains more carbon per oxygen atom than the star.
A giant planet that collects its gas there can keep this ratio.
The spectrum of its atmosphere ({ref}`week 2 <week2>`) can constrain it through gases that contain these atoms, such as water, CO and CO₂.
However, the ratio is only a hint of the birthplace, because icy bodies that fall into the planet later add oxygen again, and the snow lines move when the star and the disk change.

### Disks have rings and gaps

The radio telescope ALMA, an array of antennas in Chile, can see the cold solid grains in a disk.
Its images of 20 disks have a resolution of about 5 au, the distance of Jupiter from the Sun ({numref}`fig:w3-andrews-gallery`).
Narrow bright rings and dark gaps are the most frequent pattern, although some disks show spirals.
{cite:t}`Andrews2018` chose large and bright disks, so the 20 images do not represent disks in general, but in these disks the solid material is not spread smoothly.

<!-- Fig. 3 of Andrews et al. 2018 -->
```{figure} ../figures/week3/andrews_2018_gallery.avif
:name: fig:w3-andrews-gallery
:alt: Grid of 20 radio images of disks, most of them with a bright centre and several with clear bright rings and dark gaps, seen from different angles.
:width: 75%
:align: center

Radio images of 20 disks at a wavelength of 1.25 mm. Bright colours show much emission from solid grains. The white line in each panel is 10 au long, and the small white ellipse shows the resolution. The small spot beside HT Lup is probably the disk of a companion star. Reproduced from {cite:t}`Andrews2018`.
```

## From dust to planets

The grains in a young disk are about one micrometre large, whereas Earth has a diameter of almost 13,000 km.
No single process bridges this range.
{numref}`fig:w3-growth-ladder` shows the steps.

```{figure} ../figures/week3/growth_ladder.avif
:name: fig:w3-growth-ladder
:alt: Staircase of five bars that rises from dust of about one micrometre over pebbles, planetesimals and embryos to planets of ten thousand kilometres and more.
:width: 100%
:align: center

The steps from dust to planets. The vertical axis shows the diameter on a logarithmic scale, and the grey words say which process leads to the next step. Course-original figure ({script}`week3/growth_ladder`).
```

### Sticking, clumping, gravity

Small grains meet slowly and stick because of forces between their surfaces, while their own gravity is far too weak to matter.
This growth stops when the bodies reach a size of millimetres to centimetres, because larger bodies bounce off each other or break.
Bodies of this size are called **pebbles**.

Pebbles do not stay where they form.
The pressure of the gas falls outward and therefore supports the gas against a part of the pull of the star, so the gas orbits a little more slowly than a solid body.
A pebble therefore feels a constant wind from the front, loses energy and moves toward the star, which is called **radial drift**.

The next step, from pebbles to larger bodies, also requires this gas, and we know it mostly from computer simulations ({numref}`fig:w3-johansen-clumps`).
Pebbles that drift as a group drag the gas along with them, feel less wind than single ones and drift more slowly.
Pebbles from farther out therefore catch up with them, and the group becomes denser.
In a simulation with pebbles of a few centimetres, dense clumps appear when the amount of pebbles rises from 1 to 2 percent of the gas {cite:p}`Johansen2009`.
A disk with the composition of the Sun offers only about one percent in pebbles.
Newer simulations, however, form clumps already with 0.4 percent, if the disk has no turbulence and the pebbles have the size that clumps most easily {cite:p}`LiYoudin2021`.
In the simulation of {cite:t}`Johansen2009`, the clumps then collapse under their own gravity, and each contains enough mass for a **planetesimal**, a solid building block of planets, which here has a radius of about 100 to 200 km.

<!-- Figs. 1 and 3 of Johansen et al. 2009 -->
```{figure} ../figures/week3/johansen_2009_clumps.avif
:name: fig:w3-johansen-clumps
:alt: Coloured maps of a simulation in which pebbles stay evenly spread at 1 percent, but collect in bright bands and dense clumps at 2 and 3 percent. Two views from above then show separate round clumps after gravity between the pebbles is switched on.
:width: 100%
:align: center

Simulation of pebbles in a small piece of a disk. Bright colours show many pebbles, per volume ($\rho$) or per area ($\Sigma$). Left: 1, 2 and 3 percent of pebbles compared with the gas ($Z_{\rm p}$), seen from the side (top) and as bands that form with time $t$ (bottom). Right: the simulation with 2 percent from above, at the time $\Delta t$ after gravity between the pebbles is switched on. The white frames enlarge the clumps. The axes point away from the star ($x$), along the orbit ($y$) and out of the disk ($z$), in units of the thickness of the gas disk $H_{\rm g}$, and $T_{\rm orb}$ is one orbit. Reproduced from {cite:t}`Johansen2009`.
```

Once planetesimals exist, gravity controls the growth.
Planetesimals collide and grow to **embryos**, which are bodies with a mass between that of the Moon and that of Mars.
A large solid body that can later hold much gas is also called a **core**, and it can grow in two ways ({numref}`fig:w3-two-ways`).
In the first way it collides with planetesimals, which are few and fast, so most of them fly past.
In the second way, which is called **pebble accretion**, the gas slows a pebble that passes near the core until it falls onto the core.
The core collects material from a much wider area.
At 5 au, this growth requires a starting body of about 0.003 Earth masses.
The pebbles must also have sunk into a thin layer in the middle of the disk, where they have about as much mass as the gas.
Under these conditions, the core grows in calculations about 1000 times faster with pebbles than with planetesimals of about one kilometre {cite:p}`Lambrechts2012`.

```{figure} ../figures/week3/two_ways.avif
:name: fig:w3-two-ways
:alt: Two sketches of paths near a core, in which only one of five planetesimals hits the core, whereas many pebbles from a wide area bend toward it and fall onto it.
:width: 100%
:align: center

Two ways to grow a core, seen from the core. Left: gravity alone brings only one of five large planetesimals to the core. Right: gas slows small pebbles, and the core captures them from a wide area. Coloured paths end on the core, and grey paths pass. The real difference is much larger than drawn, and the sizes are not to scale. Course-original figure ({script}`week3/two_ways`).
```

### Giant planets: a race against the end of the disk

Jupiter consists mostly of hydrogen and helium, and this gas must come from the disk.
The main idea for its origin is **core accretion**, in which a solid core grows first and then attracts gas.
At the beginning, the envelope of gas around the core is thin and hot, and it can only grow while it loses heat, because it then shrinks and makes room for more gas.
When the envelope becomes about as heavy as the core, its own gravity attracts more gas, and the planet takes up gas faster and faster {cite:p}`Lambrechts2012`.
Solid bodies that still fall onto the core heat the envelope and delay its growth.
Without them, the growth time depends strongly on the mass of the core, as a fit to calculated models shows {cite:p}`Ikoma2000`:

```{math}
:label: eq:w3-gas-time
\tau_{\rm g} \sim 10^{8} \left(\frac{M_{\rm core}}{M_\oplus}\right)^{-2.5} \left(\frac{\kappa_{\rm gr}}{1\ {\rm cm^2\,g^{-1}}}\right)\ {\rm yr}
```

Here $\tau_{\rm g}$ is the characteristic growth time of the envelope, $M_{\rm core}$ the mass of the core and $M_\oplus$ the mass of Earth.
The full time until the envelope is as heavy as the core is two to three times longer.
We use three times $\tau_{\rm g}$, as {cite:t}`Ikoma2000` do.
The symbol $\kappa_{\rm gr}$ is the **opacity** of the dust grains in the envelope, which describes how strongly the dust keeps the heat inside.

```{admonition} Example in numbers
:class: note
With an opacity of 1 cm²/g, the growth time $\tau_{\rm g}$ is 0.3 million years for a core of 10 Earth masses, 1.8 million years for 5 Earth masses, and 100 million years for 1 Earth mass.
The full times are therefore about 1, 5 and 300 million years.
If the envelope contains little dust and the opacity is only 0.01 cm²/g, all times become 100 times shorter.
```

Even when the envelope contains much dust, a core of about 10 Earth masses can become a giant planet within the lifetime of the disk ({numref}`fig:w3-gas-race`), whereas a core with the mass of Earth is far too slow.
With little dust, even such a small core could become a giant, which raises the question why most small planets did not.
The core itself must also grow in time, but its growth by collisions with planetesimals alone probably takes more than 10 million years beyond 5 au {cite:p}`Lambrechts2012`.
Pebbles are faster, and their supply ends by itself: a heavy core opens a gap in the disk that holds them back, and then its envelope can cool and collapse {cite:p}`Lambrechts2014`.

```{figure} ../figures/week3/gas_race.avif
:name: fig:w3-gas-race
:alt: Line plot in which the time to collect gas falls steeply with the mass of the core and drops below the lifetime of disks at about 6 Earth masses if the envelope contains much dust. With little dust it is never longer than this lifetime.
:width: 70%
:align: center

Time in which a core that has stopped growing collects a massive gas envelope, against the mass of the core. The lines show three times the growth time of Eq. {eq}`eq:w3-gas-time` for a grain opacity of 1 cm²/g (solid) and 0.01 cm²/g (dashed), and the points show three times the growth time of single models with 1 cm²/g {cite:p}`Ikoma2000`, which differ from the simple fit by up to a factor of about two. The grey band shows the lifetime of disks, 3 to 6 million years {cite:p}`Haisch2001`. Course-original figure ({script}`week3/gas_race`).
```

One young system shows a giant planet inside its disk.
The star WISPIT 2 is about 5 million years old, and the planet WISPIT 2b orbits at about 57 au in a gap of its disk ({numref}`fig:w3-wispit`) {cite:p}`vanCapelleveen2025`.
Its brightness, compared with models of young planets, suggests about five Jupiter masses.
A heavy planet pushes gas and dust away from its orbit, and the width of the gap is consistent with this mass, although it allows any mass from about 0.5 to 16 Jupiter masses.
Radio data show a gap in the gas at the same orbit, and the disk has a second giant planet, WISPIT 2c, at about 15 au {cite:p}`Benisty2026`.

<!-- Fig. 1 of van Capelleveen et al. 2025 -->
```{figure} ../figures/week3/vancapelleveen_2025_wispit.avif
:name: fig:w3-wispit
:alt: Infrared image of a disk with a bright inner ring, a dark gap and a wide bright outer ring, and a faint planet in the gap that is marked by an arrow.
:width: 55%
:align: center

The disk around the young star WISPIT 2 in the near infrared (camera SPHERE/IRDIS, bands H and K). Dust reflects the light of the star, shown in polarised light. The planet WISPIT 2b, the faint point in the dark gap, glows by its own heat and is shown in total light. A mask in the centre blocks the star. The white line is one arcsecond, or 134 au. Reproduced from {cite:t}`vanCapelleveen2025`.
```

Core accretion makes a prediction that surveys can test.
A star with more metals, the elements heavier than helium ({ref}`week 2 <week2>`), had a disk with more solid material.
The cores in this disk should therefore grow faster, and more of them should become giant planets in time.
A comparison of 850 stars shows this trend ({numref}`fig:w3-fischer-metals`) {cite:p}`Fischer2005`.
Taken together, fewer than 3 percent of the stars with fewer metals than the Sun have a detected giant planet with a period below four years.
Among the stars with more than twice the metals of the Sun, 25 percent have one.
The smallest planets do not follow this trend: planets of 1 to 1.7 Earth radii with periods of 10 to 100 days are equally common around stars with few and with many metals {cite:p}`Petigura2018`.

<!-- Fig. 5 of Fischer & Valenti 2005 -->
```{figure} ../figures/week3/fischer_2005_metals.avif
:name: fig:w3-fischer-metals
:alt: Bar chart in which the share of stars with a giant planet stays below 5 percent up to the iron content of the Sun and rises to more than 25 percent for the most iron-rich stars.
:width: 65%
:align: center

Percentage of stars with a known giant planet against the iron content of the star. The horizontal axis, [Fe/H], is the logarithm of the iron content compared with the Sun: 0 is the Sun, and 0.3 means two times its iron. The vertical lines show the errors, and the curve is a fit. Only planets with periods below four years and a velocity amplitude above 30 m/s count. Reproduced from {cite:t}`Fischer2005`.
```

### Earth and the Moon: two models, three tests

Earth is the planet that we can study best, but its origin is disputed.
Two models are discussed at the moment.
Both start with dust and include a late impact that formed the Moon, but they differ in what happens between these two points ({numref}`fig:w3-earth-growth`).

In the **collision model**, planetesimals grow to many embryos while the gas disk exists.
After the gas is gone, the orbits of the embryos cross and the embryos hit each other in **giant impacts**, which are collisions between bodies as large as embryos or planets.
In 16 computer simulations, this last stage started with about 150 embryos and mostly ended with three or four rocky planets {cite:p}`Chambers2001`.
In the median of these simulations, the model planet that resembles Earth reached half of its mass after 20 million years and 90 percent after 54 million years.
This slow growth agrees with a radioactive clock in the rocks (test 1).
However, the model planets at the place of Mars are usually too heavy, unless the solid material of the inner planets starts in a narrow ring between 0.7 and 1 au {cite:p}`Hansen2009`.

In the **pebble model**, Earth grows mostly from pebbles that drift inward while the gas is still there.
In one calculation, Earth has 60 percent of its mass when the gas disk ends after 5 million years {cite:p}`Johansen2021`.
Later a planet called Theia, with 40 percent of the mass of Earth, collides with Earth.
The model offers a reason why the rocks of Earth and Moon are so similar: Earth and Theia grew from the same stream of pebbles.
A difficulty of this model is its fast start, which fits the rocks only if the late impact mixed iron and rock very well (test 1).

```{figure} ../figures/week3/earth_growth.avif
:name: fig:w3-earth-growth
:alt: Step plot of the growing mass of Earth, with many small steps over about 75 million years for collisions, and a fast rise to 60 percent followed by one late step for pebbles.
:width: 100%
:align: center

Growth of Earth in the collision model (solid line) and in the pebble model (dashed line). The circles are medians of 16 simulations {cite:p}`Chambers2001`, the square is the mass at the end of the gas disk {cite:p}`Johansen2021`, and the lines between them are a sketch. The collision simulations start with finished embryos and without gas, and their time counts from that start, so the grey band belongs only to the pebble model. The dashed line ends above 100 percent only to stay visible. Course-original figure ({script}`week3/earth_growth`).
```

The late impact is part of both models because it explains the Moon ({numref}`fig:w3-moon-impact`).
In simulations of such an impact, a body with the mass of Mars hits the young Earth at an angle {cite:p}`Canup2001`.
About one day later hot material orbits Earth, from which the Moon can form.
The simulations searched for impacts that match the mass of the Moon and the spin of the system of Earth and Moon, and the successful ones also explain the small amount of iron in the Moon.
In these impacts, 60 to 74 percent of the orbiting material comes from the body that hit Earth.
This share is a problem if that body formed in another part of the disk, because the rocks of Earth and Moon are almost the same {cite:p}`Johansen2021`.
The pebble model requires a different impact, because its Theia has about four times the mass of Mars.

```{figure} ../figures/week3/moon_impact.avif
:name: fig:w3-moon-impact
:alt: Four drawings in a row that show a small body near the young Earth, the oblique impact with debris, a hot Earth with a ring of material, and Earth with the Moon.
:width: 100%
:align: center

Four steps from a giant impact to the Moon. The first three steps follow the simulations of {cite:t}`Canup2001`, and the last step was not part of them. The planets have their correct relative sizes, but the distances are not to scale. Dark red marks hot rock, and the orange ring is hot material that comes mostly from the body that hit Earth. Course-original figure ({script}`week3/moon_impact`).
```

{numref}`fig:w3-two-models` compares the predictions of the two models with the evidence from rocks and meteorites.

**Test 1: how long did Earth grow?**
The collision model predicts tens of millions of years, and the pebble model predicts 5 million years followed by one impact.
A radioactive clock can measure the difference with **isotopes**, which are atoms of one element with different masses.
The isotope hafnium-182 stays in rock and decays with a half-life of 8.9 million years to tungsten-182, whereas tungsten prefers the iron core, which here means only the metal centre of a planet.
If this core forms early, much hafnium-182 is still left in the mantle, the thick layer of rock around it, and later becomes tungsten-182 there.
A larger share of the tungsten in the mantle is then tungsten-182 than in primitive meteorites, which have hardly changed since the solar system formed.
For Earth this excess is only about 2 parts in 10,000, which slow growth can explain directly.
A planet that grows fast also forms its core early, and growth within 5 million years alone would lead to 10 to 20 parts.
Fast growth can still explain the small excess if the iron of Theia mixed thoroughly with the mantle and exchanged tungsten with it, because the tungsten in this iron contains less tungsten-182 {cite:p}`Morbidelli2025`.

**Test 2: where did the material come from?**
Meteorites fall into two groups with small differences in their isotopes, of which one probably formed in the inner disk and the other in the outer disk.
The collision model predicts that Earth grew mostly from the inner disk, whereas the pebble model allows a large part from the outer disk and is tuned to give about 40 percent.
However, the published estimates of this share range from about 4 to 43 percent {cite:p}`Morbidelli2025,Johansen2021`.
Calcium, titanium and chromium allow the high values, whereas zinc and iron point to the low values.

Before the newest data, iron was a main argument for pebbles, because the mantle of Earth has the same share of iron-54 as the CI chondrites, primitive meteorites that probably resemble the pebbles of the outer disk.
However, new measurements show that mantle and chondrites differ in iron-58.
{cite:t}`Hopp2026` conclude that the iron in the mantle comes almost only from the inner disk.
This single study, which shares an author with {cite:t}`Morbidelli2025`, supports the collision model in the second test.
Its evidence is limited, because iron in the mantle records only about the second half of the growth of Earth, and much of it must come from a material that no known meteorite represents.

**Test 3: how many giant impacts were there?**
The collision model predicts several giant impacts, whereas the pebble model predicts one.
The Moon is evidence for at least one.
An indirect argument points to at least two.
Helium dissolves in molten rock more easily than neon, so the ratio of helium to neon in the mantle rises each time that an impact melts the mantle and removes the air.
One such event cannot explain the measured ratio {cite:p}`Morbidelli2025`.

```{figure} ../figures/week3/two_models.avif
:name: fig:w3-two-models
:alt: Table of three tests. Growth time: tens of millions of years for collisions, 5 million years and one impact for pebbles, and the rocks allow both. Material from the outer disk: little against about 40 percent, with estimates from 4 to 43 percent. Giant impacts: several against one, with evidence for at least one or two.
:width: 100%
:align: center

Two models for the growth of Earth and three tests. The two coloured columns show the values of each model, and the grey column shows what rocks and meteorites say. Values from {cite:t}`Morbidelli2025`, {cite:t}`Johansen2021`, {cite:t}`Canup2001` and {cite:t}`Hopp2026`. Course-original figure ({script}`week3/two_models`).
```

The debate is open.
{cite:t}`Johansen2021` conclude that pebbles can explain the masses and orbits of Venus, Earth and Mars, and roughly the isotopes of Earth and Mars, whereas {cite:t}`Morbidelli2025` conclude that collisions explain the data better.
The first test would tell us more if we knew how large Theia was and how well its iron mixed with the mantle, but published studies disagree about this mixing {cite:p}`Morbidelli2025`.
A mixture is also possible, for example embryos that grow from pebbles and collide afterwards.
The answer also matters for exoplanets.
A planet that grows from pebbles gains most of its mass while the gas is still there, so it can keep an envelope of this gas.
A planet that grows as slowly as Earth in the collision model gains most of its mass after the gas is gone.

## Planets move

The gravity of a planet produces waves in the gas disk, and these waves pull back on the planet and change its orbit.
This is called **migration**.
The planet often moves toward the star, but direction and speed depend strongly on the disk {cite:p}`Dawson2018`.
Therefore, we do not always see a planet at its birthplace.

The question is best studied for the hot Jupiter, a giant planet with an orbit of only a few days ({ref}`week 1 <week1>`).
About one percent of the stars like the Sun have one.
Three routes to such an orbit are discussed ({numref}`fig:w3-hot-jupiter-routes`) {cite:p}`Dawson2018`.

The first route is formation close to the star, which requires an unusual amount of solid material there and would be supported by small planets next to the giant.
The second route is migration through the disk, in which several planets can move together.
These planets often end in an **orbital resonance**, which means that their periods have a simple ratio such as 2 : 1, so a neighbour in resonance would support this route.
The third route starts far from the star, where another planet or a star disturbs the giant until its orbit is very long and narrow.
Each time the giant passes close to the star, tides ({ref}`week 1 <week1>`) take energy from the orbit, which shrinks and becomes round.
For example, a hot Jupiter at 0.04 au today could once have had an orbit with a mean distance of 2 au and an eccentricity of 0.99.
The eccentricity is 0 for a circle and close to 1 for a very long and narrow orbit.
Some hot Jupiters still have an eccentricity of 0.2 to 0.6, which supports this route.
However, the data of Kepler contain fewer giants on extremely long and narrow orbits than this route predicts {cite:p}`Dawson2018`.

```{figure} ../figures/week3/hot_jupiter_routes.avif
:name: fig:w3-hot-jupiter-routes
:alt: Three sketches of a star with a giant planet that forms close to the star, spirals inward through the disk, or arrives on a long orbit that shrinks to a small circle.
:width: 100%
:align: center

Three routes to a hot Jupiter, seen from above. Open circles show where the giant starts, and filled circles show the hot Jupiter. The brown area is the gas disk, and the dashed ellipses show how tides shrink the orbit. The text below each sketch names one observation that would support the route. Not to scale. Based on the review of {cite:t}`Dawson2018`. Course-original figure ({script}`week3/hot_jupiter_routes`).
```

No single route explains all hot Jupiters.
One review argues that at least two of them are common: the arrival on a long and narrow orbit, and one of the other two {cite:p}`Dawson2018`.

## Which planets are common?

### From detections to planets

A list of detected planets is not a census, because each method finds some planets more easily than others, which {ref}`week 1 <week1>` called detection bias.
Most planets never pass in front of their star, and many of those that do are too small to be seen.
The solution is to let each detected planet stand for all similar planets that the survey missed ({numref}`fig:w3-correction-steps`).
The result is the **occurrence rate**, the mean number of planets per star.

```{figure} ../figures/week3/correction_steps.avif
:name: fig:w3-correction-steps
:alt: Three square fields of 100 dots each, in which the number of marked planets grows from 2 found planets to 40 and then to 50 after two corrections.
:width: 100%
:align: center

An invented survey of 100 stars with at most one planet each. Left: the survey finds two planets (circles). Middle: only 1 of 20 orbits is seen from the side, so that we see a transit, so 40 planets are needed (new ones as triangles). Right: the signal is strong enough at only 4 of 5 stars, so 50 planets are needed (new ones as squares). Course-original figure ({script}`week3/correction_steps`).
```

For the first data of Kepler, this number was calculated as {cite:p}`Howard2012`:

```{math}
:label: eq:w3-occurrence
f = \sum_{j=1}^{n_{\rm det}} \frac{1}{p_j\, n_{\star,j}}, \qquad p_j \simeq \frac{R_\star}{a_j}
```

Here $f$ is the number of planets per star, and the sum includes all $n_{\rm det}$ detected planets.
The number $p_j$ is the chance that planet $j$ transits, which is about the radius of the star $R_\star$ divided by the distance $a_j$ of the planet.
The number $n_{\star,j}$ counts the stars of the survey around which this planet would have been visible.

```{admonition} Example in numbers
:class: note
An invented survey watches 10,000 stars like the Sun and finds 40 planets with a period of 10 days, which would be visible around 8,000 of the stars.
Their distance is 0.091 au, so the chance of a transit is 5.1 percent.
The result is $f = 40 / (0.051 \times 8000) = 0.098$ planets per star, whereas the simple ratio 40/10,000 is too low by a factor of 24.
At 1 au, the chance of a transit alone makes one detected planet stand for about 215 planets.
```

{cite:t}`Howard2012` counted planets with periods below 50 days around 58,041 stars similar to the Sun ({numref}`fig:w3-size-groups`).
After the correction for missed planets, the result is 0.130 planets per star with 2 to 4 Earth radii, but only 0.013 with 8 to 32 Earth radii.
Close to these stars, small planets are therefore about ten times more common than giant planets.
A later study with more data and better stellar radii found about twice as many planets of 2 to 4 Earth radii within the same 50 days, 0.25 per star {cite:p}`Fulton2017`, which shows how much such a number depends on the data.
Compared with this first Kepler count, radial velocities give a similar number of small planets but more than twice as many hot Jupiters, a difference that {cite:t}`Howard2012` could not explain.

```{figure} ../figures/week3/size_groups.avif
:name: fig:w3-size-groups
:alt: Bar chart with 0.130 planets per star for 2 to 4 Earth radii, 0.023 for 4 to 8 Earth radii and 0.013 for 8 to 32 Earth radii.
:width: 65%
:align: center

Number of planets per star with periods below 50 days, for three groups of planet radius. The vertical lines show the errors. Values from {cite:t}`Howard2012`. Course-original figure ({script}`week3/size_groups`).
```

### Two groups of small planets

A finer division by size requires precise radii, and the radius of a planet is only as good as the radius of its star.
{cite:t}`Fulton2017` therefore measured spectra of the stars of 2025 Kepler planets, of which 900, all around stars similar to the Sun, passed all quality tests ({numref}`fig:w3-fulton-valley`).
The distribution has two peaks, at about 1.3 and 2.4 Earth radii.
Between them, from about 1.5 to 2 Earth radii, the number of planets drops by at least a factor of two.
This lack of planets is called the **radius valley**, and it separates the super-Earths from the sub-Neptunes of {ref}`week 1 <week1>`.

<!-- Fig. 7, top panel, of Fulton et al. 2017 -->
```{figure} ../figures/week3/fulton_2017_valley.avif
:name: fig:w3-fulton-valley
:alt: Histogram of planet sizes with one peak near 1.3 and a higher peak near 2.4 Earth radii, a clear dip between them, and very few planets above 4 Earth radii.
:width: 75%
:align: center

Number of planets per star with periods below 100 days against their radius on a logarithmic axis, corrected for missed planets. The radius valley is the minimum near 1.7 Earth radii. The vertical lines show the errors, and the short bar shows the typical error of a radius. The light grey part is uncertain, because Kepler misses many of the smallest planets. Reproduced from {cite:t}`Fulton2017`.
```

An independent method, which measures the radii of the stars from their vibrations, finds the same valley for 117 known Kepler planets around bright stars similar to the Sun {cite:p}`VanEylen2018`.
In one explanation, planets above the valley keep an envelope of hydrogen, which makes them larger, whereas those below it have lost theirs.

The position of the valley depends on the period: its radius changes as the period to the power of about −0.09, so it falls toward longer periods ({numref}`fig:w3-valley-slope`).
Although the change is small, its direction distinguishes between explanations.
Rocky planets that form late, after the gas is gone, would produce a valley that rises with the period, because more solid material is available farther out {cite:p}`VanEylen2018`.
A falling valley is consistent with planets that lost their hydrogen because of the light of the star ({ref}`week 4 <week4>`): farther out this light is weaker, and only smaller planets lose their hydrogen {cite:p}`VanEylen2018`.

```{figure} ../figures/week3/valley_slope.avif
:name: fig:w3-valley-slope
:alt: Scatter plot of radius against orbital period, in which the solid line of the measured valley falls toward longer periods, whereas the dashed line for planets that formed late without gas rises.
:width: 80%
:align: center

Radius against period for 106 of the 117 planets of {cite:t}`VanEylen2018`, on logarithmic axes. The other eleven are larger than 6.5 Earth radii. The symbols only show if a planet lies above (circles) or below (triangles) the measured valley (solid line). The dashed line shows the slope that is predicted for rocky planets that form late without gas, and its height is chosen so that the lines cross at 10 days. Course-original figure ({script}`week3/valley_slope`).
```

The valley itself is measured, whereas its cause is inferred from models.
Gas loss that is driven by the light of the star is one explanation, and the section {ref}`Born with hydrogen or born with water? <week3-water>` shows another one that does not depend on this light.

### Peas in a pod

The planets of one star are not a random mixture.
{cite:t}`Weiss2018` studied 355 systems with 909 planets and found that neighbours have similar sizes, like peas in a pod.
{numref}`fig:w3-peas` shows 19 systems, in which the radii of two neighbours typically differ by a factor of about 1.3.
The ratios of neighbouring periods in one system also tend to be similar.
Kepler-90 is an exception in size, with small planets inside and giant planets outside, like the solar system.

```{figure} ../figures/week3/peas_in_a_pod.avif
:name: fig:w3-peas
:alt: Rows of dots for 19 planetary systems and the inner solar system, in which most neighbouring dots have a similar size and nearly all planets orbit closer than 1 au.
:width: 100%
:align: center

The 19 Kepler systems with at least five transiting planets of known radius and distance, sorted by the mean radius of their planets. Each row is one system, and the diameter of a dot is proportional to the radius of the planet. The last row shows Mercury, Venus, Earth and Mars. Idea from {cite:t}`Weiss2018`, values from the NASA Exoplanet Archive {cite:p}`Christiansen2025`, 24 December 2026. Course-original figure ({script}`week3/peas_in_a_pod`).
```

In our inner solar system, the largest planet has 2.6 times the radius of the smallest one, which is also the typical value for the 19 systems.
However, its planets orbit at larger distances: even Mercury is farther from its star than about nine of ten planets in the figure.
Kepler would have missed most planets that are as small and as distant as ours, so we do not know yet how unusual our system is.

### How common is a Jupiter?

The transit method says little about planets far from their star, whereas radial velocities over decades can find them.
One survey followed 719 stars for three decades and counted planets with a minimum mass above 30 Earth masses, or about 0.1 Jupiter masses, as giants {cite:p}`Fulton2021`.
Giant planets are most common between 1 and 10 au, near and outside the snow line.
However, only about 14 giant planets exist per 100 stars between 2 and 8 au, and between 8 and 32 au about 9 ({numref}`fig:w3-jupiter-rate`).
Planets at the distance of Jupiter are therefore not rare, but most stars do not have one.

The new catalogue of Gaia ({ref}`week 1 <week1>`) allows an independent count.
Between 1 and 4 au, a first simple estimate leads to about 2 giants of 1 to 20 Jupiter masses per 100 stars, whereas a recent study with radial velocities found about 5 {cite:p}`GaiaCollaboration2026`.
However, the two methods observe different kinds of stars, and Gaia can miss planets in systems with several giants.
The Gaia team therefore does not yet conclude that giants are rarer than we thought.

```{figure} ../figures/week3/jupiter_rate.avif
:name: fig:w3-jupiter-rate
:alt: Bar chart with 14.1 giant planets per 100 stars between 2 and 8 au, where Jupiter is, and 8.9 between 8 and 32 au, where Saturn is.
:width: 70%
:align: center

Giant planets per 100 stars in two ranges of distance. The horizontal axis is logarithmic. The vertical lines show the errors. The data suggest a decrease toward the outside, but for these two ranges its significance is only 1.5 standard deviations. The orange marks show the distances of Jupiter and Saturn. Values from {cite:t}`Fulton2021`. Course-original figure ({script}`week3/jupiter_rate`).
```

(week3-water)=
## Born with hydrogen or born with water?

Super-Earths and sub-Neptunes are the most common planets that we know close to their stars, but the inside of the sub-Neptunes is unknown.
A sub-Neptune can be a body of rock and iron with a light envelope of hydrogen, or a mixture of rock and much water.
Both kinds can have the same mass and the same radius ({numref}`fig:w3-same-size`), so these two measurements cannot separate them.

```{figure} ../figures/week3/same_size.avif
:name: fig:w3-same-size
:alt: Two planets of the same size cut open, one with a large rocky core under a hydrogen layer, born inside the snow line, the other with a smaller rocky core under a thick water layer, born outside the snow line.
:width: 100%
:align: center

Two sub-Neptunes with the same mass and the same radius of about 2.4 Earth radii. Left: rock and iron with a light envelope of hydrogen, born inside the snow line. Right: a smaller core of rock and iron with a thick layer of water, born outside the snow line and moved inward. The thickness of the layers is a sketch. Course-original figure ({script}`week3/same_size`).
```

Two ideas about their history are discussed.
In the first idea, small planets are born close to the star with a rocky core and an envelope of hydrogen, and those that lose the hydrogen become super-Earths.
In the second idea, many sub-Neptunes form outside the snow line, where about half of the solid material can be ice, and then migrate inward.
Simulations of many systems, from the disk to the final orbits, test this second idea against the observed planets {cite:p}`Izidoro2022`.
In these simulations all planets start with a little hydrogen, and late giant impacts are common and remove much of it.
Only a mixture of rocky and water-rich planets then has a radius valley, whereas a population of only one kind has a single peak.
In this model the light of the star is therefore not required for the valley.
{cite:t}`VanEylen2018` interpret the valley differently: because it is so clear and lies where models with rocky cores predict it, they argue that the planets did not come from outside the snow line.

A new survey of stars smaller than the Sun adds an argument for water.
It contains 8,134 M dwarfs ({ref}`week 1 <week1>`), all below 0.4 solar masses, and 77 planet candidates with periods below 30 days {cite:p}`Gillis2026`.
Around these stars the valley disappears: the distribution has one peak, at 1.25 Earth radii, and super-Earths are about 5.5 times more common than sub-Neptunes.
The authors see this as support for sub-Neptunes with much water, because models with such planets predict that the valley fades toward small stars.
However, this is one survey, and only measured masses and atmospheres can confirm the water.
Even then its origin stays open, because hydrogen and magma can also make water ({ref}`week 5 <week5>`).

Very young planets could decide between the two ideas.
A young planet is hot, and hot hydrogen expands much more than hot steam because its molecules are much lighter.
In calculations, the model planet with hydrogen has about 4.3 Earth radii at an age of 10 million years, whereas the one with water has only 2.3 ({numref}`fig:w3-young-planets`) {cite:p}`Rogers2025b`.
After about one billion years their sizes are almost equal.
One survey with the satellite TESS found 14 planets younger than 40 million years, while the hydrogen model predicts about 15 detections for this survey and the water model about 3.
This result is a first hint for hydrogen, although the number of planets is still small and the hydrogen model predicts too many of them with short periods.

```{figure} ../figures/week3/young_planets.avif
:name: fig:w3-young-planets
:alt: Line plot in which the radius of a planet with hydrogen shrinks from about 10 to 2.3 Earth radii within a few billion years, whereas a planet with water stays near 2.3 Earth radii.
:width: 70%
:align: center

Calculated radius of two sub-Neptunes against their age, on a logarithmic axis. The solid line is rock with a hydrogen envelope, and the dashed line is rock with much water and an atmosphere of steam. Both have a core of 6 Earth masses and a period of 10 days. The shaded zone shows ages below 40 million years. Curves read from the simple models in Fig. 2 of {cite:t}`Rogers2025b`. Course-original figure ({script}`week3/young_planets`).
```

## How sure are we?

```{table} Four claims of this week with their evidence.
:name: tab:w3-evidence

| Claim | What was measured | What was assumed | How sure |
|---|---|---|---|
| Most disks are gone after a few million years, so giant planets must collect their gas early {cite:p}`Haisch2001,vanCapelleveen2025`. | The percentage of stars with infrared light from warm dust, in clusters of different ages. It falls from 80 percent or more to about 12 percent at 5 million years. | The ages of the clusters are correct, and the gas disappears at about the same time as the warm dust. | **High.** The trend is large and appears in six clusters, and we see giant planets inside disks. The exact lifetime is less sure. |
| Close to stars like the Sun, planets of 2 to 4 Earth radii are about ten times more common than giant planets {cite:p}`Howard2012`. | Transits in front of the stars of Kepler. After the correction, 0.130 and 0.013 planets per star with periods below 50 days. | The orbits point in random directions, the sensitivity of the survey is known, and most candidates are real planets. | **High.** The corrections are large, about a factor of 20, but the difference is much larger than its errors. Radial velocities agree for small planets, although they find more hot Jupiters. The claim holds only for short periods, and not for planets like Earth. |
| Around stars like the Sun, there is a real lack of close-in planets between about 1.5 and 2 Earth radii {cite:p}`Fulton2017,VanEylen2018`. | Precise radii of 900 planets, and of 117 planets with an independent method for the stars. | The radii of the stars are correct. | **High** for the valley, because two methods agree. **Low to medium** for any single cause, because loss of gas can explain it {cite:p}`VanEylen2018`, and so can a mixture of rocky and water-rich planets {cite:p}`Izidoro2022`. Around the smallest stars the valley disappears {cite:p}`Gillis2026`. |
| Earth finished its growth with at least one giant impact after the gas disk was gone {cite:p}`Chambers2001,Morbidelli2025,Canup2001,Johansen2021`. | Ages and isotopes of meteorites and of rocks from Earth and Moon, the spin of the system of Earth and Moon, and the small iron core of the Moon. | The computer models start with the correct bodies, and the known meteorites represent the material of Earth. For iron this is not fully true {cite:p}`Hopp2026`. | **Medium.** At least one late impact is part of both models. How much of the mass came from collisions and how much from pebbles is disputed, and new data for iron point to collisions {cite:p}`Hopp2026`. |
```

## Where beginners get lost

- **Gravity does not pull dust together from the start.** Small grains stick by forces between their surfaces. Gravity becomes important only for dense clumps of pebbles and for bodies of kilometres and larger.
- **An occurrence rate of 0.13 does not mean that 13 percent of the stars have such a planet.** It is the mean number of planets per star. One star can have several planets, so the percentage of stars with a planet can be lower.
- **The radius valley does not prove that starlight removed the atmospheres.** Gas loss by the light of the star can produce a valley in models, but so can a mixture of rocky and water-rich planets with giant impacts.
- **The lifetime of disks and the snow line are not fixed numbers.** Individual disks differ greatly in their lifetime. The snow line moves when the star and the disk change, so the place of a planet today does not tell directly if it formed with ice.

## Open questions

- **Are most sub-Neptunes rock with hydrogen, or do many of them contain much water from beyond the snow line?** Start with {cite:t}`Izidoro2022`, {cite:t}`Rogers2025b`, {cite:t}`VanEylen2018` and, for the smallest stars, {cite:t}`Gillis2026`.
- **How much of the mass of rocky planets comes from pebbles and how much from collisions, and is the answer the same in other systems?** Start with {cite:t}`Morbidelli2025`, {cite:t}`Johansen2021`, {cite:t}`Chambers2001`, for the new data on iron {cite:t}`Hopp2026`, and for the growth rate with pebbles {cite:t}`Lambrechts2012`.
- **What fraction of the hot Jupiters arrived on a long orbit, and did the others move through the disk or form close to the star?** Start with {cite:t}`Dawson2018` and, for the composition as a sign of the birthplace, with {cite:t}`Oberg2011`.

```{admonition} Links to the other weeks
:class: seealso
- {ref}`Week 1 <week1>` introduced the detection bias that the occurrence rate corrects, and the names hot Jupiter, super-Earth and sub-Neptune.
- {ref}`Week 2 <week2>` explains how a spectrum shows the gases in an atmosphere. Their ratio of carbon to oxygen is a possible sign of the birthplace.
- {ref}`Week 4 <week4>` explains how planets lose gas, and returns to the radius valley.
- {ref}`Week 5 <week5>` starts with planets that are molten, partly because of giant impacts, and returns to the water in sub-Neptunes.
- {ref}`Week 6 <week6>` treats rock, iron and water as building material, and planets with the same mass and radius but a different inside.
- {ref}`Week 8 <week8>` uses the occurrence rate to ask how many planets like Earth exist.
```

## References

```{bibliography}
:filter: docname in docnames
```

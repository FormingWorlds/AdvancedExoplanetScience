---
myst:
  html_meta:
    description: "What makes a planet habitable, which signs of life we could observe, and how sure such a detection would be."
---

(week8)=

# Week 8: Habitability and biosignatures

What makes a planet habitable, and which signs of life we could detect from a distance.

## Sessions

| Session | Date | Time | Room | Led by |
|---|---|---|---|---|
| Lecture | Tue 30 Mar | 13:00 to 15:00 | 5419.0257 | Tim Lichtenberg |
| Tutorial | Thu 1 Apr | 11:00 to 13:00 | 5419.0257 | Ioannis Panagiotou |
| Exam review | Fri 2 Apr | 15:00 to 17:00 | 5419.0257 | Emeline Decocq, Saphira Brandenberger |

The tutorial and the Friday review session prepare you for the {doc}`exam <../exam>`.

## Materials

| Material | Link |
|---|---|
| Lecture slides | [Slides of week 8 (PDF)](../_static/slides/week8.pdf) |
| Papers for the student talks | Coming soon |
| Worksheet | Coming soon |

```{admonition} Learning goals
:class: tip
After this week you can

- explain what determines the two edges of the habitable zone, and what the zone does not say about a planet,
- describe how rock, rain and volcanoes can keep a climate stable, and why this may fail on other planets,
- give reasons why a gas can be a sign of life, and find ways in which a lifeless planet can make the same gas,
- compare three pictures of the planet K2-18 b with the data, and use Bayes' theorem to show what we must know before a gas counts as a sign of life.
```

Living things have changed the air of Earth so strongly that an observer at another star could notice it.
However, a planet without life can produce some of the same gases, and for most rocky exoplanets we do not even know whether they have any air.
This week therefore asks where life could exist, and how we could recognise it from far away.

## What life needs, and where water can be liquid

### Three needs of life as we know it

Life is known from one planet only.
As far as we know, all of it requires three things, which {numref}`fig:w8-life-needs` compares with what we can test from far away.
The first is liquid water, in which molecules can move, meet and react.
The second is a source of energy, such as starlight or a chemical reaction.
The third is a small number of chemical elements, such as carbon, nitrogen and phosphorus.
Life elsewhere may be different, but then we would not know which signs to look for.

```{figure} ../figures/week8/life_needs.avif
:name: fig:w8-life-needs
:alt: Three panels with a water drop, a star and three linked atoms, marked as not yet testable, testable, and testable in part on a rocky exoplanet.
:width: 100%
:align: center

Three needs of life as we know it, and whether we can test each one on a rocky exoplanet today. Water vapour in an atmosphere can show up in a spectrum, but vapour is not an ocean. Course-original figure ({script}`week8/life_needs`).
```

Of these three, liquid water depends most directly on the place of a planet, because the surface must be neither too hot nor too cold.
At an open surface it also requires air, because at very low pressure water either freezes or boils away.

### The energy balance, once more

The equilibrium temperature of {ref}`week 1 <week1>` is the temperature at which a planet emits as much heat as it absorbs from its star.
For Earth, which reflects about 30 percent of the sunlight (its albedo is 0.3), it is about 255 K (-18 °C), whereas the mean temperature of the real surface is about 288 K (15 °C, {numref}`fig:w8-earth-balance`).
The difference of about 33 K is the greenhouse effect of {ref}`week 5 <week5>`, which water vapour, CO₂ and a few other gases produce.

```{figure} ../figures/week8/earth_balance.avif
:name: fig:w8-earth-balance
:alt: Earth with arrows for absorbed sunlight and emitted heat, next to two bars that show 255 kelvin without a greenhouse effect and 288 kelvin for the real mean surface.
:width: 100%
:align: center

Left: Earth absorbs sunlight and emits heat. Right: the temperature that follows from this balance without a greenhouse effect, for a reflected part of 30 percent, and the real mean temperature of the surface. The dashed line marks 255 K. Course-original figure ({script}`week8/earth_balance`).
```

### The habitable zone

The **habitable zone** is the range of distances from a star where a rocky planet with a suitable atmosphere can have liquid water on its surface.
Here, suitable means an atmosphere of N₂, CO₂ and H₂O, in amounts that can be very different from those on Earth.
The classic definition is that of {cite:t}`Kasting1993`, in which the amount of CO₂ adjusts to the temperature and keeps the climate stable between the two edges (next section).
The edges were calculated again with better data on how H₂O and CO₂ absorb light, in a climate model with one dimension, the height in the atmosphere, and without clouds {cite:p}`Kopparapu2013`.
For the Sun it predicts a habitable zone from 0.99 to 1.67 au ({numref}`fig:w8-habitable-zone`), which includes a later [correction](https://doi.org/10.1088/0004-637X/770/1/82) by the authors.
Earth is thus very close to the inner edge in this model.

```{figure} ../figures/week8/habitable_zone.avif
:name: fig:w8-habitable-zone
:alt: Distance scale from the Sun with a green zone from 0.99 to 1.67 astronomical units, in which Earth lies at the inner edge and Mars near the outer edge, while Venus is too close.
:width: 100%
:align: center

The habitable zone of the Sun in a model without clouds. The horizontal axis is the distance from the Sun. The edges at 0.99 and 1.67 au are from {cite:t}`Kopparapu2013`. The sizes of the Sun and the planets are not to scale. Course-original figure ({script}`week8/habitable_zone`).
```

The two edges have different causes.
Closer to the star the surface is warmer and more water evaporates, which warms the surface further because water vapour is itself a greenhouse gas.
On Earth today, most of the vapour becomes clouds and rain before it rises high.
When the surface of the model reaches about 340 K, however, much water vapour rises high into the atmosphere.
There, ultraviolet light splits it and the hydrogen escapes, as in {ref}`week 4 <week4>`.
This slow loss of water determines the **inner edge**.
The runaway greenhouse of {ref}`week 5 <week5>` begins only a little closer to the star, at 0.97 to 0.98 au {cite:p}`Kopparapu2013`.
A planet there receives 1.04 to 1.06 times the sunlight of Earth.
This is enough to reach the limit of the heat loss from week 5, because the model has no clouds and its hot planet reflects only about 19 percent of the light, whereas Earth reflects 30 percent today.
In the older model of week 5 the runaway began at 1.4 times the sunlight of Earth, because the water vapour absorbed less of this light.
In a model with three dimensions and clouds, dry regions of the air let more heat escape, and the runaway greenhouse begins only at about 0.95 au {cite:p}`Leconte2013`.

Far from the star, a planet requires more CO₂ to stay warm.
However, CO₂ has two effects: it absorbs infrared light, and in large amounts it also scatters starlight back to space.
At a CO₂ pressure of about 8 bar the second effect becomes stronger than the first, and additional CO₂ no longer warms the planet.
This largest possible warming by CO₂ determines the **outer edge**.

The habitable zone also depends on the star, because a star that emits less light has a zone that is closer to it.
The distance $d$ of an edge is

```{math}
:label: eq:w8-distance
d = 1\,\mathrm{au}\,\sqrt{\frac{L/L_\odot}{S_\mathrm{eff}}}
```

Here $L$ is the light that the star emits per second, $L_\odot$ is that of the Sun, and $S_\mathrm{eff}$ is the starlight that a planet at this edge receives, in units of the sunlight at Earth {cite:p}`Kopparapu2013`.

```{admonition} Example in numbers
:class: note
For the Sun, $L/L_\odot = 1$, and a formula that the authors provide for all stars predicts edges at $S_\mathrm{eff} = 1.015$ and $0.351$.
This corresponds to 0.99 and 1.69 au, where the second value differs slightly from the 1.67 au that they list for the Sun.
A small red star with a temperature of 3200 K and 0.003 of the light of the Sun emits mostly infrared light.
Air scatters less of this light, and water vapour and CO₂ absorb more of it, so the limits are lower: $S_\mathrm{eff} = 0.861$ and $0.237$.
The edges are then at 0.059 and 0.113 au.
```

{numref}`fig:w8-kopparapu-zones` shows the result for different stars.

<!-- Fig. 8 of Kopparapu et al. 2013 -->
```{figure} ../figures/week8/kopparapu_2013_zones.avif
:name: fig:w8-kopparapu-zones
:alt: Chart of star temperature against starlight, in which the green habitable zone shifts to weaker starlight for cooler stars and Earth lies almost on the inner edge.
:width: 80%
:align: center

The habitable zone (green) for different stars. Horizontal axis: starlight that the planet receives, relative to Earth, strongest on the left. Vertical axis: temperature of the star. Between the dashed lines a planet is in the zone of every star shown. "Recent Venus" and "early Mars": wider limits, from the time when these planets may last have had liquid water. Question marks: disputed planets. Values before the later correction. Reproduced from {cite:t}`Kopparapu2013`.
```

A place inside the zone does not make a planet habitable: Mars, at 1.52 au, is inside the limits of {numref}`fig:w8-habitable-zone`, but its surface is cold and dry.
Its air is much too thin ({ref}`week 4 <week4>`).
The habitable zone tells us the distance of a planet from its star, and nothing about its air, its water or its climate ({numref}`fig:w8-zone-checklist`).

```{figure} ../figures/week8/zone_checklist.avif
:name: fig:w8-zone-checklist
:alt: Checklist for a planet in the zone, in which only the distance from the star is known, while air, water, surface temperature and life have question marks.
:width: 70%
:align: center

What the statement "this planet is in the habitable zone" tells us. Course-original figure ({script}`week8/zone_checklist`).
```

## A stable climate: rock, rain and carbon dioxide

### The carbon cycle as a thermostat

Earth has had liquid water for most of its history, although the young Sun was fainter than today.
One explanation is the **carbonate-silicate cycle**, a slow chemical cycle between air and rock that adjusts the climate {cite:p}`Walker1981`.
Silicates are the common rocks of continents and sea floors, while a **carbonate** is a mineral that holds CO₂, such as limestone.

Volcanoes release CO₂ into the air ({numref}`fig:w8-carbon-cycle`), where rain dissolves a little of it and becomes a weak acid.
This acid attacks the silicate rock on land in a reaction that is called **weathering**.
Rivers transport the products to the ocean, where they form carbonate that sinks to the sea floor.
The moving plates of {ref}`week 6 <week6>` take part of the sea floor down into the mantle, where the carbonate becomes hot and releases its CO₂.
Volcanoes return it to the air.

```{figure} ../figures/week8/carbon_cycle.avif
:name: fig:w8-carbon-cycle
:alt: Cross section with a volcano, rain, ocean and mantle linked by arrows, next to a closed loop in which a warmer climate leads to less carbon dioxide and a cooler one to more.
:width: 100%
:align: center

Left: the path of CO₂ from volcanoes through air, rain, rock and ocean into the mantle and back. Not to scale. Right: why this cycle can act as a thermostat. Idea: {cite:t}`Walker1981`. Course-original figure ({script}`week8/carbon_cycle`).
```

The cycle can regulate the climate, at least in part, because one of its steps depends on temperature {cite:p}`Walker1981`.
In a warm climate the reaction with rock is faster and it rains more, so the CO₂ decreases and the planet cools.
In a cold climate the reaction is slower while the volcanoes continue, so CO₂ accumulates and the planet warms.

The outer edge at 1.67 au assumes that a cold planet accumulates several bar of CO₂, which requires a working carbon cycle.
This idea was tested for the outer part of the zone with a climate model in three dimensions {cite:p}`Graham2024`.
The simulated planets received at least 50 percent of the sunlight of Earth, so the edge itself, at about 35 percent, was not tested.
In this part of the zone, the sunlight that reaches the ground limits the evaporation of water, and more CO₂ reflects more of this light back to space.
With more CO₂ it therefore rains less, although the air is warmer.

Whether the thermostat then fails depends on the formula for the reaction with rock.
In the older formula, which follows {cite:t}`Walker1981`, the reaction depends mainly on the temperature, so a warmer planet still removes more CO₂, and the thermostat works in all simulations.
In the newer formula the reaction depends mainly on the flow of water, because a given amount of water can carry away only a limited amount of dissolved rock.
This limit rises with the CO₂ in the air, and at low CO₂ a warmer planet also has more rain.
The removal of CO₂ therefore first rises with the CO₂, but it falls at high CO₂, where it rains less ({numref}`fig:w8-thermostat-curve`).
The climate is in balance where this removal equals the supply by volcanoes, which happens at two places.
At the round point more CO₂ also means a faster removal, so a small change dies away.
At the triangle more CO₂ means a slower removal, so a small rise leads to a further rise, and the thermostat fails.

```{figure} ../figures/week8/thermostat_curve.avif
:name: fig:w8-thermostat-curve
:alt: Curve that rises to a maximum and falls again, and crosses the horizontal line of the volcanic supply at two points, with a shaded area of failure beyond the second one.
:width: 75%
:align: center

Schematic curve for the newer formula, without a scale: removal of CO₂ by rock against CO₂ in the air. The grey line is the constant supply by volcanoes. The arrows at the bottom show how the CO₂ changes: only on the right of the triangle does it rise without a return to balance. Idea: Fig. 10 of {cite:t}`Graham2024`. Course-original figure ({script}`week8/thermostat_curve`).
```

This result is itself uncertain, because the climate model contains no clouds.
We know the cycle only from Earth, and it uses moving plates, which no other planet is known to have ({ref}`week 6 <week6>`).
Whether it also works on a planet with a fixed lid is an open question.
For exoplanets the thermostat therefore remains a hypothesis.

### Planets around small stars

Most rocky planets whose air we can study today orbit M dwarfs ({ref}`week 1 <week1>`).
Such a star differs from the Sun in two ways that matter here: its habitable zone is very close to it, and it needs a long time to reach its final brightness.

The short distance may help a planet to stay cool, because its rotation is probably locked, so that one side always faces the star.
In climate models in three dimensions, moist air rises continuously below the star and forms thick clouds ({numref}`fig:w8-yang-clouds`), which reflect the starlight {cite:p}`Yang2013`.
In these models, a planet with slow and locked rotation can therefore keep a mild surface at twice the starlight of the inner edge in models with one dimension.
Planets in the habitable zone of the smallest stars orbit and rotate faster, so the wind spreads the clouds and the gain is smaller {cite:p}`Kopparapu2016`.

<!-- Fig. 1 of Yang et al. 2013 -->
```{figure} ../figures/week8/yang_2013_clouds.avif
:name: fig:w8-yang-clouds
:alt: Four maps of cloud cover, in which high clouds form a dense disk below the star on the locked planet, but only a band along the equator on the planet that rotates faster. Low clouds cover almost all of the locked planet outside this disk, and form bands on the other one.
:width: 90%
:align: center

Clouds in a climate model, for a planet with locked rotation (left) and for one that rotates six times per orbit (right). Colour: part of the sky covered by high clouds (top) and by low clouds (bottom). The black dot is the place where the star is directly overhead, so the night side lies at longitudes below 90 and above 270 degrees. Reproduced from {cite:t}`Yang2013`.
```

The slow start of the star is a danger.
A small star takes a long time to contract to its final size, and during this time it is 10 to 100 times brighter than later {cite:p}`Luger2015`.
As it becomes fainter ({numref}`fig:w8-young-star`), its habitable zone moves inwards.
A planet that forms within about 10 million years at the distance of the later habitable zone receives far too much light at first.
Its water evaporates, and the hydrogen escapes.
For the smallest stars this phase lasts up to about 1 billion years.
In the calculations a planet that starts with enough water can then lose tens of times the water of all oceans of Earth.
Therefore, a planet can be in the habitable zone today and still be dry.

```{figure} ../figures/week8/young_star.avif
:name: fig:w8-young-star
:alt: Falling curve of the starlight at a planet, from tens of times the later value at 1 million years to the later value after several hundred million years, with the hot period shaded.
:width: 75%
:align: center

Light at a planet that will be at the inner edge of the habitable zone when its star, with 0.1 solar masses, is 5 billion years old. The horizontal axis is the age of the star, and both axes are logarithmic. The unit is the limit for the runaway greenhouse (dashed line), which this study uses as the inner edge of the habitable zone. In the shaded time the planet can exist, but it is too hot. Values read from Fig. 8 of {cite:t}`Luger2015`. Course-original figure ({script}`week8/young_star`).
```

TRAPPIST-1 e is a test of whether such planets keep their air.
It has 0.92 Earth radii, orbits in the habitable zone of a very small star and receives 0.65 of the starlight that Earth receives {cite:p}`Christiansen2025`.
The two innermost planets of this star, b and c, probably have no thick atmosphere with a strong greenhouse effect, although the data for c are less certain ({ref}`week 7 <week7>`, {cite:t}`Gillon2026`).
For planet e, a transmission spectrum ({ref}`week 2 <week2>`) was measured in four transits with the James Webb Space Telescope (JWST) and corrected for the spots on the star ({numref}`fig:w8-glidden-trappist`) {cite:p}`Glidden2025`.
The corrected spectrum excludes an atmosphere of hydrogen with CO₂ and methane, and it weakly disfavours an atmosphere rich in CO₂.
There is no strong evidence for or against air in general, because both a bare rock and air of N₂ with a little methane fit the data.

<!-- Fig. 4, top panel, of Glidden et al. 2025 -->
```{figure} ../figures/week8/glidden_2025_trappist.avif
:name: fig:w8-glidden-trappist
:alt: Spectrum from 0.6 to 5 micrometres with scattered yellow points and long error bars, through which both a flat dotted line and three slightly wavy model curves pass.
:width: 95%
:align: center

Transmission spectrum of TRAPPIST-1 e from four transits. Horizontal axis: wavelength in micrometres. Vertical axis: change of the transit depth in parts per million. Yellow points: data, corrected for the spots of the star ("decontaminated"). Dotted line: no atmosphere, or very high clouds. Coloured curves: models with N₂ and CH₄. The labels show where CH₄ would absorb, or N₂ molecules while they collide (N₂-N₂). Reproduced from {cite:t}`Glidden2025`.
```

## Signs of life, and how nature can imitate them

### What a biosignature is

Living things take in substances, change them, and release what they do not use, and all these reactions together are called the **metabolism**.
The waste is often a gas, and if enough living things release it, the air of the whole planet changes.
A **biosignature** is a substance or a pattern that life can produce and that we can observe.
It is a hint and not a proof, because something else may produce it too.
Two errors are thus possible.
A **false positive** is a signal that looks like life but has another cause, and a **false negative** is a planet with life that shows no signal.

### Oxygen

Almost all O₂ in the air of Earth comes from **photosynthesis**.
Plants and many microbes use the energy of light to build sugar from CO₂ and water, and O₂ is the waste.
Since O₂ reacts easily with rock and with volcanic gas, it would slowly disappear if photosynthesis stopped.

However, the history of Earth shows that life and O₂ do not always occur together ({numref}`fig:w8-oxygen-history`).
Life has existed for at least 3.5 billion years, and photosynthesis that produces O₂ probably for about 3 billion years or longer {cite:p}`Meadows2018`.
For a long time, the air nevertheless contained almost no O₂, probably because volcanic gases and rock removed it as fast as life produced it {cite:p}`Meadows2018`.
Some authors, however, place the start of this photosynthesis only shortly before the rise of O₂ {cite:p}`Fischer2016`.
Rocks record when the O₂ first appeared, and the age of volcanic layers in South Africa dates this record: the O₂ began to rise between 2.46 and 2.43 billion years ago {cite:p}`Gumsley2017`.
Between about 2.2 and 2.0 billion years ago the O₂ may even have reached the present value.
It then fell again and stayed far below this value for much of the next billion years {cite:p}`Meadows2018`.
For a large part of its history, Earth was therefore a false negative, a living planet without a clear sign of O₂.

```{figure} ../figures/week8/oxygen_history.avif
:name: fig:w8-oxygen-history
:alt: Band of the oxygen content over 4 billion years that is very low at first, jumps up at about 2.4 billion years ago, drops to a middle level and rises again towards today.
:width: 100%
:align: center

O₂ in the air of Earth against time, relative to today, on a logarithmic axis. The blue area is the range that the data and models allow, and its sloping parts only connect the ranges. The orange line marks the start of the rise {cite:p}`Gumsley2017`. The bars at the top show how long life and photosynthesis have existed. Ranges after {cite:t}`Meadows2018`. Course-original figure ({script}`week8/oxygen_history`).
```

In the reflected light of Earth, for which {numref}`fig:w8-earth-spectrum` shows a simple model, O₂ produces a narrow and deep band at 0.76 micrometres.
Ozone (O₃), which forms from O₂, blocks the ultraviolet light and weakens the orange light.

```{figure} ../figures/week8/earth_spectrum.avif
:name: fig:w8-earth-spectrum
:alt: Curve of the reflected sunlight from 0.3 to 2 micrometres, with a narrow deep dip of oxygen at 0.76 micrometres and broad deep dips of water vapour in the infrared.
:width: 100%
:align: center

Simple model of the part of the sunlight that Earth reflects, scaled so that the highest value is 1, against wavelength. The labels mark the main bands, and the model leaves out those of CO₂. The small dips at 0.72 and 0.82 micrometres are also water vapour. The bands follow the simulated spectrum in {cite:t}`Meadows2018`, and the position of the weak methane band is from {cite:t}`Glidden2025`. Course-original figure ({script}`week8/earth_spectrum`).
```

A lifeless planet can accumulate O₂ too, in steps that we already know ({numref}`fig:w8-oxygen-without-life`): ultraviolet light splits water, the hydrogen escapes because of its low mass, and the oxygen stays.
On a planet of a young small star this can happen to a whole ocean {cite:p}`Luger2015`.
How much of the oxygen remains is uncertain, because rock, magma ({ref}`week 5 <week5>`) and volcanic gas can take it up again.
Venus, for example, has almost no O₂ in its air today, so the oxygen from its lost water must have gone into the ground or into space {cite:p}`Luger2015`.

```{figure} ../figures/week8/oxygen_without_life.avif
:name: fig:w8-oxygen-without-life
:alt: Three panels, in which starlight splits a water molecule, hydrogen atoms leave a planet, and oxygen molecules stay in its atmosphere.
:width: 100%
:align: center

Three steps that can give a planet much O₂ without life. Schematic, not to scale. Idea: {cite:t}`Luger2015`. Course-original figure ({script}`week8/oxygen_without_life`).
```

According to a review of these cases, O₂ remains a very good biosignature if we also know its context: the star, the other gases and the surface of the planet {cite:p}`Meadows2018`.

### Methane, and gases that do not belong together

O₂ and methane destroy each other, so a planet with both requires a source that replaces them.
On Earth this source is life.
The pair is stronger evidence than either gas alone.

Before the rise of O₂ the air of the young Earth probably contained another combination, methane together with CO₂.
On a rocky planet in the habitable zone of a star like the Sun, reactions driven by light destroy the methane in less than about 1 million years, so it must be replaced {cite:p}`Thompson2022`.
Life on Earth, human activity included, releases about 480 million tonnes of methane per year, and volcanoes on land release less than one ten-thousandth of this.
Reactions of water with rock and the impacts of asteroids and comets can also produce methane ({numref}`fig:w8-thompson-methane`), although they are small sources on Earth today.

<!-- Fig. 2 of Thompson et al. 2022 -->
```{figure} ../figures/week8/thompson_2022_methane.avif
:name: fig:w8-thompson-methane
:alt: Painted landscape with volcanoes, mountains, an ocean with hot springs on its floor and a falling asteroid, with labels at the places where methane can form without life.
:width: 90%
:align: center

Sources of methane without life: volcanoes, reactions of water with rock, and impacts. "Fe" marks sources of iron, which takes up oxygen ("reducing power") and so allows methane to form. Hydrothermal systems are hot springs, Precambrian shields are very old parts of the continents, and ophiolites are pieces of ocean floor on land. Metamorphic reactions change rock by heat and pressure. Reproduced from {cite:t}`Thompson2022`, © 2022 Elena Hartley, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
```

However, in rare cases volcanoes on other planets may release much more methane than those on Earth.
The gas CO then helps to separate them from life.
Methane contains no oxygen, CO₂ contains the most, and CO lies between them.
A source without life that supplies the first two would normally also supply CO, so much methane and CO₂ with little CO is hard to produce without life.
Volcanoes that release much methane probably also release much CO, whereas many microbes use CO as food and remove it ({numref}`fig:w8-methane-table`).
Therefore, much methane together with CO₂ and little CO is a possible sign of life on a rocky planet in the habitable zone of an old star.
The rule does not apply to planets with much hydrogen, such as the planet in the next section.
It also cannot be turned around: near M dwarfs the light helps CO to build up, so much CO does not prove that a planet is without life {cite:p}`Schwieterman2019`.

```{figure} ../figures/week8/methane_table.avif
:name: fig:w8-methane-table
:alt: Table of disks for life and for volcanoes, in which the disks for methane and for carbon dioxide are the same in both rows, but the disk for carbon monoxide is small for life and large for volcanoes.
:width: 90%
:align: center

Two sources of an atmosphere with much methane on a rocky planet. The size of the disks shows the amount of each gas and is only schematic. The grey column, CO, shows the difference. Idea: {cite:t}`Thompson2022`. Course-original figure ({script}`week8/methane_table`).
```

## Case study: which planet is K2-18 b?

### One mass, one radius, three pictures

The planet K2-18 b is 124 light years away and orbits an M dwarf once every 33 days {cite:p}`Christiansen2025`.
With 2.6 Earth radii and 8.6 Earth masses {cite:p}`Madhusudhan2023` it is a sub-Neptune ({ref}`week 1 <week1>`), and it receives about as much starlight as Earth ({numref}`fig:w8-k2-18b-size`).
This does not place it in the habitable zone above, which holds for air of N₂, CO₂ and H₂O and not for a thick layer of hydrogen.
Its density of about 2.7 g/cm³ lies between that of Earth and that of Neptune, also with the 2.37 Earth radii and 8.9 Earth masses of the archive, which give about 3.7 g/cm³ {cite:p}`Christiansen2025`.
We know from {ref}`week 6 <week6>` that such a density does not determine a unique composition.
Three pictures of the planet are therefore discussed at the moment ({numref}`fig:w8-three-models`).

```{figure} ../figures/week8/k2_18b_size.avif
:name: fig:w8-k2-18b-size
:alt: Three spheres side by side, in which K2-18 b with 2.6 Earth radii stands between Earth and the larger Neptune, while its starlight is almost the same as that of Earth.
:width: 90%
:align: center

Earth, K2-18 b and Neptune at the same scale. Below: light of the star that arrives at each planet. Radius of K2-18 b from {cite:t}`Madhusudhan2023`, starlight from the NASA Exoplanet Archive {cite:p}`Christiansen2025`. Course-original figure ({script}`week8/k2_18b_size`).
```

The first picture is an ocean of water below a thin layer of hydrogen, which is called a **hycean** planet, from "hydrogen" and "ocean".
The second picture is an ocean of magma, as in {ref}`week 5 <week5>`, below a thicker layer of hydrogen, which keeps the rock hot enough to stay molten.
The third picture is a gas-rich planet, whose deep atmosphere becomes hotter and denser towards the inside without any surface of water.
Only the first picture contains an ocean in which life as we know it could exist.

```{figure} ../figures/week8/three_models.avif
:name: fig:w8-three-models
:alt: Three cut planets of equal size with rock and iron in the centre, covered by an ocean of water, an ocean of magma or dense gas, and by an outer layer of hydrogen.
:width: 100%
:align: center

Three pictures of K2-18 b with the same mass and radius, cut open on their right side. The thickness of the layers is only schematic. Course-original figure ({script}`week8/three_models`).
```

### The gases as a test

We cannot see the surface of the planet, but the surface changes the gases above it.
The first JWST spectrum, taken in the near infrared, showed methane at 5 sigma and CO₂ at 3 sigma, but no ammonia {cite:p}`Madhusudhan2023`.
Ammonia (NH₃) is expected in a deep and cool atmosphere of hydrogen, whereas an ocean of water would dissolve it.
The spectrum was therefore interpreted as consistent with an ocean.

However, magma can have the same effect, because in calculations it dissolves nitrogen very well below hydrogen, so that ammonia disappears from the air too {cite:p}`Shorttle2024`.

The same data were then processed in 60 different ways and analysed with more than 250 retrievals, the fits of model atmospheres from {ref}`week 2 <week2>`.
This confirmed methane at about 4 sigma, but not CO₂ {cite:p}`Schmidt2025`.

A study that is still a preprint added four more transits with JWST {cite:p}`Hu2025`.
Three retrieval codes each find CO₂ in the enlarged data set, with odds better than 100 to 1 (the Bayes factor).
The 3 sigma of the first spectrum correspond to odds of only about 18 to 1 up to 40 to 1 {cite:p}`Schmidt2025`, because the usual conversion to sigma makes a result look too strong ({ref}`week 2 <week2>`).
In the new study, CO₂ is about 0.01 to 0.5 percent of the gas, while water vapour, ammonia and CO were not found.
Its authors infer from CO₂ and methane that the planet is rich in water.
This water can be in a thick envelope of gas, where it is more than about 10 percent of the molecules, or in an ocean below a thin atmosphere.

{numref}`fig:w8-models-and-data` compares the three pictures with the data, and each has a problem.
For the ocean of water, the first problem is the temperature.
Hydrogen molecules absorb infrared light when they collide ({ref}`week 5 <week5>`), so a layer of hydrogen under pressure is a strong greenhouse.
In one climate model, the planet is too hot for an ocean under an atmosphere of about 1 bar, unless it reflects more than 50 to 60 percent of the starlight ({numref}`fig:w8-ocean-albedo`) {cite:p}`Leconte2024`.
{cite:t}`Hu2025` quote another model, in which more than 30 percent is enough, which is the value of Earth.
The size of this problem is thus debated.

The second problem is the methane.
Light destroys it high in the atmosphere.
In a deep atmosphere, reactions in the hot layers below produce it again, whereas in a thin atmosphere above an ocean much of the carbon ends up as CO₂ and CO {cite:p}`Schmidt2025`.
On an ocean planet, the methane that we see would therefore have to come from a very large store that remains from the formation of the planet, or from another source, such as life.
Whether chemistry without life could be this source is debated {cite:p}`Hu2025,Madhusudhan2025`.

For the ocean of magma, the problem is the CO₂.
One model of a magma ocean predicts far less of it than the first spectrum had shown, and more CO than CO₂ {cite:p}`Rigby2024`.
The new spectrum, which shows CO₂ but no CO, makes this problem larger.
Magma removes enough ammonia only if its available oxygen ({ref}`week 5 <week5>`) is very low, and the gas above it then contains less than about 0.001 percent of CO₂, which is much less than observed {cite:p}`Hu2025`.

For the gas-rich planet, the problem is that it should show more water vapour, ammonia and CO than the data allow.
If the planet reflects enough starlight, the water vapour could condense into clouds below the layers that we observe, which leaves the air above them dry.
Nitrogen that is stored in the interior could explain the lack of ammonia.
However, models that contain these gases fit the spectrum less well but still acceptably, so new data must first confirm that the gases are missing {cite:p}`Hu2025`.

```{figure} ../figures/week8/models_and_data.avif
:name: fig:w8-models-and-data
:alt: Table of three planet models and four gases, with a last row in which the data show methane and carbon dioxide, but no carbon monoxide and no ammonia.
:width: 100%
:align: center

What three pictures of K2-18 b expect for four gases, and what the JWST data show (last row). "Not found" means that the amount is below an upper limit, and "one model" is that of {cite:t}`Rigby2024`. Other predictions from {cite:t}`Madhusudhan2023`, {cite:t}`Shorttle2024`, {cite:t}`Schmidt2025` and {cite:t}`Hu2025`. Data from {cite:t}`Hu2025`. Course-original figure ({script}`week8/models_and_data`).
```

```{figure} ../figures/week8/ocean_albedo.avif
:name: fig:w8-ocean-albedo
:alt: Scale of the reflected part of the starlight, marked too hot below 0.5 and cool enough above 0.6, with Earth at 0.3 on the hot side.
:width: 70%
:align: center

How much starlight K2-18 b must reflect to have an ocean of water below about 1 bar of gas. Below about 0.5 to 0.6 the water is too hot in the model of {cite:t}`Leconte2024`, and with less gas the limit is lower. The triangle marks the albedo of Earth. Course-original figure ({script}`week8/ocean_albedo`).
```

The teams draw different conclusions.
{cite:t}`Madhusudhan2025` conclude that an ocean below hydrogen explains the gases best, whereas {cite:t}`Shorttle2024` considered the magma ocean as credible as the ocean of water.
{cite:t}`Schmidt2025` consider the gas-rich planet the most likely picture, because an ocean planet with this much methane should also have much CO₂, which their analysis of the first spectrum does not find.
However, {cite:t}`Hu2025` measure CO₂ with the new data and argue that its amount agrees with an ocean and with a thick envelope.

The next test is the ratio of CO₂ to CO.
Published models predict a ratio above about 3 for an ocean and below about 0.1 for a deep envelope of hydrogen.
If 10 to 25 percent of the molecules in the envelope are water, one study predicts 0.1 to 1 {cite:p}`Hu2025`.
The ratio can therefore separate an ocean from an envelope that is rich in hydrogen, but not from one with even more water, where the values overlap.
A ratio below 1 fits the present data less well, by odds of about 10 to 1.
It is not excluded.

### A claimed sign of life

{cite:t}`Madhusudhan2025` found that **dimethyl sulfide** (DMS) or the related dimethyl disulfide (DMDS) can explain the shape of a new spectrum from 6 to 12 micrometres, with evidence at 3 sigma ({numref}`fig:w8-madhusudhan-claim`).
They asked for more observations.
On Earth these molecules come from living things, mostly in the sea.

<!-- Fig. 2 of Madhusudhan et al. 2025 -->
```{figure} ../figures/week8/madhusudhan_2025_claim.avif
:name: fig:w8-madhusudhan-claim
:alt: Spectrum from about 6 to 12 micrometres with brown points and long error bars around a blue model curve that has three low and broad peaks.
:width: 75%
:align: center

The spectrum behind the claim of 2025. Horizontal axis: wavelength in micrometres. Vertical axis: transit depth in percent. Brown points with error bars: data. Blue line and shaded bands: model with DMS and DMDS and its uncertainty. Yellow circles: this model at the wavelengths of the data. The black lines mark where these molecules absorb. Reproduced from {cite:t}`Madhusudhan2025`.
```

{cite:t}`Luque2025` combined the JWST data of the planet from 0.6 to 12 micrometres ({numref}`fig:w8-luque-test`) and compared several models and several data reductions, which are the steps from the raw images to a spectrum.
Some fits prefer DMS slightly, but only when the model contains few other molecules, and the result changes with small differences between the data reductions.
The evidence is therefore insufficient for both DMS and DMDS, and ethane, a simple gas that forms without life, fits the data equally well.

The early claims of planets in {ref}`week 1 <week1>` were settled only by independent data, and the same is needed here.
With the four new transits, which cover shorter wavelengths than the spectrum behind the claim, models with and without DMS explain the spectrum about equally well {cite:p}`Hu2025`.
In the calculations of this study, light can produce DMS without life in a thick atmosphere of hydrogen that is rich in heavier elements.
Even a sure detection there would not prove life.

<!-- Fig. 3, upper two panels, of Luque et al. 2025 -->
```{figure} ../figures/week8/luque_2025_test.avif
:name: fig:w8-luque-test
:alt: Two spectra from 0.6 to 12 micrometres, in which the model curves almost overlap while the data points scatter much more, most of all at the longest wavelengths.
:width: 100%
:align: center

Spectrum of K2-18 b from three JWST instruments. Horizontal axis: wavelength in micrometres, logarithmic. Vertical axis: transit depth in parts per million. Both panels show the same observations, processed with different programs. Grey points: data at finer resolution. Open circles: the averaged data. Solid curves: fits without (dark) and with (light) DMS and DMDS. Dashed: the fit without them, with ethane (C₂H₆) raised to 1 percent by hand. Reproduced from {cite:t}`Luque2025`.
```

### From a detection to a probability

Suppose that a molecule is detected without doubt.
How probable is life then?
**Bayes' theorem**, which is new here, answers this question with the prior and the posterior of {ref}`week 2 <week2>` {cite:p}`Catling2018`:

```{math}
:label: eq:w8-bayes
\begin{aligned}
P(\mathrm{life}\,|\,D) &= \frac{P(D\,|\,\mathrm{life})\,P(\mathrm{life})}{P(D)}\\[4pt]
P(D) &= P(D\,|\,\mathrm{life})\,P(\mathrm{life})\\
&\;\; + P(D\,|\,\mathrm{no\ life})\,\left[1-P(\mathrm{life})\right]
\end{aligned}
```

Here $P$ is a probability, the vertical bar means "if", and $D$ is the detection.
The prior $P(\mathrm{life})$ is the probability of life before the detection, and the posterior $P(\mathrm{life}\,|\,D)$ is the probability of life after it.
$P(D\,|\,\mathrm{life})$ is the probability that a planet with life shows the signal.
$P(D\,|\,\mathrm{no\ life})$ is the probability that a planet without life shows it, which is the rate of false positives.
In {ref}`week 1 <week1>` we counted false signals among all candidates, but here we count them among all planets without life.
The numerator is thus the chance of a detection from life, and the denominator $P(D)$ is the chance of a detection from any cause.

```{admonition} Example in numbers
:class: note
In this invented example the probability of life before the detection is 1 percent, and 80 percent of the planets with life show the gas.
If 10 percent of the lifeless planets show it too, the probability after the detection is 7.5 percent.
If only 0.1 percent of them show it, the probability is 89 percent.
```

The same detection can thus mean very little or a lot, depending on the prior and the rate of false positives ({numref}`fig:w8-prior-posterior`).
For K2-18 b we know neither.
The kind of planet determines which gases it produces without life, so the question "which planet is it?" comes before the question "is there life?".

```{figure} ../figures/week8/prior_posterior.avif
:name: fig:w8-prior-posterior
:alt: Two rising curves of the probability of life after a detection, which at 1 percent before the detection reach 89 percent for rare false signals and 7.5 percent for frequent ones.
:width: 75%
:align: center

Probability of life after a detection against the probability before it, from Eq. {eq}`eq:w8-bayes`. In both cases 80 percent of the planets with life show the signal. Solid line: 1 in 1000 lifeless planets shows it too. Dashed line: 1 in 10 does. The two points are the example above. Course-original figure ({script}`week8/prior_posterior`).
```

## The next 20 years, and our answer

### How many second Earths are there?

How many rocky planets in the habitable zone does a star like the Sun have on average?
We know from {ref}`week 3 <week3>` how a survey is corrected for the planets that it misses, and for planets like Earth this correction becomes very uncertain.
The published values range from about 0.02 to about 1 planet per star ({ref}`week 1 <week1>`) {cite:p}`Bryson2025,Fernandes2025`.
Such planets lie at the detection limit of Kepler, so many of the values are extrapolated from larger or hotter planets.
The box around Earth in {numref}`fig:w8-kepler-box` contains one confirmed Kepler planet, and its star is cooler than the Sun.

```{figure} ../figures/week8/kepler_box.avif
:name: fig:w8-kepler-box
:alt: Scatter plot of planet radius against orbital period, with most points below 100 days and a box around Earth at long periods that contains only one other planet.
:width: 80%
:align: center

Orbital period and radius of the confirmed Kepler planets with up to 5 Earth radii, both on logarithmic axes. The box is one definition of planets like Earth, with 237 to 860 days and 0.5 to 1.5 Earth radii {cite:p}`Bryson2025`. The diamond is Kepler-62 f, and the arrow shows the direction of the extrapolation. Values from the NASA Exoplanet Archive {cite:p}`Christiansen2025`, 24 December 2026. Course-original figure ({script}`week8/kepler_box`).
```

### Telescopes that could look for life

Future telescopes aim to observe small planets directly, which requires that they separate the planet from its far brighter star.
The Habitable Worlds Observatory, a planned large space telescope, would look for signs of life on planets of the size of Earth.
The mission concept LIFE would combine the infrared light of several telescopes in space.
In simulations with four telescopes of 2 m, it would find about 25 to 45 planets of 0.5 to 1.5 Earth radii in a wider version of the habitable zone ({numref}`fig:w8-quanz-yield`), most of them around M dwarfs {cite:p}`Quanz2022`.
The range from 25 to 45 does not include the uncertainty of how many such planets each star has.

<!-- Fig. 4 of Quanz et al. 2022 -->
```{figure} ../figures/week8/quanz_2022_yield.avif
:name: fig:w8-quanz-yield
:alt: Two bar charts, in which hot rocky planets and super-Earths are the largest group, while rocky planets in the habitable zone reach 27 on the left and 43 on the right.
:width: 100%
:align: center

Planets that the mission concept LIFE could detect with four telescopes of 2 m, when the search aims at many planets (left) or at rocky planets in the habitable zone (right). Numbers: expected values with statistical errors. "Rocky eHZ": rocky planets in the wide habitable zone. "Exo-Earth Candidates": a stricter choice. Both are also part of the size groups, whose colours show how much starlight the planets receive. Reproduced from {cite:t}`Quanz2022`.
```

A mission that finds no sign of life would still tell us how common life can be at most.
Suppose that 25 rocky planets in the habitable zone can be studied well enough, and that the test never misses life.
A real test can miss life, as on the young Earth without O₂, and then the limit is weaker.
If a fraction $f$ of the planets has life, the chance to find nothing is $(1-f)^{25}$, which is about 5 percent for $f = 0.11$.
Therefore, 25 planets without a sign of life would show, at 95 percent confidence, that fewer than about 11 percent of such planets have life ({numref}`fig:w8-nothing-found`).

```{figure} ../figures/week8/nothing_found.avif
:name: fig:w8-nothing-found
:alt: Curve that falls steeply from almost 100 percent for one tested planet to 11 percent for 25 planets, and then slowly to a few percent for 100 planets.
:width: 70%
:align: center

What we learn if we find nothing. Horizontal axis: number of tested planets without a sign of life. Vertical axis: upper limit, at 95 percent confidence, for the percentage of planets with life. Course-original figure ({script}`week8/nothing_found`).
```

### How unique is Earth?

{ref}`Week 1 <week1>` asked how unique Earth is, and {numref}`fig:w8-unique-answer` shows one answer per week.
Planets that are slightly larger than Earth are common close to their stars.
After the correction for missed planets, there are about 0.16 of them per star like the Sun (4700 to 6500 K), with 1.16 to 1.43 Earth radii and periods below 100 days {cite:p}`Fulton2017`.
Planets between the sizes of Earth and Neptune are frequent, so the processes that build them work around many stars ({ref}`week 3 <week3>`).

For the other six properties in the figure, the answer is not known.
The numbers above count only sizes, and for most of these planets neither the mass nor the air was measured.
The result for TRAPPIST-1 b and c, two planets of one star, does not show how frequent air is.
Moving plates today, a stable climate and life are known only from Earth, and one case does not show how frequent they are.

```{figure} ../figures/week8/unique_answer.avif
:name: fig:w8-unique-answer
:alt: Table of eight properties of Earth, of which only two are marked as common, planets slightly larger than Earth and the growth of small planets, while the other six are marked as not known.
:width: 100%
:align: center

How unique is Earth? One property per week of this course, the answer today, and the reason for it. Course-original figure ({script}`week8/unique_answer`).
```

Week 1 gave four meanings of "like Earth": size, mass, temperature and air.
In size and mass Earth is not alone, because TRAPPIST-1 f has 1.04 Earth masses and 1.05 Earth radii {cite:p}`Agol2021`, but its star is an M dwarf.
The temperature of a small planet can be measured only when it is hotter than Earth, and no spectrum shows air like ours.
We know no second Earth, but our methods could hardly find one.

## How sure are we?

```{table} Four claims of this week with their evidence.
:name: tab:w8-evidence

| Claim | What was measured | What was assumed | How sure |
|---|---|---|---|
| A rocky planet with the right atmosphere can have liquid water between about 0.99 and 1.67 au from a star like the Sun {cite:p}`Kopparapu2013`. | The starlight and the climate of Earth, and laboratory data on how H₂O and CO₂ absorb light. | An atmosphere of N₂, CO₂ and H₂O, a model in one dimension without clouds, and a carbon cycle that adjusts the CO₂. | **Medium.** The physics of the edges is understood, but clouds and winds, which this model leaves out, can move the inner edge. The CO₂ thermostat is not tested on any exoplanet, and in one climate model it can fail in the outer part of the zone {cite:p}`Graham2024`. |
| O₂ can be a sign of life on a rocky exoplanet, but only together with information about the planet and its star {cite:p}`Gumsley2017,Meadows2018,Luger2015`. | The rise of O₂ in the rocks of Earth about 2.4 billion years ago. | Life on other planets also makes O₂, and models of lifeless planets include all important ways to make and to remove O₂. | **Medium.** The case of Earth is strong. The lifeless ways to O₂ come from models, and no O₂ has been detected on any rocky exoplanet. |
| The atmosphere of K2-18 b contains methane and CO₂ {cite:p}`Hu2025,Madhusudhan2023,Schmidt2025`. | The size of the planet in transit at near infrared wavelengths with JWST. | Star spots, clouds and the noise of the instrument are described well enough in the models. | **High** for methane, which several teams find in different data reductions. **Medium** for CO₂: in one study, still a preprint, all three retrieval codes find odds better than 100 to 1, but another team did not find it in the first spectrum. The amounts are less certain. |
| The atmosphere of K2-18 b contains DMS or DMDS (disputed) {cite:p}`Madhusudhan2025,Luque2025,Hu2025`. | Small changes of the transit depth between about 6 and 12 micrometres with JWST. | The features come from the planet and not from noise, and no other molecule can explain them. | **Low.** The first team gives 3 sigma. A joint analysis of three JWST instruments and a study with four more transits find no strong evidence, and the result depends on the data reduction and on the molecules in the model. |
```

## Where beginners get lost

- **A planet in the habitable zone is not necessarily habitable.** The zone says only that liquid water is possible if the planet has the right atmosphere.
- **A detection at 3 sigma does not mean life with a probability of 99.7 percent.** The value compares a model with the molecule to a model without it, and even for the molecule it is too optimistic ({ref}`week 2 <week2>`). It does not include errors in the data reduction, molecules that are missing in the model, or lifeless sources of the gas.
- **O₂ does not prove life, and a planet without O₂ can be alive.** Lifeless planets can accumulate O₂ in some models, and Earth had life for a long time with very little O₂.
- **K2-18 b is not known to be an ocean planet, and it is not like Earth.** It has 2.6 Earth radii and an atmosphere with much hydrogen. If it is rich in water, as a recent study suggests, this water can be an ocean or a part of a thick envelope of gas.

## Open questions

- **Can a rocky planet of a small star keep its atmosphere and its water for billions of years?** Start with {cite:t}`Luger2015`, {cite:t}`Glidden2025` and {cite:t}`Yang2013`.
- **Does the carbon cycle keep the climate stable on planets other than Earth?** Start with {cite:t}`Walker1981`, {cite:t}`Kasting1993` and {cite:t}`Graham2024`.
- **Which planet is K2-18 b: does it have an ocean of water, an ocean of magma or only deep gas?** Start with {cite:t}`Hu2025`, {cite:t}`Schmidt2025`, {cite:t}`Rigby2024` and {cite:t}`Leconte2024`.

```{admonition} Links to the other weeks
:class: seealso
- {ref}`Week 1 <week1>` gave the albedo, the equilibrium temperature, M dwarfs, locked rotation and the detection bias.
- {ref}`Week 2 <week2>` explained transmission spectra, star spots, retrievals, the prior and the posterior.
- {ref}`Week 3 <week3>` explained the occurrence rate.
- {ref}`Week 4 <week4>` explained the escape of hydrogen.
- {ref}`Week 5 <week5>` explained the greenhouse effect, the runaway greenhouse and the magma ocean.
- {ref}`Week 6 <week6>` explained plates and volcanoes.
- {ref}`Week 7 <week7>` asked whether the planets of TRAPPIST-1 have air.
```

## References

```{bibliography}
:filter: docname in docnames
```

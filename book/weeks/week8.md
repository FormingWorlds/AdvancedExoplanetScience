(week8)=

# Week 8: Habitability and biosignatures

What makes a planet habitable, and which signs of life we could detect from a distance.

## Sessions

| Session | Date | Time | Room | Led by |
|---|---|---|---|---|
| Lecture | Tue 30 Mar | 13:00 to 15:00 | 5419.0257 | Tim Lichtenberg |
| Tutorial | Thu 1 Apr | 11:00 to 13:00 | 5419.0257 | Ioannis Panagiotou |
| Exam review | Fri 2 Apr | 15:00 to 17:00 | 5419.0257 | Emeline Decocq, Saphira Brandenberger |

The tutorial and the last session prepare you for the {doc}`exam <../exam>`: the Friday session is a review session.

## Materials

| Material | Link |
|---|---|
| Lecture slides | [Slides of week 8 (PDF)](../_static/slides/week8.pdf) |
| Papers for the student talks | Coming soon |
| Worksheet | Coming soon |

```{admonition} Learning goals
:class: tip
After this week you can

- explain what sets the two edges of the habitable zone, and what the zone does not say about a planet,
- describe how rock, rain and volcanoes can keep a climate stable, and why this may fail on other planets,
- give reasons why a gas can be a sign of life, and find ways in which a lifeless planet can make the same gas,
- compare three pictures of the planet K2-18 b with the data, and use Bayes' theorem to judge a claimed sign of life.
```

This is the last chapter of the course, and it brings the earlier weeks together.
You do not need any course in biology or geology.
From biology we use three ideas: what life needs, how living things get energy, and which gases they release.
From geology we use one cycle, and we build it step by step.
The question of the week is: where can life exist, and how could we see it?

## What life needs, and where water can be liquid

### Three needs of life as we know it

We know life from one planet only.
All of it needs three things ({numref}`fig:w8-life-needs`).
The first is liquid water, in which molecules can move, meet and react.
The second is a source of energy, for example the light of a star or a chemical reaction.
The third is a small number of chemical elements, such as carbon, nitrogen and phosphorus, because living things are built from them.
Life on other planets may be different, but we would not know what to look for.
Astronomers therefore start from "life as we know it" and accept that they could miss something.

```{figure} ../figures/week8/life_needs.avif
:name: fig:w8-life-needs
:width: 100%
:align: center

Three needs of life as we know it, and whether we can test each one on a rocky exoplanet today. Water vapour in an atmosphere can show up in a spectrum, but vapour is not an ocean. Course-original figure ({script}`week8/life_needs`).
```

Of the three needs, liquid water is the one that depends most on where a planet is.
It asks for a surface that is neither too hot nor too cold, and for enough air above it, because water without air pressure boils or freezes.
The first question is therefore how warm a planet is.

### The energy balance, once more

{ref}`Week 1 <week1>` introduced the equilibrium temperature: the temperature at which a planet emits as much heat as it absorbs from its star.
For Earth, which reflects about 30 percent of the sunlight, this gives about 255 K, or -18 °C.
The real mean temperature of the surface is about 288 K, or 15 °C ({numref}`fig:w8-earth-balance`).
The gases that absorb infrared light, mostly water vapour and CO₂, make up the difference of about 33 K.
This is the greenhouse effect of {ref}`week 5 <week5>`.
So Earth has oceans because of its distance from the Sun and because of its air.
The distance alone would leave it frozen.

```{figure} ../figures/week8/earth_balance.avif
:name: fig:w8-earth-balance
:width: 100%
:align: center

Left: Earth absorbs sunlight and emits heat. Right: the temperature that follows from this balance without a greenhouse effect, for a reflected part of 30 percent, and the real mean temperature of the surface. The bars begin at 200 K. Course-original figure ({script}`week8/earth_balance`).
```

### The habitable zone

The **habitable zone** is the range of distances from a star where a rocky planet with an atmosphere like that of Earth can have liquid water on its surface.
"Like that of Earth" means here an atmosphere of N₂, CO₂ and H₂O.
{cite:t}`Kasting1993` gave the classic definition of the zone, in which the amount of CO₂ adjusts itself and keeps the climate stable between the two edges.
{cite:t}`Kopparapu2013` calculated the edges again with better data on how H₂O and CO₂ absorb light.
Their model has one dimension, which means that it follows only the height in the atmosphere, and it has no clouds.
For the Sun the zone goes from 0.99 to 1.70 au ({numref}`fig:w8-habitable-zone`).
In this model Earth is very close to the inner edge.

```{figure} ../figures/week8/habitable_zone.avif
:name: fig:w8-habitable-zone
:width: 100%
:align: center

The habitable zone of the Sun in a model without clouds. The horizontal axis is the distance from the Sun. The edges at 0.99 and 1.70 au are from {cite:t}`Kopparapu2013`. The sizes of the Sun and the planets are not to scale. Course-original figure ({script}`week8/habitable_zone`).
```

The two edges have different causes.
Closer to the star the surface is warmer, more water evaporates, and water vapour is itself a greenhouse gas.
When the surface reaches about 340 K in the model, much water vapour rises to the high layers of the air.
There the ultraviolet light of the star splits it, and the hydrogen escapes, as in {ref}`week 4 <week4>`.
The planet slowly loses its water, and this sets the **inner edge**.
The runaway greenhouse of {ref}`week 5 <week5>`, in which the oceans evaporate completely, starts a little closer to the star, at 0.97 au.

Far from the star a planet needs more CO₂ to stay warm.
But CO₂ does two things: it absorbs infrared light, and in large amounts it also scatters starlight back to space.
At a pressure of about 8 bar the second effect wins, and more CO₂ no longer helps.
This largest possible warming by CO₂ sets the **outer edge**.

Clouds change the picture, and mostly at the inner edge.
Clouds of water reflect sunlight, so the real inner edge is probably closer to the Sun.
Models in three dimensions, which can form clouds and winds, try to find out how much closer.

The light of the star also matters.
A star with less light has a zone that is closer to it.
The distance $d$ of an edge is

```{math}
:label: eq:w8-distance
d = 1\,\mathrm{au}\,\sqrt{\frac{L/L_\odot}{S_\mathrm{eff}}}
```

Here $L$ is the light that the star emits per second, $L_\odot$ is the same quantity for the Sun, and $S_\mathrm{eff}$ is the starlight that a planet at this edge receives, in units of the sunlight at Earth {cite:p}`Kopparapu2013`.

```{admonition} Example in numbers
:class: note
For the Sun, $L/L_\odot = 1$.
The edges are at $S_\mathrm{eff} = 1.014$ and $0.344$, which gives 0.99 and about 1.70 au.
A small red star with 0.003 of the light of the Sun would have edges at 0.054 and 0.093 au if we used the same limits.
But a star of 3200 K emits mostly infrared light, which warms a planet better.
Its limits are $S_\mathrm{eff} = 0.86$ and $0.23$, and the edges are at 0.059 and 0.114 au.
```

{numref}`fig:w8-kopparapu-zones` shows this for all stars from red dwarfs to stars hotter than the Sun.
Read it from left to right: the starlight decreases, so the planets at the right are colder.
A planet in the green area is in the habitable zone of its star.

<!-- Fig. 8 of Kopparapu et al. 2013 -->
```{figure} ../figures/week8/kopparapu_2013_zones.avif
:name: fig:w8-kopparapu-zones
:width: 80%
:align: center

The habitable zone for different stars. Horizontal axis: starlight that the planet receives, relative to Earth, with the strongest light on the left. Vertical axis: temperature of the star. The green area is the habitable zone. The lines "recent Venus" and "early Mars" are wider limits, taken from the time when these planets may last have had liquid water. A question mark shows a planet whose existence was disputed. Reproduced from {cite:t}`Kopparapu2013`.
```

The name of the zone promises more than it can give.
Mars, at 1.52 au, is inside the limits of {numref}`fig:w8-habitable-zone`, and its surface is cold and dry.
If we know only that an exoplanet is in the habitable zone, we know one thing: its distance ({numref}`fig:w8-zone-checklist`).
Whether it has air, water or life is a separate question for each planet.

```{figure} ../figures/week8/zone_checklist.avif
:name: fig:w8-zone-checklist
:width: 70%
:align: center

What the statement "this planet is in the habitable zone" tells us. Only the distance from the star is known. Course-original figure ({script}`week8/zone_checklist`).
```

## A stable climate: rock, rain and carbon dioxide

### The carbon cycle as a thermostat

Water has been liquid on Earth for most of its history, although the young Sun was fainter than today.
Something must have adjusted the climate.
{cite:t}`Walker1981` proposed that the answer is a slow chemical cycle between air and rock.
It is called the **carbonate-silicate cycle**, after the two kinds of rock that take part.
Silicates are the common rocks of continents and sea floors.
A **carbonate** is a mineral that holds CO₂, and limestone is the best known example.

Follow the CO₂ through {numref}`fig:w8-carbon-cycle`.
Volcanoes bring it into the air.
Rain dissolves a little of it and becomes a weak acid.
This acid attacks silicate rock on land, a reaction that is called **weathering**.
Rivers carry the products to the ocean, where they form carbonate that sinks to the sea floor.
The moving plates of {ref}`week 6 <week6>` take a part of the sea floor down into the mantle.
There the carbonate becomes hot and gives up its CO₂, and volcanoes bring it back.

```{figure} ../figures/week8/carbon_cycle.avif
:name: fig:w8-carbon-cycle
:width: 100%
:align: center

Left: the path of CO₂ from volcanoes through air, rain, rock and ocean into the mantle and back. Not to scale. Right: why this cycle can act as a thermostat. In a warm climate the reaction with rock is faster, the CO₂ in the air decreases, and the planet cools. In a cold climate all steps go the other way. Idea: {cite:t}`Walker1981`. Course-original figure ({script}`week8/carbon_cycle`).
```

The cycle can regulate the climate because one of its steps depends on temperature.
In a warm climate the reaction with rock is faster and there is more rain, so CO₂ leaves the air faster, and the planet cools.
In a cold climate the reaction is slower, but the volcanoes continue, so CO₂ builds up and the planet warms.
In an extreme case, a planet covered with ice would have almost no weathering.
At the present rate, volcanoes would then add 1 bar of CO₂ in only 20 million years, and the ice would melt {cite:p}`Walker1981`.
A room thermostat needs minutes, and this one needs a very long time.
It also does not hold the temperature exactly.
The authors call their numbers speculative, and they say that the cycle can stabilise the temperature partially.

The habitable zone depends on this idea more than its name shows.
The outer edge at 1.70 au assumes that a cold planet collects several bar of CO₂, and only a working carbon cycle would do that.
Nobody has seen this cycle on another planet.
{cite:t}`Graham2024` tested it with a climate model in three dimensions for planets near the outer edge.
There the cycle can fail.
Evaporation needs energy, and far from the star there is little of it.
When CO₂ increases in this regime, the rain decreases, so less CO₂ is removed although the planet is warmer.
{numref}`fig:w8-thermostat-curve` shows the consequence.
On the falling side of the curve, a small rise of CO₂ leads to a further rise, and the thermostat drives the climate away from its balance.

```{figure} ../figures/week8/thermostat_curve.avif
:name: fig:w8-thermostat-curve
:width: 75%
:align: center

Schematic curve, without a scale: removal of CO₂ by rock against CO₂ in the air. The grey line is the constant supply by volcanoes. The arrows at the bottom show how the CO₂ changes. Left of the peak the climate returns to the round point. Right of the peak it moves away from the triangle. Idea: Fig. 10 of {cite:t}`Graham2024`. Course-original figure ({script}`week8/thermostat_curve`).
```

The failure is itself uncertain.
It appears with one of the two formulas that the authors used for the reaction with rock.
With the older formula, which follows {cite:t}`Walker1981`, weathering increases with CO₂ in all their simulations and the thermostat works.
Their climate model also has no clouds.
We know the cycle from Earth, and for all other planets the thermostat is a hypothesis.

### Planets around small stars

Most rocky planets whose air we can study today orbit M dwarfs, the small red stars of {ref}`week 1 <week1>`.
Their habitable zone is very close to the star, and this has two effects.

The first effect may help.
Such a planet probably has locked rotation, so one side always faces the star.
{cite:t}`Yang2013` studied this case with climate models in three dimensions.
Warm, moist air rises all the time below the star and forms thick clouds there ({numref}`fig:w8-yang-clouds`).
These clouds reflect the starlight before it reaches the ground.
At 1600 W/m², which is more than Earth receives, they cool the planet of the model by 73 K.
In the models, such a planet can keep a mild surface at twice the starlight that older limits allowed.
The effect is weaker when the planet rotates faster.

<!-- Fig. 1 of Yang et al. 2013 -->
```{figure} ../figures/week8/yang_2013_clouds.avif
:name: fig:w8-yang-clouds
:width: 90%
:align: center

Clouds in a climate model, for a planet with locked rotation (left) and for one that rotates six times per orbit (right). Top: part of the sky covered by high clouds. Bottom: the same for low clouds. The black dot is the place where the star is directly overhead. Both planets receive 1400 W/m². Reproduced from {cite:t}`Yang2013`.
```

The second effect is a danger.
A small star needs a long time to become a normal star, and during this time it shrinks and is 10 to 100 times brighter than later {cite:p}`Luger2015`.
{numref}`fig:w8-young-star` shows the light of a star with 0.1 solar masses.
A planet that forms after about 10 million years at the place of the later habitable zone receives far too much light at first.
Its water evaporates, and the hydrogen of the water escapes.
This phase lasts from about 10 million years for the most massive M dwarfs to about 1 billion years for the smallest ones.
In the calculations a planet can lose several times the water of all oceans of Earth.
A planet can therefore be in the habitable zone today and still be dry.
If it formed with much more water than Earth, some of it can remain.

```{figure} ../figures/week8/young_star.avif
:name: fig:w8-young-star
:width: 75%
:align: center

Light of a star with 0.1 solar masses against its age. Both axes are logarithmic. The light is given in units of the limit above which a planet at the inner edge of the later habitable zone loses its oceans (dashed line). In the shaded time a planet can exist, but it is too hot. Values read from Fig. 8 of {cite:t}`Luger2015`. Course-original figure ({script}`week8/young_star`).
```

TRAPPIST-1 e is the best test case that we have.
It is a rocky planet with 0.92 Earth radii in the habitable zone of a very small star, and it receives 0.65 of the starlight that Earth receives {cite:p}`Christiansen2025`.
{ref}`Week 7 <week7>` showed that its inner neighbours b and c have no thick atmosphere with a strong greenhouse effect.
{cite:t}`Glidden2025` analysed four transits of planet e with JWST ({numref}`fig:w8-glidden-trappist`).
Spots on the star change the spectrum from one transit to the next, and these changes had to be removed first.
What remains agrees with a bare rock, and also with an atmosphere of N₂ and a little methane.
The authors write that they have no strong evidence for or against an atmosphere.
More transits are being observed.

<!-- Fig. 4, top panel, of Glidden et al. 2025 -->
```{figure} ../figures/week8/glidden_2025_trappist.avif
:name: fig:w8-glidden-trappist
:width: 95%
:align: center

Transmission spectrum of TRAPPIST-1 e from four transits, after a correction for the spots of the star. Horizontal axis: wavelength in micrometres. Vertical axis: change of the transit depth in parts per million. The dotted line is a planet without an atmosphere, and the coloured curves are models with N₂ and CH₄. The points cannot decide between them. Reproduced from {cite:t}`Glidden2025`.
```

## Signs of life, and how nature can imitate them

### What a biosignature is

Living things need a steady supply of energy.
They take in substances, change them in chemical reactions, and release what they do not need.
All these reactions together are the **metabolism**.
The waste is often a gas, and if enough living things release it, the air of the whole planet changes.
A **biosignature** is a substance or a pattern that life can produce and that we can observe.
It is a hint and not a proof, because something else may produce it too.
Two errors are possible.
A **false positive** is a signal that looks like life but has another cause.
A **false negative** is a planet with life that shows no signal.
Oxygen is the best example for both.

### Oxygen

Almost all O₂ in the air of Earth comes from **photosynthesis**.
Plants and many microbes use the energy of light to build sugar from CO₂ and water, and O₂ is the waste.
Without life, light still splits some water vapour high in the air, but on Earth this makes at least a million times less O₂ {cite:p}`Meadows2018`.
O₂ also reacts easily with rock and with volcanic gas.
If photosynthesis stopped, the O₂ would slowly disappear.

The history of Earth is a warning for the search ({numref}`fig:w8-oxygen-history`).
Life has existed for at least 3.5 billion years, and photosynthesis that makes O₂ for about 3 billion years {cite:p}`Meadows2018`.
Yet the air held almost no O₂ for a long time.
{cite:t}`Gumsley2017` dated volcanic rocks in South Africa that lie directly on top of deposits of an old global ice age.
From this they found that the rise of O₂ began between 2.46 and 2.43 billion years ago.
The rise was not smooth: the O₂ crossed the level of one part in 100,000 of today's value several times during about 200 million years before it stayed above it.
Later it was low again for about a billion years.
A distant observer would have seen a living planet without a clear sign of O₂ for most of its history.
This is a false negative.

```{figure} ../figures/week8/oxygen_history.avif
:name: fig:w8-oxygen-history
:width: 100%
:align: center

O₂ in the air of Earth against time, relative to today. The vertical axis is logarithmic, and the blue area is the range that the data and models allow. The orange line marks the start of the rise {cite:p}`Gumsley2017`. The bars at the top show how long life and photosynthesis have existed. The oldest traces of life are uncertain. Ranges after {cite:t}`Meadows2018`. Course-original figure ({script}`week8/oxygen_history`).
```

What would the observer see today?
{numref}`fig:w8-earth-spectrum` shows a simple model of the sunlight that Earth sends back to space.
O₂ makes a narrow and deep band at 0.76 micrometres.
Ozone (O₃), which forms from O₂, blocks the ultraviolet light and weakens the orange light.
Water vapour gives the wide bands in the infrared.
Methane is hard to see in the air of today because there is so little of it.

```{figure} ../figures/week8/earth_spectrum.avif
:name: fig:w8-earth-spectrum
:width: 100%
:align: center

Simple model of the light that Earth reflects, relative to the light that it receives. Horizontal axis: wavelength. Each dip is a band of the gas that is written next to it. The model is a smooth curve with absorption bands, whose positions and depths follow the simulated spectrum in {cite:t}`Meadows2018`; the positions of the methane bands are from {cite:t}`Glidden2025`. Course-original figure ({script}`week8/earth_spectrum`).
```

A lifeless planet can also collect O₂, and you know all the steps already ({numref}`fig:w8-oxygen-without-life`).
Ultraviolet light splits water, the light hydrogen escapes, and the oxygen stays.
On a planet of a young small star this can happen to a whole ocean.
The oxygen in one ocean of Earth would give an atmosphere with about 240 bar of O₂ {cite:p}`Luger2015`.
How much of it remains depends on the ground.
Rock, magma and volcanic gas can take up the oxygen again, and the models differ in how fast this happens.

```{figure} ../figures/week8/oxygen_without_life.avif
:name: fig:w8-oxygen-without-life
:width: 100%
:align: center

Three steps that can give a planet much O₂ without life. Schematic, not to scale. Idea: {cite:t}`Luger2015`. Course-original figure ({script}`week8/oxygen_without_life`).
```

{cite:t}`Meadows2018` reviewed the known ways to a false positive and a false negative of O₂.
Their conclusion is that O₂ remains a very good biosignature if we also know its context: the star, the other gases and the surface of the planet.

### Methane, and gases that do not belong together

Some gases destroy each other.
O₂ and methane react, so a planet with both needs a source that replaces them all the time.
On Earth this source is life.
Such a pair tells more than either gas alone.

Before the rise of O₂, the young Earth had another pair: methane together with CO₂.
{cite:t}`Thompson2022` asked when methane is a convincing sign of life.
On a rocky planet at a star like the Sun, light destroys the methane in the air in less than about 1 million years, so it must be replaced.
Life on Earth releases about 480 million tonnes per year.
Volcanoes on land release less than one ten-thousandth of this.
Reactions of water with rock and the impacts of asteroids and comets can also make methane ({numref}`fig:w8-thompson-methane`), but on Earth today all of them are small.

<!-- Fig. 2 of Thompson et al. 2022 -->
```{figure} ../figures/week8/thompson_2022_methane.avif
:name: fig:w8-thompson-methane
:width: 60%
:align: center

Sources of methane without life: volcanoes, reactions of water with rock, and impacts. "Fe" marks where the iron comes from that makes these reactions possible. Reproduced from {cite:t}`Thompson2022`, © 2022 Elena Hartley.
```

Other planets may have stronger volcanoes with other gases.
Here a third gas helps.
Volcanoes that release much methane probably also release much CO, and microbes can use CO as food ({numref}`fig:w8-methane-table`).
Methane with CO₂ and with little CO is therefore a possible sign of life on a rocky planet.
The rule holds only for rocky planets, so it does not apply to K2-18 b, the planet of the next section.

```{figure} ../figures/week8/methane_table.avif
:name: fig:w8-methane-table
:width: 90%
:align: center

Two sources of an atmosphere with much methane on a rocky planet. The size of the disks shows the amount of each gas and is only schematic. The grey column, CO, shows the difference. Idea: {cite:t}`Thompson2022`. Course-original figure ({script}`week8/methane_table`).
```

## Case study: which planet is K2-18 b?

### One mass, one radius, three pictures

The planet K2-18 b orbits an M dwarf at a distance of 124 light years, once every 33 days {cite:p}`Christiansen2025`.
It has 2.6 Earth radii and 8.6 Earth masses, and it receives about as much starlight as Earth ({numref}`fig:w8-k2-18b-size`).
Its density is about 2.7 g/cm³, between that of rock and that of Neptune.
{ref}`Week 6 <week6>` explained why such a density does not give a unique composition.
Three pictures of the planet compete ({numref}`fig:w8-three-models`).

```{figure} ../figures/week8/k2_18b_size.avif
:name: fig:w8-k2-18b-size
:width: 90%
:align: center

Earth, K2-18 b and Neptune at the same scale, with their radii in units of Earth. Below: light of the star that arrives at each planet. Radius of K2-18 b from {cite:t}`Madhusudhan2023`, starlight from the NASA Exoplanet Archive {cite:p}`Christiansen2025`. Course-original figure ({script}`week8/k2_18b_size`).
```

The first picture is an ocean of water below a thin layer of hydrogen.
Such a planet is called a **hycean** planet, from "hydrogen" and "ocean".
The second picture is an ocean of magma below a thick layer of hydrogen, which keeps the rock hot enough to stay molten.
The third picture is a gas-rich planet, a small relative of Neptune.
Its deep atmosphere becomes hotter and denser toward the inside, and there is no water surface at all.
Only in the first picture could life as we know it have an ocean to live in.

```{figure} ../figures/week8/three_models.avif
:name: fig:w8-three-models
:width: 100%
:align: center

Three pictures of K2-18 b with the same mass and radius, cut open on their right side. The thickness of the layers is only schematic. Course-original figure ({script}`week8/three_models`).
```

### The gases as a test

We cannot see the surface, but the surface changes the gases above it.
The first JWST spectrum of the planet covered 0.9 to 5.2 micrometres.
{cite:t}`Madhusudhan2023` found methane at 5 sigma and CO₂ at 3 sigma, and they found no ammonia.
Ammonia (NH₃) is expected in a deep, cool atmosphere of hydrogen, but it dissolves in water.
The authors concluded that an ocean of water fits these gases.

Magma can do the same.
{cite:t}`Shorttle2024` calculated that nitrogen dissolves very well in magma below hydrogen, so ammonia disappears from the air in this case too.
Their models agree with the spectrum at about 3 sigma, and the authors call the magma ocean as credible as the ocean of water.
The test between the two is the ratio of CO₂ to CO, which should be lower above magma.

{cite:t}`Schmidt2025` then analysed the same data again.
They used 60 different treatments of the data, to see which results depend on the choices of the authors.
Methane was confirmed, at about 4 sigma.
CO₂ was not.
Their gases can be explained by a gas-rich planet with little oxygen, without a surface of water.

{numref}`fig:w8-models-and-data` compares the three pictures with the data.
None of them passes all tests without help.

- **The ocean of water needs a bright planet.** {cite:t}`Leconte2024` calculated that the hydrogen would make the planet too hot for an ocean unless it reflects more than 50 to 60 percent of the starlight ({numref}`fig:w8-ocean-albedo`). Earth reflects 30 percent. Haze could do it, but so much haze would also weaken the methane bands, and the observed bands are strong. The methane of a planet with a thin atmosphere would also need a source.
- **The ocean of magma may not fit the gases.** {cite:t}`Rigby2024` built a second model of this case. It gives much less CO₂ than the first analysis had found, and the authors conclude that the magma ocean does not fit. The comparison uses the CO₂ that is now disputed.
- **The gas-rich planet should show ammonia.** It should also show more water vapour than the data allow. This picture needs a process that removes nitrogen, and magma at the bottom of the gas is one candidate. The second and the third picture can therefore overlap.

```{figure} ../figures/week8/models_and_data.avif
:name: fig:w8-models-and-data
:width: 100%
:align: center

What three pictures of K2-18 b expect for four gases, and what the JWST data show (last row). "Not found" means that the amount is below an upper limit, and not that the gas is absent. Predictions from {cite:t}`Madhusudhan2023`, {cite:t}`Shorttle2024`, {cite:t}`Rigby2024` and {cite:t}`Schmidt2025`. Course-original figure ({script}`week8/models_and_data`).
```

```{figure} ../figures/week8/ocean_albedo.avif
:name: fig:w8-ocean-albedo
:width: 70%
:align: center

How much starlight K2-18 b must reflect to have an ocean of water. Below about 0.5 to 0.6 the water is too hot in the model of {cite:t}`Leconte2024`. The triangle marks the albedo of Earth. Course-original figure ({script}`week8/ocean_albedo`).
```

Today the question of the title has no answer.
Better spectra near 4 micrometres, where CO₂ and CO absorb, are the next step.

### A claimed sign of life

In 2025 the first team published a new spectrum from 6 to 12 micrometres ({numref}`fig:w8-madhusudhan-claim`).
{cite:t}`Madhusudhan2025` explained its shape with **dimethyl sulfide** (DMS) or dimethyl disulfide (DMDS), at 3 sigma.
On Earth these molecules come from life, mostly from microbes in the sea.
The team itself asked for more observations to confirm the result.

<!-- Fig. 2 of Madhusudhan et al. 2025 -->
```{figure} ../figures/week8/madhusudhan_2025_claim.avif
:name: fig:w8-madhusudhan-claim
:width: 75%
:align: center

The spectrum behind the claim of 2025. Horizontal axis: wavelength in micrometres. Vertical axis: transit depth in percent. Brown points with error bars: data. Blue line and shaded bands: model with DMS and DMDS and its uncertainty. The black lines mark where these molecules absorb. Reproduced from {cite:t}`Madhusudhan2025`.
```

{cite:t}`Luque2025` put all JWST data of the planet together, from 0.6 to 12 micrometres, and used several data reductions and models ({numref}`fig:w8-luque-test`).
They found no significant evidence for either molecule.
Ethane, a simple gas that forms without life, fits the data equally well.
The small preference for DMS appears only when the model contains few other molecules, and it changes with the data reduction.
The authors estimate that about 25 more transits are needed to separate the claimed signal from a flat line at 3 sigma.

<!-- Fig. 3, upper two panels, of Luque et al. 2025 -->
```{figure} ../figures/week8/luque_2025_test.avif
:name: fig:w8-luque-test
:width: 100%
:align: center

All JWST data of K2-18 b together. Horizontal axis: wavelength in micrometres, logarithmic. Vertical axis: transit depth in parts per million. The two panels use different reductions of the same observations. The curves are models without DMS and DMDS, with them, and with much ethane (dashed), and they are almost the same. Reproduced from {cite:t}`Luque2025`.
```

### From a detection to a probability

Suppose that a molecule is detected without doubt.
How probable is life then?
{cite:t}`Catling2018` proposed to answer this with **Bayes' theorem**, which you know from {ref}`week 2 <week2>`:

```{math}
:label: eq:w8-bayes
P(\mathrm{life}\,|\,D)=\frac{P(D\,|\,\mathrm{life})\,P(\mathrm{life})}{P(D\,|\,\mathrm{life})\,P(\mathrm{life})+P(D\,|\,\mathrm{no\ life})\,\left[1-P(\mathrm{life})\right]}
```

$D$ is the detection.
$P(\mathrm{life})$ is the prior, the probability of life before the detection, and $P(\mathrm{life}\,|\,D)$ is the posterior, the probability after it.
$P(D\,|\,\mathrm{life})$ says how often a planet with life shows the signal, and $P(D\,|\,\mathrm{no\ life})$ says how often a lifeless planet shows it.
All terms use what we know about the star and the planet.

```{admonition} Example in numbers
:class: note
The numbers are invented.
The probability of life before the detection is 1 percent, and 80 percent of the planets with life show the gas.
If 10 percent of the lifeless planets show it too, the probability after the detection is 7.5 percent.
If only 0.1 percent of them do, it is 89 percent.
```

The same detection can thus mean almost nothing or a lot ({numref}`fig:w8-prior-posterior`).
The rate of false positives decides, and for K2-18 b nobody knows it.
To say how often a lifeless planet makes a gas, we must first know what kind of planet it is.
For this reason the question "which planet is it?" comes before the question "is it alive?".

```{figure} ../figures/week8/prior_posterior.avif
:name: fig:w8-prior-posterior
:width: 75%
:align: center

Probability of life after a detection against the probability before it, from Eq. {eq}`eq:w8-bayes`. In both cases 80 percent of the planets with life show the signal. Solid line: 1 in 1000 lifeless planets shows it too. Dashed line: 1 in 10 does. The two points are the example in the text. Course-original figure ({script}`week8/prior_posterior`).
```

## The next 20 years, and our answer

### How many second Earths are there?

How many stars like the Sun have a rocky planet in the habitable zone?
{ref}`Week 3 <week3>` explained how a survey corrects for the planets that it misses.
For planets like Earth this correction becomes a guess.
{cite:t}`Bryson2025` explain why the published values differ by more than a factor of 10.
Such planets lie just below the detection limit of Kepler, the best survey for this question.
In the region of period and radius around Earth that is marked in {numref}`fig:w8-kepler-box`, there is one confirmed Kepler planet, and its star is cooler than the Sun.
All values therefore extrapolate from hotter and larger planets, and each team does this in its own way.

```{figure} ../figures/week8/kepler_box.avif
:name: fig:w8-kepler-box
:width: 80%
:align: center

Orbital period and radius of the confirmed Kepler planets. Both axes are logarithmic. The box is one definition of planets like Earth, with 237 to 860 days and 0.5 to 1.5 Earth radii {cite:p}`Bryson2025`. The arrow shows the direction of the extrapolation. Values from the NASA Exoplanet Archive {cite:p}`Christiansen2025`, 24 December 2026. Course-original figure ({script}`week8/kepler_box`).
```

### Telescopes that could look for life

The next step is to observe small planets directly, without a transit.
A telescope must then separate the planet from its star, which is far brighter.
The Habitable Worlds Observatory (HWO), a large space telescope that is planned, would look for signs of life on planets of the size of Earth.
The mission concept LIFE would combine the infrared light of several telescopes in space and measure the heat of the planets.
{cite:t}`Quanz2022` simulated what LIFE could find with four telescopes of 2 m ({numref}`fig:w8-quanz-yield`).
They expect about 25 to 45 rocky planets in the habitable zone, most of them at M dwarfs.

<!-- Fig. 4 of Quanz et al. 2022 -->
```{figure} ../figures/week8/quanz_2022_yield.avif
:name: fig:w8-quanz-yield
:width: 100%
:align: center

Number of planets that the mission concept LIFE could detect, for two ways to plan the search. The groups are sizes of planets, and the colours and patterns show how much starlight they receive. The first bar ("Rocky eHZ") counts the rocky planets in the habitable zone with its wide limits. Reproduced from {cite:t}`Quanz2022`.
```

What if such a mission finds nothing?
This would be a result too.
If a fraction $f$ of the planets has life and the test never misses it, the chance to find nothing on 25 planets is $(1-f)^{25}$.
For $f = 0.11$ this chance is only 5 percent.
So 25 planets without a sign of life would tell us, at 95 percent confidence, that fewer than about 11 percent of such planets have life ({numref}`fig:w8-nothing-found`).
A real test can miss life, as the history of O₂ on Earth shows, and then the limit is weaker.

```{figure} ../figures/week8/nothing_found.avif
:name: fig:w8-nothing-found
:width: 70%
:align: center

What we learn if we find nothing. Horizontal axis: number of tested planets without a sign of life. Vertical axis: upper limit, at 95 percent confidence, for the percentage of planets with life. The test is assumed never to miss life. Course-original figure ({script}`week8/nothing_found`).
```

### How unique is Earth?

This was the question of {ref}`week 1 <week1>`.
{numref}`fig:w8-unique-answer` collects one property of Earth per week and what we know about it today.
Rocky planets are common: the archive lists more than 400 planets between 0.8 and 1.25 Earth radii {cite:p}`Christiansen2025`.
Plate tectonics is perhaps rare, because in the solar system only Earth has it today.
For most other properties we do not know the answer yet.
We do not know whether a planet with an ocean, a stable climate and life is common, or whether Earth is the only one.

Compare this with the first week.
There, "we do not know" had a simple reason: we could not find small planets.
Today we can find them, and for some of them we can ask whether they have air.
The question has become one that measurements can answer, and this is the progress of the last 30 years.

```{figure} ../figures/week8/unique_answer.avif
:name: fig:w8-unique-answer
:width: 100%
:align: center

How unique is Earth? One property per week of this course, the answer today, and the reason for it. Circles: common. Squares: not known. Triangle: perhaps rare. Course-original figure ({script}`week8/unique_answer`).
```

## How sure are we?

```{table} Four claims of this week with their evidence.
:name: tab:w8-evidence

| Claim | What was measured | What was assumed | How sure |
|---|---|---|---|
| A rocky planet with the right atmosphere can have liquid water between about 0.99 and 1.70 au from a star like the Sun {cite:p}`Kopparapu2013,Yang2013,Graham2024`. | The starlight and the climate of Earth, and laboratory data on how H₂O and CO₂ absorb light. | An atmosphere of N₂, CO₂ and H₂O, a model in one dimension without clouds, and a carbon cycle that adjusts the CO₂. | **Medium.** The physics of the edges is well known, but clouds and rotation move the inner edge, and the CO₂ thermostat is not tested on any exoplanet. |
| O₂ can be a sign of life on a rocky exoplanet, but only together with information about the planet and its star {cite:p}`Gumsley2017,Meadows2018,Luger2015`. | The rise of O₂ in the rocks of Earth about 2.4 billion years ago. | Other life also makes O₂, and models of lifeless planets include all important sources and sinks of O₂. | **Medium.** The case of Earth is strong. The lifeless ways to O₂ come from models, and no O₂ has been found on a rocky exoplanet in the habitable zone. |
| The atmosphere of K2-18 b contains methane {cite:p}`Schmidt2025,Madhusudhan2023`. | The size of the planet in transit at near infrared wavelengths with JWST. | Star spots, clouds and the noise of the instrument are described well enough in the models. | **High.** Different teams with different data reductions find it, and 60 data treatments give about 4 sigma. The amount of methane is much less certain. |
| The atmosphere of K2-18 b contains DMS or DMDS (disputed) {cite:p}`Madhusudhan2025,Luque2025,Schmidt2025`. | Small changes of the transit depth between about 6 and 12 micrometres with JWST. | The features come from the planet and not from noise, and no other molecule can explain them. | **Low.** The first team gives 3 sigma. A joint analysis of all data finds no significant evidence, and the result depends on the data reduction and on the molecules in the model. Even a sure detection would not prove life. |
```

## Where beginners get lost

- **A planet in the habitable zone is not necessarily habitable.** The zone says only that liquid water is possible if the planet has the right atmosphere. It does not say that the planet has air, water or life.
- **A detection at 3 sigma does not mean life with a probability of 99.7 percent.** The value describes how much better a model with the molecule fits than a model without it. It does not include errors in the data reduction, molecules that are missing in the model, or lifeless sources of the gas.
- **O₂ does not prove life, and a planet without O₂ can be alive.** Lifeless planets can collect O₂ in some models, and Earth had life for a long time with very little O₂.
- **K2-18 b is not known to be an ocean planet, and it is not like Earth.** It has 2.6 Earth radii and an atmosphere with much hydrogen. An ocean is one possible picture, and it is disputed. Models without a liquid surface also explain the data.

## Open questions

- **Can a rocky planet of a small star keep its atmosphere and its water for billions of years?** Start with {cite:t}`Luger2015`, {cite:t}`Glidden2025` and {cite:t}`Yang2013`.
- **Does the carbon cycle keep the climate stable on planets other than Earth?** Start with {cite:t}`Walker1981`, {cite:t}`Kasting1993` and {cite:t}`Graham2024`.
- **Which planet is K2-18 b: does it have an ocean of water, an ocean of magma or no surface at all?** Start with {cite:t}`Shorttle2024`, {cite:t}`Rigby2024`, {cite:t}`Leconte2024` and {cite:t}`Schmidt2025`.

```{admonition} Links to the other weeks
:class: seealso
- {ref}`Week 1 <week1>` gave the albedo, the equilibrium temperature, M dwarfs, locked rotation and the detection bias. The energy balance here is the same.
- {ref}`Week 2 <week2>` explained transmission spectra, star spots, retrievals, the prior and the posterior. Bayes' theorem uses the last two again.
- {ref}`Week 3 <week3>` explained the occurrence rate, which this week uses for planets like Earth.
- {ref}`Week 4 <week4>` explained the escape of hydrogen, which can leave O₂ behind without life.
- {ref}`Week 5 <week5>` explained the greenhouse effect, the runaway greenhouse and the magma ocean. The first two set the inner edge of the habitable zone, and the third is one picture of K2-18 b.
- {ref}`Week 6 <week6>` explained the plates and volcanoes that bring CO₂ back to the air.
- {ref}`Week 7 <week7>` asked whether the planets of TRAPPIST-1 have air. TRAPPIST-1 e is the next step after planets b and c.
```

## References

```{bibliography}
:filter: docname in docnames
```

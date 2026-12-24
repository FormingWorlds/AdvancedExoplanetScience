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
Venus is outside, but only its distance tells us so, and not its size or its mass.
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
The carbon thermostat is a well tested idea for Earth and a hypothesis for all other planets.

### Planets around small stars

Most planets whose air we can study orbit M dwarfs, the small red stars of {ref}`week 1 <week1>`.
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

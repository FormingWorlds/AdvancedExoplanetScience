---
myst:
  html_meta:
    description: "How the magma ocean and the first atmosphere of a rocky planet control each other, and why Earth and Venus became so different."
---

(week5)=

# Week 5: Interior and atmospheric evolution

How the interior and the atmosphere of a rocky planet evolve together, from the magma ocean to the long-term climate.

## Sessions

| Session | Date | Time | Room | Led by |
|---|---|---|---|---|
| Lecture | Tue 9 Mar | 13:00 to 15:00 | 5419.0257 | Tim Lichtenberg |
| Tutorial | Thu 11 Mar | 11:00 to 13:00 | 5419.0257 | Ioannis Panagiotou |
| Discussion | Fri 12 Mar | 11:00 to 13:00 | 5419.0257 | Emeline Decocq, Saphira Brandenberger |

## Materials

| Material | Link |
|---|---|
| Lecture slides | [Slides of week 5 (PDF)](../_static/slides/week5.pdf) |
| Papers for the student talks | Coming soon |
| Worksheet | Coming soon |

```{admonition} Learning goals
:class: tip
After this week you can

- describe the layers of a rocky planet, and say where its heat comes from,
- explain the greenhouse effect, and why the heat loss of a planet under thick steam reaches a limit,
- estimate how long a molten planet needs to become solid, with and without an atmosphere,
- calculate how much water a magma ocean dissolves, and say how the available oxygen decides which gas comes out,
- compare two possible histories of Venus, and say which steps an observation supports and which come only from a model.
```

{ref}`Week 4 <week4>` explained how a planet loses its air, and this week asks where this air comes from.
Venus and Earth have almost the same size and formed around the same star, but Earth has oceans, whereas the surface of Venus has a temperature of 737 K.
A similar size and the same star are therefore not enough to make a second Earth.
Some of the steps that made them so different may have happened when both planets were still molten.
This chapter therefore follows a planet from its molten beginning to its first ocean.

## Inside a rocky planet, and where its heat comes from

Rocky planets consist of two main layers ({numref}`fig:w5-earth-cut`).
In the middle is the **core**, which consists mostly of iron.
Around it lies the **mantle**, a thick layer of **silicate** rock, which is made of silicon, oxygen and metals such as magnesium and iron.
In {ref}`week 3 <week3>` and {ref}`week 4 <week4>` the word core mostly meant the whole solid body below the gas, but here it means only the iron centre.
The mantle is covered by the **crust**, a thin skin of lighter rock.
In Earth the core reaches out to 3,480 km from the centre, and the mantle fills almost all of the rest up to 6,371 km.
These borders were derived from the waves of earthquakes, which change their speed from layer to layer {cite:p}`Dziewonski1981`.

```{figure} ../figures/week5/earth_cut.avif
:name: fig:w5-earth-cut
:alt: Cut through Earth with a grey iron core that fills about half of the radius, a brown mantle around it, and a zoom that shows how thin the crust and the air are.
:width: 100%
:align: center

Cut through Earth, with all layers to scale. The numbers at the bottom are distances from the centre. The zoom on the right shows 100 km of height at the surface, and the small square that marks its place is drawn larger. The blue colour follows the density of the air. Values from {cite:t}`Dziewonski1981` and the [NASA Planetary Fact Sheets](https://nssdc.gsfc.nasa.gov/planetary/planetfact.html). Course-original figure ({script}`week5/earth_cut`).
```

The mantle of Earth is solid rock today, although it flows very slowly, like the solid ice of a glacier.
The mantle of the young Earth, however, was probably partly or fully molten.
Molten rock is called **magma**, or simply melt.

### Three sources of heat

The heat that melts a young planet has three main sources: the impacts that built the planet, the sinking of iron, and the decay of radioactive elements.
When heavy iron falls to the centre and forms the core, it releases energy like a falling stone.
The radioactive elements in the rock heat the present Earth slowly, whereas short-lived ones such as aluminium-26 released much heat at the very beginning, but had probably decayed before Earth was complete {cite:p}`Lebrun2013`.

A planet like Earth gains about 38 million joules for each kilogram from the impacts while it grows ({numref}`fig:w5-energy-budget`).
Heating cold rock by 2000 K requires only about 2.4 million joules per kilogram, and melting it another 0.4 million {cite:p}`KrissansenTotton2021`.
Thus, the impacts bring about 13 times the sum of the two, enough to melt the whole planet, although deep rock melts only at a higher temperature.
However, the planet melts only if it keeps a good part of this heat.
Between many small impacts the surface cools again, whereas the giant impacts of {ref}`week 3 <week3>` deliver their heat much faster than the surface can radiate it away.

```{figure} ../figures/week5/energy_budget.avif
:name: fig:w5-energy-budget
:alt: Bar chart in which the growth of Earth by impacts releases 38 million joules per kilogram, far above the 2.4 million that heat rock and the 0.4 million that melt it.
:width: 70%
:align: center

Energy for each kilogram of planet, on a logarithmic axis. Orange is the growth of Earth from small pieces, and blue is the energy that heats rock by 2000 K or melts it. The growth energy is $3GM/(5R)$, with the mass $M$ and the radius $R$ of Earth. Own estimate with the values for rock of {cite:t}`KrissansenTotton2021`. Course-original figure ({script}`week5/energy_budget`).
```

{numref}`fig:w5-heat-then-now` compares the heat from inside with the sunlight.
Bare magma at 2000 K radiates about 900,000 W per square metre, while Earth, with an albedo of 0.3, absorbs about 240 of the 340 W/m² of sunlight that arrive on average today.
The heat from inside Earth is only 0.09 W/m², or 47 terawatts in total {cite:p}`Davies2010`.
Therefore, the Sun determines the temperature of our surface today, whereas at a surface of bare magma the heat from inside far exceeds the sunlight.

```{figure} ../figures/week5/heat_then_now.avif
:name: fig:w5-heat-then-now
:alt: Bar chart on a logarithmic axis with 900,000 watts per square metre from bare magma, 240 from absorbed sunlight and only 0.09 from the inside of Earth today.
:width: 70%
:align: center

Three heat flows on a logarithmic axis: the heat that bare magma at 2000 K radiates, the sunlight that Earth absorbs today as a mean over the whole surface, and the heat that comes from inside Earth today {cite:p}`Davies2010`. Course-original figure ({script}`week5/heat_then_now`).
```

## The greenhouse effect and its runaway

### The heat leaves from high up

The equilibrium temperature of Earth, at which it emits as much heat as it absorbs, is about 255 K ({ref}`week 1 <week1>`), whereas the mean temperature of the surface is 288 K.
This difference of about 33 K is the greenhouse effect of the atmosphere.

A **greenhouse gas** such as water vapour or carbon dioxide lets most of the sunlight pass, but it absorbs infrared light, in which a planet gives off its heat.
Infrared light from the warm ground is absorbed and emitted again on its way up, until it reaches the **emission layer**.
Above this layer the air is so thin that the light escapes to space.
The emission layer balances the absorbed sunlight, so its temperature must be about 255 K.

Air becomes colder with height, by about 6.5 K for each kilometre, so an emission layer at 2 km lies above a ground that is 13 K warmer.
More greenhouse gas moves the emission layer up to a colder height.
There the planet radiates less heat than it absorbs, so the surface and the air warm until the new emission layer is at 255 K again ({numref}`fig:w5-emission-height`).
On Venus, about 90 bar of air, mostly carbon dioxide ([NASA Venus Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/venusfact.html)), move the emission layer to a great height.
The equilibrium temperature is only 227 K ({ref}`week 1 <week1>`), but the surface is at 737 K.

```{figure} ../figures/week5/emission_height.avif
:name: fig:w5-emission-height
:alt: Two parallel lines of temperature that falls with height, in which more gas raises the emission layer at the same 255 kelvin and makes the ground warmer.
:width: 70%
:align: center

Temperature against height for a planet with little and with much greenhouse gas (schematic). The round points mark the emission layer, which has the same temperature of 255 K in both cases (dashed line). With more gas it lies higher, and the surface (squares) is warmer. Course-original figure ({script}`week5/emission_height`).
```

### Steam has an upper limit

Warm air holds more water vapour than cold air, and water vapour is itself a greenhouse gas.
Therefore, each warming brings more water into the air, which warms the planet further.
On Earth today this effect stays limited, because a warmer planet also radiates more heat.

However, under a thick atmosphere of pure steam, a warmer surface may no longer increase the heat loss.
There, heat escapes only from the level above which a certain small amount of steam lies.
The pressure at a level is determined by the weight of the gas above it, so this level always has about the same pressure.
At this height the steam is so cold that droplets form, and steam in balance with liquid water has one fixed temperature at each pressure.
Therefore, this level also keeps nearly the same temperature, between about 250 and 300 K, even if the ground below is much hotter {cite:p}`Goldblatt2013`.
The loss of heat reaches an upper limit, the **radiation limit** ({numref}`fig:w5-radiation-limit`).

```{figure} ../figures/week5/radiation_limit.avif
:name: fig:w5-radiation-limit
:alt: Line plot in which the heat loss of a planet under thick steam stays flat at about 280 watts per square metre up to 1600 kelvin, while a bare planet loses steeply more.
:width: 70%
:align: center

Heat loss to space against the temperature of the surface, for a planet without an atmosphere (dashed line) and under thick steam (solid line). Schematic, after the idea of {cite:t}`Nakajima1992`, with values from {cite:t}`Goldblatt2013`. Course-original figure ({script}`week5/radiation_limit`).
```

{cite:t}`Nakajima1992` explained this limit with a simple model, in which the heat loss under pure water vapour becomes flat at about 293 W/m² ({numref}`fig:w5-nakajima`).
A later calculation without clouds and with modern data for the absorption of water found 282 W/m² {cite:p}`Goldblatt2013`, which we round to 280 W/m².
In this newer model the heat loss rises again above a surface temperature of about 1600 K, because light from deeper and hotter layers then escapes.

<!-- Fig. 3 of Nakajima et al. 1992 -->
```{figure} ../figures/week5/nakajima_1992_limit.avif
:name: fig:w5-nakajima
:alt: Line plot of infrared heat loss against surface temperature in which the curve for pure water vapour rises and then stays flat near 293 watts per square metre up to 600 kelvin.
:width: 60%
:align: center

Infrared light that leaves the top of the atmosphere (vertical axis) against the temperature of the surface (horizontal axis) in a simple model. The lowest curve is for pure water vapour, and the curve above it for water vapour with 1 bar of another gas that does not absorb. The steep line is a black body. The dashed line is a second, higher limit from the uppermost layer alone. Reproduced from {cite:t}`Nakajima1992`.
```

A planet that absorbs more sunlight than this limit cannot get rid of the extra heat, so the temperature rises and the ocean evaporates completely.
This is the **runaway greenhouse**.
The temperature stops rising when the planet again loses as much heat as it absorbs.
For one ocean of water (the mass of Earth's oceans), this happens at a surface temperature of about 1500 K to more than 2000 K, depending on the model {cite:p}`Kasting1988,Goldblatt2013,Boer2025`.
At such a temperature the rock at the surface begins to melt.
These models assume that rising and sinking gas mixes the steam down to the ground, and without this mixing the surface stays cooler {cite:p}`Nicholls2024`.

In the classic model of {cite:t}`Kasting1988` without clouds, the runaway starts at 1.4 times the sunlight of Earth today.
Newer models without clouds find a lower value ({ref}`week 8 <week8>`).

We can now compare Earth and Venus with the limit ({numref}`fig:w5-earth-venus-limit`).
The young Sun had about 70 percent of its brightness today {cite:p}`Kasting1988`.
A young Earth that reflected 30 percent of the light therefore absorbed 167 W/m², which is far below the limit.
A young Venus with the same albedo absorbed 319 W/m², which is above it.
It received about 1.3 times the sunlight of Earth today, which is less than the classic value for the runaway but more than the newer ones.
The albedo of the young Venus is unknown, and bright clouds that reflected 70 percent of the light would lower the absorbed sunlight to only 137 W/m².
For a young planet under steam this is an extreme case, because in newer models atmospheres rich in water reflect little light, even with thick clouds {cite:p}`Marcq2017`.
A planet reflects more if its air is rich in carbon dioxide and poor in water.
In climate models, slow rotation creates bright clouds of water on the day side if the planet already has an ocean.
Above hot steam the clouds form mainly on the night side, where they hold back heat {cite:p}`Turbet2023`.
In the study of {cite:t}`Marcq2017`, a complete cover of thick clouds lowers the limit by up to 40 percent.

```{figure} ../figures/week5/earth_venus_limit.avif
:name: fig:w5-earth-venus-limit
:alt: Bar chart of absorbed sunlight in which the young Earth lies far below the steam limit of 280 watts per square metre, Venus lies above it, and Venus with bright clouds lies below it.
:width: 70%
:align: center

Sunlight that Earth and Venus absorbed when the Sun had 70 percent of its brightness today, as a mean over the whole surface. The dashed line is the radiation limit of thick steam. The last bar shows Venus with bright clouds, which is an extreme case. Course-original figure ({script}`week5/earth_venus_limit`).
```

The radiation limit above was calculated for thick steam above solid ground.
Molten rock dissolves water, so the limit may not hold above magma.
We return to this question below, and until then we use the limit.

## A molten planet cools under its atmosphere

### From a giant impact to a solid surface

Giant impacts can melt a large part of the mantle, and the result is a **magma ocean**: a deep layer of molten rock that covers the whole planet ({numref}`fig:w5-impact-to-surface`).
The magma cools from the top, but in the simple picture it becomes solid from below.
The reason is that with depth the melting temperature of rock rises faster than the temperature of the well-mixed magma {cite:p}`Bower2022`.
While the mantle becomes solid, it releases gas, and this **outgassing** builds an atmosphere.
At the end a solid surface remains, and if there is enough water and the air can cool, the steam condenses to the first ocean.

```{figure} ../figures/week5/impact_to_surface.avif
:name: fig:w5-impact-to-surface
:alt: Four sketches on a time axis that lead from a giant impact to an orange magma ocean, to a mantle that turns solid from below under thick air, and to a solid surface with or without an ocean.
:width: 100%
:align: center

Four steps from a giant impact to a solid surface with or without an ocean. Grey is the iron core, brown is solid rock, orange is molten rock, light blue is the atmosphere and darker blue is the ocean. The times are orders of magnitude from the models of {cite:t}`Lebrun2013` and {cite:t}`Nicholls2024`. Schematic, not to scale. Course-original figure ({script}`week5/impact_to_surface`).
```

How long does this take?
The time is the heat stored in the molten mantle, divided by the rate at which it leaves through the surface {cite:p}`Hamano2013`.

```{math}
:label: eq:w5-cooling
\begin{aligned}
t_{\rm cool} &\approx \frac{M_{\rm m}\left(c_p\,\Delta T + L\right)}{4\pi R^2\,F_{\rm net}}\\[4pt]
F_{\rm net} &= \begin{cases} \sigma T_{\rm s}^4 & \text{no atmosphere}\\ F_{\rm limit} - F_{\rm abs} & \text{steam} \end{cases}
\end{aligned}
```

Here $M_{\rm m}$ is the mass of the mantle, $c_p$ the heat that warms one kilogram of rock by one kelvin, and $\Delta T$ the cooling in kelvin.
$L$ is the heat that one kilogram gives off when it becomes solid, and $R$ is the radius of the planet.
$F_{\rm net}$ is the net heat loss of each square metre.
Without an atmosphere it follows from the surface temperature $T_{\rm s}$ and the constant $\sigma$ of the radiation of a black body, and the absorbed sunlight is negligible.
Under steam it is only the difference between the radiation limit $F_{\rm limit}$, about 280 W/m² for a planet like Earth, and the absorbed sunlight $F_{\rm abs}$.
The absorbed sunlight follows from the equilibrium temperature of {ref}`week 1 <week1>`, $F_{\rm abs} = \sigma T_{\rm eq}^4$.

```{admonition} Example in numbers
:class: note
The mantle of Earth has $M_{\rm m} = 4.0 \times 10^{24}$ kg, two thirds of the planet, and we assume that it cools by $\Delta T = 1000$ K.
With $c_p = 1200$ J/(kg K) and $L = 4 \times 10^5$ J/kg {cite:p}`KrissansenTotton2021` it gives off $6.4 \times 10^{30}$ J.
Bare magma at 2000 K loses 907,000 W/m² and cools in about 440 years.
Under steam, the young Earth loses $280 - 167 = 113$ W/m² and needs about 3.5 million years.
Venus absorbs 319 W/m² at the same albedo. This is more than the limit, so it cools only until its heat loss equals the absorbed sunlight. This happens above about 1600 K, where the heat loss is larger than the limit, so the planet cannot become fully solid while the steam remains.
This assumes that rising and sinking gas mixes the steam down to the surface. Other work, discussed by {cite:t}`Nicholls2024`, finds that this mixing can stop in the lowest layers, so the surface is cooler and may become solid.
```

An atmosphere of steam makes the cooling about 8,000 times slower in this estimate ({numref}`fig:w5-cooling-time`), which assumes that thick steam exists from the start.
In the full model of {cite:t}`Lebrun2013`, Earth becomes solid in 4,000 years without an atmosphere, and in 1.5 million years with one of steam and carbon dioxide.
A later correction makes the second time shorter {cite:p}`Marcq2017`.
The factor in this model is thus at most about 400, far below our 8,000.
The main reason is that bare magma radiates less and less while it cools, whereas our estimate keeps the heat loss of 2000 K.

```{figure} ../figures/week5/cooling_time.avif
:name: fig:w5-cooling-time
:alt: Falling straight line of cooling time against heat loss, both logarithmic, with a point for bare magma at 440 years and a point for a steam atmosphere at 3.5 million years.
:width: 70%
:align: center

Cooling time of the molten mantle of Earth against its net heat loss, for a fixed heat content of $6.4 \times 10^{30}$ J. Both axes are logarithmic. Calculated with Eq. {eq}`eq:w5-cooling`. Course-original figure ({script}`week5/cooling_time`).
```

### Two types of rocky planet

High in the atmosphere, ultraviolet light splits water, and the hydrogen can escape to space ({ref}`week 4 <week4>`).
{cite:t}`Hamano2013` calculated this loss of water together with the cooling, for planets at different distances from the Sun, and found two types ({numref}`fig:w5-hamano`).
A planet of **type I** is far enough from its star to absorb less sunlight than the radiation limit.
Unless it is close to the border between the two types, it becomes solid within several million years.
If it also starts with one ocean of water or more, it keeps most of this water, which forms the first ocean.
A planet of **type II** is closer to the star and absorbs more than the limit, so it cools only as fast as it loses its steam to space.
At 0.7 au it can stay molten for about 100 million years if it starts with five oceans of water, and longer with more.
At the end, most water is gone.
Much of its oxygen stays behind, because hydrogen escapes more easily, and the magma can take up this oxygen {cite:p}`Hamano2013`.

<!-- Fig. 4 of Hamano et al. 2013 -->
```{figure} ../figures/week5/hamano_2013_two_types.avif
:name: fig:w5-hamano
:alt: Two line plots against orbital distance. With much water at the start, the time to become solid peaks near 0.76 astronomical units, and the water left at the end jumps from very little inside to almost all outside.
:width: 60%
:align: center

Two types of rocky planet in a model: (a) time until the magma ocean is solid, and (b) water that is left then, against the distance from a star like the young Sun. The upper axis gives the sunlight that the planet absorbs at the start. The colours give the water at the start in oceans of Earth. Dotted lines show the time to lose all water, the thick black line the longest time for type I, and $F_{\rm lim}$ the radiation limit. Reproduced from {cite:t}`Hamano2013`.
```

In this model the border lies at about 0.76 au, and with other assumptions between 0.6 and 0.8 au.
Earth is clearly type I.
Venus at 0.72 au, however, is so close to the border that the model cannot say which type it is.
In the model of {cite:t}`Lebrun2013`, water condenses after 0.1 million years on Mars, 1.5 million years on Earth and 10 million years on Venus ({numref}`fig:w5-first-ocean-times`).
These times assume that thick clouds reflect 70 percent of the light.
Venus can also end without any ocean.
The same group later corrected an error in the atmosphere of this model, which had lost only about half as much heat as it should {cite:p}`Marcq2017`.
In a test at 1 au, the planet in the corrected model becomes solid about 2.5 times faster, but the two types of planet remain.
The same authors also assumed that the planet reflects 20 percent of the light instead of 70 percent.
A darker planet absorbs more sunlight and therefore cools more slowly.
The young Venus would absorb about 365 W/m², which is above the limit, so in our estimate it would have no ocean, unless air rich in carbon dioxide and poor in water kept it bright.
The times in the figure are therefore uncertain, most of all for Venus.

```{figure} ../figures/week5/first_ocean_times.avif
:name: fig:w5-first-ocean-times
:alt: Three horizontal time bars that show water condensing after 0.1 million years on Mars, 1.5 million years on Earth and 10 million years or never on Venus.
:width: 100%
:align: center

Model times until water condenses on Mars, Earth and Venus, on a logarithmic axis. The hatched bar means that Venus can also have no ocean at all in the same type of model. Values from {cite:t}`Lebrun2013`. A corrected version cools about 2.5 times faster at 1 au, but darker clouds would slow the cooling down {cite:p}`Marcq2017`. Course-original figure ({script}`week5/first_ocean_times`).
```

### Did Venus ever have an ocean?

The atmosphere of Venus contains almost no water today, but its hydrogen still shows a trace of the past.
Deuterium, the heavy form of hydrogen from {ref}`week 1 <week1>`, is twice as heavy as normal hydrogen, so it escapes to space less easily and stays behind.
The data of a probe that fell through the atmosphere of Venus show that the ratio of deuterium to hydrogen is about 100 times higher than on Earth {cite:p}`Donahue1992`.
Another study gives about 150 times {cite:p}`Way2016`.
This suggests that Venus lost water.
A strong wind of hydrogen can also carry the heavy form away ({ref}`week 4 <week4>`), so the ratio gives only a lower limit for the lost water {cite:p}`KrissansenTotton2021`.
However, a steady supply of new water, for example from comets, could also explain the ratio {cite:p}`Kasting1988`.
{cite:t}`Donahue1992` argue against such a balance between supply and loss, and conclude that the early Venus had at least 100 times more water than today.
The ratio alone does not show how much water there was in total, how it got there, or whether it was ever liquid.

Two histories therefore remain possible ({numref}`fig:w5-venus-histories`).
In the first one, Venus is a planet of type II, whose water escaped early as steam, so there was never an ocean.
In the second one, the steam condensed, and Venus had an ocean and a moderate climate until a later runaway greenhouse ended it.
Either the slowly brightening Sun or a large release of carbon dioxide by volcanoes could have started this runaway {cite:p}`KrissansenTotton2021`.
In a climate model in three dimensions, such a Venus had moderate temperatures both 2.9 and 0.7 billion years ago {cite:p}`Way2016`.
The model assumes a shallow ocean and air like that of Earth, and thick clouds on the day side of the slowly rotating planet reflect much of the sunlight.
In another model, which starts with hot steam, clouds on the night side keep Venus too warm for an ocean {cite:p}`Turbet2023`.
{cite:t}`KrissansenTotton2021` coupled the interior, the atmosphere and the loss of gas in one model, which can reproduce the Venus of today with and without an ocean in the past.
If a cool upper atmosphere of mostly carbon dioxide slowed the loss of water, the model slightly favours the ocean.
On the other hand, water that is lost late leaves oxygen in the air, which a solid planet removes less easily than a magma ocean, and Venus has almost no O₂ today.
The present data do not decide.
The isotopes of krypton and xenon, which the planned DAVINCI mission aims to measure, could help to decide, because they constrain how gas escaped from Venus {cite:p}`KrissansenTotton2021`.

```{figure} ../figures/week5/venus_histories.avif
:name: fig:w5-venus-histories
:alt: Two horizontal time bars for Venus, one that is dry almost from the start and one with an ocean until about 0.7 billion years ago, which both end dry today.
:width: 100%
:align: center

Two histories of Venus that end with the same dry planet. The bars are schematic, and orange is the time of the magma ocean and its steam. In the longest model cases the ocean still exists 1 to 0.7 billion years ago {cite:p}`KrissansenTotton2021,Way2016`. The ratio of deuterium to hydrogen is measured, and neither of the two cited models calculates it. Course-original figure ({script}`week5/venus_histories`).
```

### The orbit matters most, but the gases matter too

The estimates above treat the atmosphere as mostly steam, although magma can release many other gases.
A wider set of calculations therefore covers 1,029 cases of a planet like Earth around a star like the Sun, with different orbits and amounts of hydrogen, carbon and available oxygen (explained below) {cite:p}`Nicholls2024`.
The models do not include the escape of gas, so they cannot show which planets become dry.
In 40 percent of the cases the planet became solid, and in 60 percent it kept a permanent magma ocean.
This share depends on the chosen distances, so it is not the share among real planets.
The orbit has the largest effect ({numref}`fig:w5-nicholls`).
Beyond 2 au all planets become solid, whereas at 0.74 au only a small part does, and at the three smallest distances none.
The amount of hydrogen comes second.
A thick layer of H₂ causes a strong greenhouse effect, because H₂ molecules absorb infrared light when they collide, although a single one absorbs almost none.

<!-- Fig. 5 of Nicholls et al. 2024, panels a, e, i and m with their colour scales -->
```{figure} ../figures/week5/nicholls_2024_solidification.avif
:name: fig:w5-nicholls
:alt: Four stacked plots of the share of planets that are solid against time, in which the curves for different orbital distances spread far apart, while those for the other three properties end at similar shares.
:width: 50%
:align: center

Number of model planets, in tenths, that are solid before a given time, so a curve that ends at 4 means that 6 of 10 stay molten. The colours sort the same planets by (a) carbon relative to hydrogen, (e) available oxygen, (i) distance and (m) hydrogen in oceans. In panel (i), olive is 0.74 au, green 1.05 au and light blue 2.1 and 3.2 au. The upper three panels cover a slightly wider range of time, so their marks do not lie exactly above the labels. Reproduced from {cite:t}`Nicholls2024`.
```

## Gas in magma

Most of the water of a largely molten planet is dissolved in the magma, which affects when an atmosphere forms and what it consists of.

### Magma dissolves gas, as soda does

A closed bottle of soda holds much carbon dioxide in the water, and when it is opened, the pressure drops and bubbles come out.
Magma does the same with water vapour and other gases ({numref}`fig:w5-soda-magma`).
The amount of gas that a liquid can dissolve is its **solubility**.
Gas also leaves when the magma becomes solid.
Crystals take up very little water, so it collects in the remaining melt until the melt cannot hold it any longer.

```{figure} ../figures/week5/soda_magma.avif
:name: fig:w5-soda-magma
:alt: Four sketches in which gas stays in a closed bottle and in a molten mantle, but escapes from an open bottle and from a mantle that is almost solid.
:width: 100%
:align: center

Gas in soda and in a magma ocean. The points are gas molecules. Gas leaves a liquid when the pressure above it drops, and also when most of the liquid has become solid. Most of the gas has already left the open bottle. Schematic, the number of points is not to scale. Course-original figure ({script}`week5/soda_magma`).
```

The dissolved amount of water grows with the square root of the pressure.
A water molecule splits when it enters the magma and forms two OH groups with an oxygen atom of the magma.
Two of these groups must meet before a molecule can leave again.
Therefore, the pressure of the water vapour in balance with the magma is proportional to the square of the dissolved amount.

```{math}
:label: eq:w5-solubility
X_{\rm H_2O} = S\,\sqrt{p_{\rm H_2O}}, \qquad S = 524\ \text{ppm bar}^{-1/2}
```

$X_{\rm H_2O}$ is the mass of dissolved water divided by the mass of the magma, $p_{\rm H_2O}$ the pressure of the water vapour in bar, and $S$ the solubility constant in parts per million (ppm) {cite:p}`Sossi2023`.

```{admonition} Example in numbers
:class: note
At 100 bar of water vapour, magma holds $524 \times \sqrt{100} = 5240$ ppm, or 0.52 percent of water by mass.
Now put one ocean of water, $1.4 \times 10^{21}$ kg {cite:p}`Way2016`, into an Earth with a fully molten mantle.
The water is either in the magma or in the air, so $M_{\rm water} = X_{\rm H_2O}\,M_{\rm melt} + 4\pi R^2\,p_{\rm H_2O}/g$.
The last term is the mass of a gas that presses on the surface with $p_{\rm H_2O}$, here in pascal (1 bar is $10^5$ Pa).
Here $M_{\rm melt}$ is the mass of the magma, $4.0 \times 10^{24}$ kg for the whole mantle, and $g = 9.8$ m/s² is the gravity.
The pressure that solves this equation is 0.4 bar, so the magma dissolves 99.8 percent of the water.
When only 1 percent of the mantle is still molten, 211 bar are in the air.
```

This law was measured in the laboratory ({numref}`fig:w5-sossi-solubility`).
Mantle rock was melted at 2173 K in gases with a known amount of water vapour and cooled so fast that it became glass.
Infrared light then showed how much water the glass contains {cite:p}`Sossi2023`.
The fitted exponent is 0.47, close to the 0.5 of a square root.
However, the experiments reached only 0.027 bar of water vapour, so the values for a real magma ocean with tens or hundreds of bar are an extrapolation.

<!-- Fig. 4 of Sossi et al. 2023 -->
```{figure} ../figures/week5/sossi_2023_solubility.avif
:name: fig:w5-sossi-solubility
:alt: Scatter plot with two parallel fitted lines, in which the water in molten rock rises steadily with the pressure of water vapour on logarithmic axes.
:width: 60%
:align: center

Water in molten mantle rock (vertical axis, parts per million by mass) against the fugacity of water, which is its effective pressure (horizontal axis, bar), both as logarithms. C means concentration and f means fugacity. White and black points use the same data with two calibrations of the infrared measurement. The fitted lines do not include the diamonds, which are samples in gas with more H₂ than H₂O. Reproduced from {cite:t}`Sossi2023`.
```

### Water comes out late

{numref}`fig:w5-ocean-partition` follows one ocean of water while the mantle becomes solid.
When 30 percent of the mantle is molten, 98 percent of the water is still dissolved, with only 5 bar of steam in the air.
Most of the water comes out while the last tenth of the mantle becomes solid.
Hence, a planet with one ocean first cools faster than in our estimate above, and the slow cooling under thick steam begins late.

```{figure} ../figures/week5/ocean_partition.avif
:name: fig:w5-ocean-partition
:alt: Two line plots in which the steam in the air rises from 0.4 to 211 bar and the dissolved share of water drops from almost 100 to about 20 percent as the mantle solidifies.
:width: 100%
:align: center

One ocean of water in Earth while the mantle becomes solid: pressure of the steam (left) and dissolved part of the water (right). Time runs from left to right, but the horizontal axis shows the molten part, on a logarithmic scale. Calculated with Eq. {eq}`eq:w5-solubility` without other gases, crystals and trapped melt, of which the last two would keep more water inside. Course-original figure ({script}`week5/ocean_partition`).
```

Carbon dioxide dissolves much less.
In a calculation with 300 bar of each gas, a magma ocean as deep as the whole mantle dissolves more than 95 percent of the water, but only about 30 percent of the carbon dioxide {cite:p}`Hirschmann2012`.
Therefore, the first atmosphere above a deep magma ocean is probably rich in carbon and poor in steam.

### Does the limit hold above magma?

In the model of {cite:t}`Boer2025`, one ocean of water makes an atmosphere of 269 bar above solid ground, but only 0.4 bar above a fully molten mantle.
Such thin air holds back little heat.
Therefore, even with pure steam the heat loss can exceed the radiation limit.
Above a fully molten mantle this happens when the surface is hotter than about 500 K, and above a half molten one from about 750 K.
The model sets the molten part and the surface temperature separately, which is a simplification below about 1200 to 1400 K, where the rock at the surface becomes solid.
With a mixture of gases such as CO₂, CO and H₂, the curve of the heat loss has no flat part at all above molten mantles, whereas it keeps one above solid ground.
Thus, a planet that warms up from a cold state meets the limit, but a planet that cools from a molten state may not.
This holds while much of the mantle is molten, because more steam comes out when the mantle becomes solid, and the limit then returns.

### The available oxygen decides which gas comes out

Hydrogen and carbon can each leave the magma in two main forms, H₂ or H₂O and CO or CO₂, which differ in the number of oxygen atoms.
If much oxygen is available in the magma, H₂O and CO₂ come out, and if little is available, H₂ and CO come out.
Geologists call the first case **oxidised**, the second case **reduced**, and this property of a rock its **redox state**.

The measure for the available oxygen is the **oxygen fugacity**, the effective pressure of oxygen that is in balance with the rock.
Its values are tiny and change strongly with the temperature, so geologists compare it with the oxygen fugacity of a mixture of iron and iron oxide at the same temperature.
On this scale, which is written **ΔIW** after iron and wüstite (a mineral of iron oxide), zero means that iron metal and iron oxide exist next to each other, and +1 means that the oxygen fugacity is ten times higher.

At 2173 K, hydrogen changes from H₂ to H₂O at about ΔIW = +0.5, and carbon changes from CO to CO₂ at about ΔIW = +1.9 ({numref}`fig:w5-oxygen-gases`).
Between these two values, water and carbon monoxide are the main gases.

```{figure} ../figures/week5/oxygen_gases.avif
:name: fig:w5-oxygen-gases
:alt: Two plots with crossing curves in which water replaces hydrogen gas and, at higher available oxygen, carbon dioxide replaces carbon monoxide.
:width: 100%
:align: center

Share of H₂ and H₂O (left) and of CO and CO₂ (right) in chemical balance at 2173 K, against the available oxygen. Solid lines are the forms with more oxygen, and the dotted line marks the value for the magma ocean of the young Earth. Calculated from the ratios of the gases that {cite:t}`Sossi2020` give at ΔIW = +0.5, without methane (CH₄). Course-original figure ({script}`week5/oxygen_gases`).
```

Which value did the young Earth have?
In experiments, mantle rock was melted under gases with a known oxygen fugacity, and the share of the more oxidised iron, Fe³⁺, was measured {cite:p}`Sossi2020` ({numref}`fig:w5-sossi-oxygen`).
If the magma ocean contained as much Fe³⁺ as the mantle of today, its surface had ΔIW = +0.5 with an uncertainty of 0.7.
From this value, and from small assumed amounts of hydrogen, carbon and nitrogen in the rock, the same study calculated the first atmosphere.
It contains about 100 bar of CO, 16 to 21 bar of CO₂, about 7 bar each of H₂ and H₂O, and 2.5 bar of nitrogen.
When this gas cools, a part of the CO turns into CO₂ and a part into solid carbon, and the water condenses.
Mostly CO₂ and some nitrogen remain in the air, similar to Venus today.
On smaller planets, contact with the iron of the core probably kept the magma more reduced, near ΔIW = −2 {cite:p}`Sossi2020`.

<!-- Fig. 2 and Fig. 3A of Sossi et al. 2020 -->
```{figure} ../figures/week5/sossi_2020_oxygen.avif
:name: fig:w5-sossi-oxygen
:alt: Two plots, on the left oxidised iron that rises with the available oxygen, and on the right gas pressures in which carbon monoxide is highest when hot and carbon dioxide when cool.
:width: 100%
:align: center

Left, from an experiment: ratio of more to less oxidised iron (Fe³⁺/Fe²⁺) in molten mantle rock, with the mantle of Earth in grey (BSE). The dashed line is a fit, the grey curves show its 95 percent confidence range, and the bars are the errors of the points. In the printed equation, the second "log" is a misprint. Right, from a calculation: gases on the early Earth while the air cools from right to left, with the total pressure $P_{\rm T}$. Vertical dashed lines mark where the rock is solid, solid carbon forms and water condenses. Reproduced from {cite:t}`Sossi2020`.
```

Solubility and available oxygen act together while the magma ocean becomes solid ({numref}`fig:w5-bower`).
In the models of {cite:t}`Bower2022`, carbon gases dominate at the start: CO with little and medium oxygen, and CO₂ with much oxygen.
Most of the steam comes out when less than about 30 percent of the mantle is molten.
At about this point the mantle changes from a liquid with crystals to a stiff mush, and a solid lid can form at the surface.
If this happens, the rest of the water stays trapped, so a large part of the water that a planet receives can survive the magma ocean in the mantle.

<!-- Fig. 5 of Bower et al. 2022, panels a, d and g -->
```{figure} ../figures/week5/bower_2022_gases.avif
:name: fig:w5-bower
:alt: Three line plots in which carbon monoxide or carbon dioxide has the highest pressure while the mantle is molten, and water or hydrogen rises steeply as the last melt disappears.
:width: 100%
:align: center

Pressure of the gases above a magma ocean while the molten part of the mantle (melt) decreases from 100 percent to zero. From left to right, the panels have little (ΔIW = −2), medium (+0.5) and much (+4) available oxygen. The planet has the hydrogen of one ocean of water, and as much carbon by mass (solid lines) or five times more (dashed lines). Reproduced from {cite:t}`Bower2022`.
```

## Open question: do sub-Neptunes make their own water?

Sub-Neptunes, the planets with about 1.75 to 3.5 Earth radii from {ref}`week 1 <week1>`, can have a thick envelope of hydrogen gas above hot magma.
This is one of the two explanations of {ref}`week 3 <week3>` for their size.
The magma has never been observed, because the gas hides it.

Where hydrogen and magma touch, they can react ({numref}`fig:w5-hydrogen-makes-water`).
Magma contains iron oxide, FeO, and hydrogen can take the oxygen away from the iron, so that water and metallic iron remain.

$$ \mathrm{FeO + H_2 \rightarrow Fe + H_2O} $$

At high pressure, hydrogen and metallic iron can also take oxygen from the silicate itself {cite:p}`Kimura2026`.

Therefore, water in an atmosphere does not prove that a planet received ice or formed beyond the snow line of {ref}`week 3 <week3>`.

```{figure} ../figures/week5/hydrogen_makes_water.avif
:name: fig:w5-hydrogen-makes-water
:alt: Sketch of hydrogen gas above orange magma, with arrows that show hydrogen and iron oxide meeting at the surface and turning into iron and water in the gas and the magma.
:width: 100%
:align: center

Hydrogen makes water from rock. Hydrogen gas reacts with iron oxide in the magma (star). A part of the water goes to the gas, and a part stays in the magma. Whether the iron sinks depends on its properties and on the mass of the planet. Schematic. Course-original figure ({script}`week5/hydrogen_makes_water`).
```

This reaction was tested in the laboratory ({numref}`fig:w5-miozzi`).
Small pieces of rock in gas with hydrogen were pressed between two diamonds to 160,000 to 600,000 bar (16 to 60 gigapascal), and heated with a laser to 4000 K and more {cite:p}`Miozzi2025`.
In most samples the iron oxide disappeared from the melt, small drops rich in iron appeared, and the melt took up much hydrogen.
The authors conclude that free water formed as well.
It was not seen directly, but they explain empty holes in the samples at lower pressure by the escape of this water.
Although the experiments leave open how much water a whole planet makes, they show that the reaction works at high pressure.

<!-- Fig. 1 of Miozzi et al. 2025 -->
```{figure} ../figures/week5/miozzi_2025_experiment.avif
:name: fig:w5-miozzi
:alt: Two electron microscope images of a tiny sample with an outlined melt pocket, next to colour maps in which hydrogen is bright in the melt and silicon is weak.
:width: 85%
:align: center

A sample after an experiment at 22.4 gigapascal and 4100 K. Left: its two sides under an electron microscope, where the yellow line surrounds the melt that became solid last. Right: maps of hydrogen (measured as OH) and silicon in the white box, where red is a strong signal. Hydrogen is concentrated in this last melt. Dashed lines guide the eye: red is the edge of the sample, white a part of the solid rock, and light blue the place behind a drop rich in iron. Reproduced from {cite:t}`Miozzi2025`.
```

Two models of whole planets use different methods and find the same main effect: added hydrogen dilutes the water ({numref}`fig:w5-two-models`).
{cite:t}`Werlen2025` took a computed population of planets at the moment when the gas disk is gone, and calculated the chemical balance of metal, magma and gas once.
Even planets that had received up to 30 percent of their mass as water ice lost most of this water, because its hydrogen became H₂ gas or went into the rock and the metal, and no planet kept more than 1.5 percent of its mass as water.
The share of water in the mass of the atmosphere alone is often much higher.
It often lies between 10 and 90 percent if the atmosphere is thin, but mostly below 10 percent if it has more than a tenth of the mass of the planet.
{cite:t}`Kimura2026` instead followed the growth of a planet step by step, with a fixed store of oxygen that hydrogen can take from the magma.
Above about 3 Earth masses this store typically runs out before the disk is gone.
Hydrogen that arrives later then dilutes the water, to about 15 percent of the lower atmosphere at 5 Earth masses in the standard case.
With other assumptions about the disk and the iron oxide it is about 2 to 30 percent.
Thus, in this model the envelope stays rich in water only with another source, for example icy bodies that arrive late.

```{figure} ../figures/week5/two_models.avif
:name: fig:w5-two-models
:alt: Table that compares two models, one with often 10 to 90 percent water in thin atmospheres and mostly below 10 percent in thick ones, the other with about 15 percent in the lower atmosphere of a planet of 5 Earth masses.
:width: 100%
:align: center

Two models for the water in the atmospheres of sub-Neptunes. The percentages are parts of the mass of the atmosphere, for {cite:t}`Kimura2026` only of the lower layer that is mixed with the gas from the magma. Thin means that the atmosphere has less than a tenth of the mass of the planet. Values from {cite:t}`Werlen2025` and {cite:t}`Kimura2026`. Course-original figure ({script}`week5/two_models`).
```

Both models assume that a surface separates the gas from the magma.
Other calculations predict instead that hydrogen and molten silicate mix completely above about 4000 K at the high pressures inside a sub-Neptune, as water and alcohol do.
In a model that includes this result, a cooling sub-Neptune has no fixed surface of magma {cite:p}`Rogers2025` ({numref}`fig:w5-rogers`).
A young, hot planet can store tens of percent of its hydrogen inside.
It releases this hydrogen later, because the border of the mixed interior moves inward while the planet cools.

<!-- Fig. 2 of Rogers et al. 2025 -->
```{figure} ../figures/week5/rogers_2025_structure.avif
:name: fig:w5-rogers
:alt: Quarter cut through a planet that changes smoothly from an orange mixed interior through a layer of silicate rain to a blue envelope of almost pure hydrogen.
:width: 65%
:align: center

Interior of a sub-Neptune in which hydrogen and silicate mix (schematic). In the orange interior both form one fluid that is neither liquid nor gas (supercritical). At the black dashed line, called the binodal, it separates into gas and drops of melt that rain out. RCB marks the borders between layers that move (convective) and layers that do not. Reproduced from {cite:t}`Rogers2025`.
```

Can an observation tell where the water comes from?
In the model of {cite:t}`Kite2020`, hydrogen from the disk that reacts with magma cannot make a gas whose particles have a mean mass above about 7, on a scale where H₂ has 2 and H₂O has 18.
This corresponds to about 20 percent of hydrogen and 80 percent of water by mass, or to only about 31 percent of water when we count molecules.
Thus, a gas with heavier particles would point to water or carbon that arrived in solid bodies, as long as no hydrogen has escaped since.
However, the test depends on the model, because {cite:t}`Werlen2025` find some atmospheres with even more water that was made mainly by reactions.
Mass and radius alone do not answer the question {cite:p}`Lichtenberg2025`, so a spectrum of the atmosphere is required, as for K2-18 b in {ref}`week 8 <week8>`.
A spectrum shows only the upper air, however, which can contain less water than the gas below, because water condenses on the way up and its heavy vapour rises poorly in light hydrogen {cite:p}`Leconte2024`.

## How sure are we?

```{table} Four claims of this week with their evidence.
:name: tab:w5-evidence

| Claim | What was measured | What was assumed | How sure |
|---|---|---|---|
| Magma dissolves much water, and the amount follows the square root of the water pressure {cite:p}`Sossi2023`. | The water in 14 samples of molten mantle rock at about 2173 K and 1 bar total pressure, with up to 0.027 bar of water vapour. | The same law holds at the tens to hundreds of bar and the higher temperatures of a real magma ocean. | **High** for the law at low pressure, **medium** for the exact amount in a planet. The calibration changes the result by about 23 percent, and the pressure is extrapolated, although other types of magma follow the law up to about 1000 bar. |
| Venus lost a large part of its early water {cite:p}`Donahue1992,Way2016`. | The ratio of deuterium to hydrogen in the atmosphere of Venus, about 100 to 150 times the value of Earth. | Venus and Earth started with a similar ratio, light hydrogen escaped more easily than deuterium, and no steady supply of new water keeps the ratio high. | **Medium to high.** The loss is well supported. The amount at the start, the time of the loss and an early ocean are not known. |
| The distance from the star is the main factor that decides if a molten planet becomes solid fast with water, or stays molten and becomes dry {cite:p}`Hamano2013,Lebrun2013,Nicholls2024`. | No cooling magma ocean was ever measured directly. We know only the present state of Venus and Earth. | An atmosphere of mostly steam ({cite:t}`Hamano2013` and {cite:t}`Lebrun2013`), a limit of the heat loss, a known albedo, and a simple exchange of gas between magma and air. | **Medium.** Several models agree on the main idea. The border moves with clouds and with the type of gas. {cite:t}`Boer2025` argue against a classification by sunlight alone, because the limit is absent above molten mantles in their model. Of the three studies in the first column, only {cite:t}`Hamano2013` calculate that the planet becomes dry. |
| Magma makes an important part of the water in the atmospheres of sub-Neptunes {cite:p}`Miozzi2025,Werlen2025,Kimura2026`. | Laboratory experiments on the reaction of hydrogen with molten rock. No observation of a planet proves this origin of its water. | Magma and gas touch and are in chemical balance, and enough iron oxide is available. | **Low.** The reaction is real, but hydrogen dilutes the water in both models of whole planets. They use different methods and were not compared for the same planets. Hydrogen and rock can also mix completely {cite:p}`Rogers2025`. |
```

## Where beginners get lost

- **A greenhouse gas is not a glass roof that traps the air.** The gas absorbs infrared light, so the planet radiates to space from a higher and colder layer, and the surface must be warmer to balance the sunlight.
- **In a runaway greenhouse the temperature does not rise without end.** The heating stops when the planet again gives off as much heat as it absorbs.
- **Reduced and oxidised do not tell us whether the air contains O₂.** The words describe the rock. Even an oxidised magma ocean releases very little free O₂, and mostly H₂O and CO₂. O₂ can build up later, when light splits water and the hydrogen escapes.
- **A magma ocean does not always have a thick atmosphere of steam.** A deep magma ocean keeps most of its water dissolved, so the steam comes late.
- **The mantle of Earth is not liquid today.** It is almost completely solid rock that flows slowly.

## Open questions

- **Did Venus ever have a liquid ocean, or did its water stay as steam from the start?** Start with {cite:t}`Hamano2013`, {cite:t}`Lebrun2013`, {cite:t}`Way2016` and {cite:t}`Donahue1992`.
- **Does the water in the atmosphere of a sub-Neptune come from ice or from a reaction of hydrogen with magma, and can an observation tell the difference?** Start with {cite:t}`Kite2020`, {cite:t}`Miozzi2025`, {cite:t}`Werlen2025` and {cite:t}`Kimura2026`.
- **How much gas do rocky planets keep in their interiors, and which exoplanets still have a magma ocean below an atmosphere today?** Start with {cite:t}`Bower2022` and {cite:t}`Lichtenberg2025`.

```{admonition} Links to the other weeks
:class: seealso
- {ref}`Week 1 <week1>` introduced the density, the albedo, the equilibrium temperature, the greenhouse effect and sub-Neptunes.
- {ref}`Week 2 <week2>` explains how a gas absorbs light and how the temperature changes with height.
- {ref}`Week 3 <week3>` explains giant impacts, the snow line and the disk, and asks if small planets are born with hydrogen or born with water.
- {ref}`Week 4 <week4>` explains how hydrogen escapes to space, which is how Venus could lose its water.
- {ref}`Week 6 <week6>` starts from the core, the mantle and their heat, and continues with convection, plates, tides and lava planets.
- {ref}`Week 7 <week7>` uses magma oceans and outgassing to explain why a hot rocky planet such as 55 Cancri e can have an atmosphere.
- {ref}`Week 8 <week8>` compares the runaway greenhouse with the inner edge of the habitable zone, and uses the available oxygen to test whether K2-18 b has a magma ocean.
```

## References

```{bibliography}
:filter: docname in docnames
```

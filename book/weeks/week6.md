---
myst:
  html_meta:
    description: "What mass and radius say about the inside of a rocky planet, how its mantle flows, and when plates, tides and magnetic fields matter."
---

(week6)=

# Week 6: Exoplanetary geophysics

How the interiors of rocky exoplanets work: structure, mantle convection, volcanism, and magnetic fields.

## Sessions

| Session | Date | Time | Room | Led by |
|---|---|---|---|---|
| Lecture | Tue 16 Mar | 13:00 to 15:00 | 5419.0257 | Tim Lichtenberg |
| Tutorial | Thu 18 Mar | 11:00 to 13:00 | 5419.0257 | Ioannis Panagiotou |
| Discussion | Fri 19 Mar | 11:00 to 13:00 | 5419.0257 | Emeline Decocq, Saphira Brandenberger |

## Materials

| Material | Link |
|---|---|
| Lecture slides | [Slides of week 6 (PDF)](../_static/slides/week6.pdf) |
| Papers for the student talks | Coming soon |
| Worksheet | Coming soon |

```{admonition} Learning goals
:class: tip
After this week you can

- explain why mass and radius do not give a unique interior, and name three interiors that fit the same planet,
- describe how solid rock flows, and use the Rayleigh number to estimate how strongly a mantle convects,
- compare moving plates, a fixed lid and a lid that breaks from time to time, and say why models of larger planets disagree,
- judge a claim about volcanoes or a magnetic field on an exoplanet by what was measured and what was assumed.
```

How does the interior of a rocky planet work, and how much of it can we learn from far away?
You do not need any geology for this chapter, because each topic starts with Earth or with Io, a moon of Jupiter.
The bulk density of a planet is its mass divided by its volume, and the mass-radius diagram compares planets with curves for pure materials ({ref}`week 1 <week1>`).
{ref}`Week 5 <week5>` described how a growing rocky planet melts into a magma ocean, a deep layer of molten rock, and how its heavy iron sinks to the centre.
From the same week we need the core (the ball of iron at the centre), the mantle (the thick layer of rock around it) and the crust (a thin skin of lighter rock).
In Earth, the core contains about one third of the mass, and the mantle is 2,900 km deep.

## Mass and radius are not enough

### One density, several interiors

Mass and radius together determine one number, the bulk density.
However, a planet can contain at least four materials (iron, rock, water and gas), and one number cannot determine four amounts.
Two planets with different interiors can therefore have the same mass and radius.

{numref}`fig:w6-mass-radius` shows the mass-radius diagram for small planets, in which Earth and Venus lie on the curve of a planet with an iron core like that of Earth.
For planets without a substantial atmosphere, such curves can distinguish planets that consist mostly of iron, rock or water ice if the errors in mass and radius are 5 percent {cite:p}`Seager2007`.
The exact amounts, however, remain open.

```{figure} ../figures/week6/mass_radius_curves.avif
:name: fig:w6-mass-radius
:alt: Plot of radius against mass with rising curves for water, rock and iron, in which the seven TRAPPIST-1 planets lie between the Earth-like curve and the rock curve.
:width: 75%
:align: center

Radius against mass for small planets. Solid curves: planets of water ice, rock and iron (like the liquid core of Earth, with some lighter elements). Dashed curve: a planet like Earth, with 32.5 percent of its mass in the iron core. Diamonds: Venus and Earth. Points with error bars: the seven planets of TRAPPIST-1 {cite:p}`Agol2021`. Material laws: {cite:t}`Zeng2016` for iron and rock, {cite:t}`Seager2007` for water. Course-original figure ({script}`week6/mass_radius_curves`).
```

The seven planets of the small star TRAPPIST-1 pull on each other, which shifts the times of their transits.
Four years of these times determine the masses to 3 to 6 percent {cite:p}`Agol2021`.
All seven planets lie slightly above the curve of an Earth-like mixture, which means that they are less dense.

Even if the planets have no thick atmosphere of light gas, at least three explanations remain ({numref}`fig:w6-interiors`).
First, the planets could contain less iron than Earth, about 21 instead of 32 percent of their mass.
Second, they could contain as much iron as Earth and a layer of water on top, which would be about 5 percent of the mass for the outer four planets.
On the inner three planets, which are probably too warm for liquid water, steam with less than 0.01 percent of the mass would be enough to explain the size.
Newer data, however, speak against thick air on planets b and c ({ref}`week 7 <week7>`).
Third, the iron may never have formed a core.
Iron that has reacted with oxygen, as in rust, is called **oxidised iron**, and it stays in the rock of the mantle instead of sinking to the centre.
With the added oxygen and without a dense core, a planet with the same amount of iron is a few percent larger.

```{figure} ../figures/week6/three_interiors.avif
:name: fig:w6-interiors
:alt: Three planets of the same size and density side by side, one with a small iron core, one with a larger core under a thin water layer, and one without a core.
:width: 100%
:align: center

Three interiors that fit TRAPPIST-1 f, with 1.04 Earth masses and 1.045 Earth radii, within the errors. The amounts of iron and water come from {cite:t}`Agol2021`, who use other material laws than we do and find 20 percent iron or 4.5 percent water for this planet. With our laws, the exact radius requires about 16 percent iron or 5.6 percent water. The first two planets are to scale. Course-original figure ({script}`week6/three_interiors`).
```

A situation in which different answers fit the same data is called a **degeneracy**.
A triangle, in which each point is one mixture of iron, rock and water, makes this problem visible ({numref}`fig:w6-triangle`) {cite:p}`Rogers2010`.
Even an exact mass and radius determine only a line in the triangle.
The errors of the measurement widen this line into a band, and better data can only make the band thinner.

```{figure} ../figures/week6/mixture_triangle.avif
:name: fig:w6-triangle
:alt: Triangle with rock, iron and water at its corners, crossed by a narrow band that runs from a mostly rocky mixture with some iron to iron with about a quarter of water.
:width: 65%
:align: center

All mixtures of iron, rock and water that fit the mass and the radius of TRAPPIST-1 f. A corner is a planet of one material, and the marks on the sides are steps of 25 percent. Black line: the exact central values. Dark band: within the errors of {cite:t}`Agol2021`. Light band: within twice the errors. Material laws as in {numref}`fig:w6-mass-radius`, style of {cite:t}`Rogers2010`. Course-original figure ({script}`week6/mixture_triangle`).
```

### How we know rock and iron at high pressure

The curves in the mass-radius diagram are only as good as our knowledge of the materials.
Rock and iron become denser under pressure, and the law that describes the density of a material at each pressure is called its **equation of state**.

Inside Earth, we can test this law with earthquakes, because the travel times of their waves depend on the density and the stiffness of the material along the way.
The pressure is about 140 gigapascal (GPa) at the base of the mantle and about 360 GPa at the centre {cite:p}`Dziewonski1981`.
One GPa is about ten thousand times the air pressure at sea level.
This law is fitted to Earth, so that the curves agree with Earth by construction, and for rocky planets with other masses it is extrapolated {cite:p}`Zeng2016`.

The pressure in larger planets is higher than anywhere in Earth, and there we depend on experiments ({numref}`fig:w6-pressure`).
A small sample can be compressed between two diamonds, or a strong laser can send a shock wave through it.
In laser experiments, **silica**, a simple compound of silicon and oxygen, melts at 8,300 K when the pressure is 500 GPa {cite:p}`Millot2015`.
This is comparable to the pressure at the base of the mantle of a planet with five Earth masses.
For other materials we often rely on calculations.

```{figure} ../figures/week6/pressure_axis.avif
:name: fig:w6-pressure
:alt: Vertical pressure axis from below 100 to above 1,000 gigapascal, on which the laser experiments reach the mantle base of a planet with five Earth masses and go far beyond the centre of Earth.
:width: 65%
:align: center

Pressures inside rocky planets (left) and in laser experiments with silica (right). The axis is logarithmic, and pressure increases downward. Lower blue mark: the highest pressure at which these experiments measured the density of silica. Values for Earth from the material laws of {cite:t}`Zeng2016`, all others from {cite:t}`Millot2015`. For five Earth masses, our own calculation gives a higher value of about 670 GPa. Course-original figure ({script}`week6/pressure_axis`).
```

### Does the star tell us the mixture?

A star and its planets form from the same disk of gas and dust ({ref}`week 3 <week3>`), and the light of the star records how much iron and magnesium this material contained.
Because iron collects mostly in the core and magnesium in the rock, their ratio predicts the size of the core.

However, it is disputed how closely real planets follow this prediction.
{cite:t}`Brinkman2024` compared 20 rocky planets with their stars ({numref}`fig:w6-brinkman`), and a planet that copies its star would lie on a line with a slope of 1.
The same data result in a slope of 1.3 ± 1.0 with one common method of fitting a line, and of 5.6 ± 1.6 with a second method, which treats the errors of the two axes differently.
The first value agrees with a slope of 1, but it is only 1.3 sigma above zero, which would mean no relation.
An earlier study had reported a separate group of planets with very large iron cores, called **super-Mercuries** {cite:p}`Adibekyan2021`, which the new comparison does not find.
Because the errors are large, the present data cannot decide how closely rocky planets follow their stars.

<!-- Fig. 5 of Brinkman et al. 2024 -->
```{figure} ../figures/week6/brinkman_2024_iron.avif
:name: fig:w6-brinkman
:alt: Scatter plot of 20 planets with large error bars and two fitted lines, one almost parallel to the dotted line of equal values and one much steeper.
:width: 90%
:align: center

Core mass fraction (CMF) of rocky planets against the value expected from their stars. Dotted line: planets that copy their star. Purple and green: the common method (OLS) and the second method (ODR). The band around each line shows its 1 sigma range. Darker points: smaller planets. Orange diamonds, from top to bottom: Mercury, Earth, Venus, Mars and the Moon. Below zero (grey area), a planet is less dense than pure rock. Reproduced from {cite:t}`Brinkman2024`.
```

## Rock flows: convection in the mantle

### Solid, and still in motion

The mantle of Earth is solid rock, which we know because it transmits a type of earthquake wave that cannot travel through a liquid.
Under stress, however, hot rock deforms slowly, like the ice of a glacier.
The mantle flows by some centimetres per year, about as fast as a fingernail grows.

Heat drives this flow.
The interior of Earth is still hot from its formation, and the decay of radioactive elements in the rock continues to heat it ({ref}`week 5 <week5>`).
Rock expands when it becomes warmer, so that hot rock is less dense than its surroundings and rises.
Near the surface it loses its heat, becomes denser and sinks again.
This circulation is called **convection** ({numref}`fig:w6-convection`), as in a pot of soup on a stove, only much slower.

```{figure} ../figures/week6/mantle_convection.avif
:name: fig:w6-convection
:alt: Cut through the mantle of Earth in which hot rock rises from the iron core to a gap between two plates, and a cold plate bends and sinks on the other side.
:width: 100%
:align: center

Convection in the mantle of Earth. Red: hot rock rises. Blue: the end of a cold plate bends and sinks below its neighbour. Dark shell: the cold and stiff outer layer, which is broken into plates (see the next section). Black arrows: the flow that closes the loop. The loop is simplified: at most real gaps between plates, shallow rock rises because the plates move apart, and not rock from the core. The thickness of the plates is not to scale. Course-original figure ({script}`week6/mantle_convection`).
```

A small part of the rising rock melts, because the pressure falls on the way up and rock melts at a lower temperature when the pressure is lower.
This **partial melt** is lighter than the solid rock around it, so it can rise to the surface and feed volcanoes.

Heat can also travel through rock that does not move, by **conduction**, in which fast atoms push their slower neighbours.
In rock, conduction is extremely slow.
The time in which heat crosses a layer by conduction is about the depth squared divided by the **thermal diffusivity**, which describes how fast a change in temperature spreads.
For the mantle of Earth this time is about 270 billion years, so that without flow the deep interior would have lost almost none of its heat.

### The Rayleigh number: does the mantle flow?

Warm rock tends to rise, but two effects work against it ({numref}`fig:w6-forces`).
The first effect is **viscosity**, the resistance of a material against flow, which is about 0.001 Pa s (pascal seconds) for water and about $10^{22}$ Pa s for the mantle of Earth.
The second effect is conduction: if warm rock loses its heat to its surroundings before it has risen far, it stops.

```{figure} ../figures/week6/rayleigh_forces.avif
:name: fig:w6-forces
:alt: Sketch of a warm ball of rock with a red arrow upward, black arrows of the resisting flow at its sides and small blue arrows of heat that leaks out.
:width: 100%
:align: center

The competition behind the Rayleigh number. Buoyancy, the upward push on light material, lifts a warm volume of rock (red arrow). Viscosity resists the flow around it (black arrows), and heat leaks into the neighbouring rock (blue arrows). The symbols are those of {eq}`eq:w6-rayleigh`. Course-original figure ({script}`week6/rayleigh_forces`).
```

The **Rayleigh number** divides the **buoyancy**, which pushes the warm rock up, by the two effects that act against it {cite:p}`Moresi1998`:

```{math}
:label: eq:w6-rayleigh
\mathrm{Ra} = \frac{\rho\, g\, \alpha\, \Delta T\, D^{3}}{\kappa\, \eta}
```

Here $\rho$ is the density of the rock, $g$ the gravity, and $\alpha$ the **thermal expansion**, the relative increase of the volume per kelvin.
$\Delta T$ is the difference in temperature between the bottom and the top of the mantle, without the warming that the pressure alone causes because it compresses the rock.
$D$ is the depth of the mantle, $\kappa$ is the thermal diffusivity, and $\eta$ is the viscosity.
A layer starts to convect when its Rayleigh number exceeds a critical value of about 1,000 {cite:p}`Korenaga2010`.

```{admonition} Example in numbers
:class: note
The mantle of Earth, with rounded values: $\rho = 4000$ kg/m³, $g = 10$ m/s², $\alpha = 3\times10^{-5}$ per K {cite:p}`Tachinami2011`, $\Delta T = 2500$ K {cite:p}`ONeill2016`, $D = 2{,}900$ km ($2.9\times10^6$ m), $\kappa = 10^{-6}$ m²/s and $\eta = 10^{22}$ Pa s.
This gives $\mathrm{Ra} = 7.3$ million, about 7,300 times the critical value.
With a viscosity of $10^{21}$ Pa s, which is also a reasonable value, the result is ten times larger.
Papers that use the much lower viscosity of the shallow mantle, about $10^{19}$ Pa s, even quote billions {cite:p}`Korenaga2010`.
```

In each case the mantle of Earth is far beyond the critical value.
Because the depth enters with its third power, we expect strong convection in planets that are larger than Earth.
The weak point of this argument is the viscosity, which falls steeply when rock becomes hotter.
In most models it rises with the pressure, although it may fall again at the very high pressures of large planets {cite:p}`Noack2014`.

### How much heat gets out?

The heat flux through a convecting mantle can be estimated from the Rayleigh number {cite:p}`Tachinami2011`:

```{math}
:label: eq:w6-flux
q \approx k\, \frac{\Delta T}{D} \left(\frac{\mathrm{Ra}}{\mathrm{Ra}_{c}}\right)^{1/3}, \quad \mathrm{Ra}_{c} \approx 1000
```

Here $q$ is the heat flux through the surface in watts per square metre, and $k$ is the **thermal conductivity**, which describes how easily heat passes through the rock.
The first part, $k\,\Delta T/D$, is the flux that conduction alone would produce, and the bracket describes how many times convection increases it ({numref}`fig:w6-flux`).
The formula is for a mantle whose cold top takes part in the flow {cite:p}`Korenaga2010`.
We leave out a constant factor of about 1 to 2, for which {cite:t}`Tachinami2011` use 1.7.

```{admonition} Example in numbers
:class: note
The same mantle with $k = 4$ W/m/K.
Conduction alone gives 0.0034 W/m², or 1.8 TW.
Convection carries 19 times as much heat, about 0.07 W/m², which is 34 TW for the whole Earth.
The measured value is about 47 TW {cite:p}`Davies2010`.
```

```{figure} ../figures/week6/heat_flux_rayleigh.avif
:name: fig:w6-flux
:alt: Line plot on logarithmic axes that is flat at 1 up to a Rayleigh number of 1,000 and then rises steadily, with the mantle of Earth marked at 19 times.
:width: 70%
:align: center

Heat flux relative to conduction alone, against the Rayleigh number. Both axes are logarithmic. Below the critical value of about 1,000 there is no flow, and the ratio is 1. Above it the line follows {eq}`eq:w6-flux`. The point is the example for the mantle of Earth. Course-original figure ({script}`week6/heat_flux_rayleigh`).
```

The estimate provides only the order of magnitude, because the 34 TW become 74 TW with a viscosity of $10^{21}$ Pa s.
In addition, radioactive elements in the crust produce a part of the measured 47 TW, so the mantle itself loses less.

Convection also changes the temperature inside the planet ({numref}`fig:w6-temperature`).
In a flat layer without heat sources, conduction alone would finally produce a temperature that rises evenly from top to bottom.
With flow, the temperature changes steeply only in two thin layers at the top and the bottom.
Between them it rises only slowly with depth.
The cold layer at the top is stiff and is called the **lithosphere**, which includes the crust and the uppermost part of the mantle.
Its strength determines how the whole planet loses its heat.

```{figure} ../figures/week6/temperature_depth.avif
:name: fig:w6-temperature
:alt: Plot of temperature against depth with a straight dashed line for conduction and an S-shaped curve for convection, which changes steeply only near the top and the bottom.
:width: 70%
:align: center

Temperature against depth in the mantle of Earth, with conduction alone after a very long time (dashed, for a flat layer without heat sources) and with convection (solid). The shaded layer is the cold and stiff lithosphere. A sketch: the temperature axis has no numbers, and the thin layers are drawn too thick. Course-original figure ({script}`week6/temperature_depth`).
```

## Plates or one fixed lid

### Earth, Mars and Venus

The cold lithosphere is denser than the hot mantle below it, and hence convection tends to pull it down.
Because cold rock is also strong, however, the surface can only take part in the flow if the stress of the convection breaks the lithosphere.

On Earth, the lithosphere is broken into **plates** that move over the mantle.
At some borders one plate sinks below another one, which is called **subduction**.
The sinking plate brings water into the mantle, where the water lowers the melting temperature of the rock, so volcanoes also form above such plates.
The motion of all plates together is called **plate tectonics**.
The cold, sinking part of a plate pulls the rest behind it, and this pull provides about half of the force that moves the plates {cite:p}`Conrad2002`.
If the lithosphere is too strong, it remains in one piece and does not move, while convection continues below it.
This state is a **fixed lid**, in the literature a stagnant lid.
A planet with a fixed lid loses heat less efficiently, because the heat has to pass the thick lid by conduction, unless much magma rises through it.

Moving plates and a fixed lid both occur in a computer model in which the lithosphere breaks when the stress is high enough {cite:p}`Moresi1998`.
For a medium strength the model shows a third state, in which the lid is quiet for a long time, then breaks and sinks, and then grows again ({numref}`fig:w6-modes`).

```{figure} ../figures/week6/tectonic_modes.avif
:name: fig:w6-modes
:alt: Three panels with moving plates, a thick fixed lid and a broken lid, above curves of heat flux that are steady, low and steady, and low with sudden peaks.
:width: 100%
:align: center

Three ways to lose heat. Upper row: the mantle, with the lithosphere in dark blue and the core in grey. Red: hot rock rises. Blue: cold rock sinks. Black: a plate moves. Lower row: heat flux against time. On average, a lid that breaks loses about as much heat as moving plates. A sketch after the three states in {cite:t}`Moresi1998`. Course-original figure ({script}`week6/tectonic_modes`).
```

Today, Earth is the only known planet with plate tectonics, and Mars has a fixed lid.
Venus is almost as large as Earth, but it has no moving plates of the kind that Earth has, and how its surface moves is disputed.
Radar images from the spacecraft Magellan of February and October 1991 show a volcanic vent, the opening of a volcano, that grew from 2.2 to 4.0 square kilometres and changed shape ({numref}`fig:w6-venus`).
The two images look at the vent from opposite sides, but simulated images show that the viewing direction alone does not explain the difference.
The vent may have collapsed without an eruption, but even such a collapse can be a sign that magma moved below it {cite:p}`Herrick2023`.
Venus is thus probably volcanically active.

<!-- Fig. 2A and 2B of Herrick and Hensley 2023 -->
```{figure} ../figures/week6/herrick_2023_vent.avif
:name: fig:w6-venus
:alt: Two grey radar images of the same area on Venus, in which a small round vent in the left image is larger and irregular in the right image.
:width: 100%
:align: center

Radar images of a volcanic vent on Venus from February 1991 (left, looking east) and October 1991 (right, looking west). The lower vent is larger and has a different shape in the second image, and the upper vent did not change. Dashed line: lava flows that are possibly new. Both images are cut to the area of the vents. Reproduced from {cite:t}`Herrick2023`.
```

### Larger planets: the models disagree

No observation can show yet whether super-Earths ({ref}`week 1 <week1>`) have plates.
All answers come from models, and these models disagree ({numref}`fig:w6-models`).
An early argument was that a planet with a larger mass has plates more easily, because the stress of its convection is higher {cite:p}`Korenaga2010`.
{cite:t}`ONeill2007` scaled Earth up in a computer model and found instead that plates become less likely, because the higher pressure in a larger planet strengthens the faults, which are the fractures along which rock slides.
{cite:t}`Korenaga2010` tested the early argument again and concluded that the size plays a minor role: the stress is higher, but not high enough to break the lithosphere of a dry planet.
In this study, surface water, which can weaken faults, mainly controls whether plates move.
The result also depends on the start.
In one model, a planet of ten Earth masses is less likely than Earth to have plates if the base of its mantle starts at 6,100 K, and more likely if it starts at 8,100 K {cite:p}`Noack2014`.

```{figure} ../figures/week6/super_earth_models.avif
:name: fig:w6-models
:alt: Table of four model results from three papers, of which two find plates less likely on larger planets, one equally likely and one more likely.
:width: 100%
:align: center

Published models of plate tectonics on planets that are larger than Earth, with their main point and their result compared with Earth. After {cite:t}`ONeill2007`, {cite:t}`Korenaga2010` and {cite:t}`Noack2014`. Course-original figure ({script}`week6/super_earth_models`).
```

The Rayleigh number shows why the size could matter, because a larger planet has a deeper mantle and a higher gravity.
If the viscosity stays the same, the Rayleigh number at five Earth masses is about 12 times that of Earth, so that convection pulls harder on the lithosphere {cite:p}`Korenaga2010`.
However, the higher pressure can make the deep rock so stiff that it hardly moves.
If this happens in the lower half of the mantle, the effective Rayleigh number falls to one eighth of its value for the whole mantle, because it grows with the third power of the depth ({numref}`fig:w6-mass`) {cite:p}`Noack2014`.
Most of this gain can then disappear.

```{figure} ../figures/week6/rayleigh_mass.avif
:name: fig:w6-mass
:alt: Line plot in which the Rayleigh number rises to about 25 times that of Earth at eight Earth masses, but only to about 3 times if pressure makes the rock stiffer.
:width: 70%
:align: center

Rayleigh number against planet mass, relative to Earth (grey dashed line). Solid line: constant viscosity, with the scaling of {cite:t}`Korenaga2010`. Orange dashed line: a mantle that becomes stiffer under pressure. Its reduction to one eighth is from {cite:t}`Noack2014`, and we place it at eight Earth masses and let it grow slowly from one Earth mass. Shaded: what we do not know. A sketch and not a prediction. Course-original figure ({script}`week6/rayleigh_mass`).
```

The state of a planet can also change with time.
One model follows a planet with a mantle as deep as that of Earth ({numref}`fig:w6-life`) {cite:p}`ONeill2016`.
After a hot start, the lid is fixed at first, because the soft mantle cannot pull strongly on it.
The lid then breaks from time to time, and plates move only after about 3 to 10 billion years, depending on the run of the model.
After the planet has cooled, it ends with a fixed lid again.
When the same model starts cold, plates begin to move almost at once.
Therefore, plate tectonics may be only a phase in the life of a planet.

```{figure} ../figures/week6/tectonic_life.avif
:name: fig:w6-life
:alt: Time bar with four stages in a row, a hot fixed lid, a lid that breaks from time to time, moving plates after about 3 to 10 billion years, and a cold fixed lid.
:width: 100%
:align: center

The life of a planet with the size of Earth in one model that starts hot. The model determines the order of the stages, and all lengths are only sketched. After the results of {cite:t}`ONeill2016`. Course-original figure ({script}`week6/tectonic_life`).
```

## Heat from tides, and a surface heated by starlight

### Tides: the lesson of Io

The Moon and Io have almost the same size and mass {cite:p}`Peale1979`, and yet the Moon has no active volcanoes, while Io is the most volcanically active body in the solar system {cite:p}`Pettine2024`.
Tides explain this difference.

Jupiter pulls more strongly on the near side of Io than on its far side, which stretches Io into the shape of a rugby ball.
On a circular orbit with locked rotation ({ref}`week 1 <week1>`) and an upright axis, this shape would never change, and no heat would be produced.
However, the orbit of Io is slightly elongated, so that Io is stretched more when it is close to Jupiter and less when it is far away ({numref}`fig:w6-tides`).
The rock is therefore deformed again and again, and friction inside the rock turns this motion into heat, which we call **tidal heating**.
The orbit of the Moon is elongated, too.
However, Earth has about 300 times less mass than Jupiter and stretches the Moon much less at a similar distance.

```{figure} ../figures/week6/tides.avif
:name: fig:w6-tides
:alt: Two orbits side by side, an elongated one on which the body is long near the star that it orbits and almost round far away, and a circular one on which its shape never changes.
:width: 100%
:align: center

Tidal heating. Left: on an elongated orbit the body is stretched more when it is near its star or planet and less when it is far away. Right: on a circular orbit with locked rotation and an upright axis the shape stays the same, and there is no heat. Dotted circles: the round shape. The stretching and the shape of the orbit are drawn far too large. Course-original figure ({script}`week6/tides`).
```

Friction should make the orbit circular, which would end the heating.
For Io this does not happen, because Io, Europa and Ganymede move in an orbital resonance ({ref}`week 3 <week3>`).
The regular pull of the other two moons keeps the orbit of Io elongated.
{cite:t}`Peale1979` calculated an eccentricity ({ref}`week 1 <week1>`) of only 0.0043 and showed that this is probably enough to melt a large part of Io.
Only days after this paper appeared, the spacecraft Voyager 1 passed Io.
One of its images shows two volcanic plumes, the first evidence of active volcanism outside Earth {cite:p}`Morabito1979`.

It is still disputed where in Io the heat is produced.
Heating in a soft layer near the top and heating deep in the mantle predict different patterns at the surface.
{cite:t}`Pettine2024` tested these patterns with infrared images from the spacecraft Juno, which also observed the poles ({numref}`fig:w6-io`).
No model matches their map of the volcanoes well.
The map is anti-correlated with the patterns of both shallow and deep heating, and a uniform distribution fits better than any one of the models.
The authors reject the conclusion that the volcanoes show shallow heating, whereas {cite:t}`Davies2024` find the data of the same instrument consistent with heating in a shallow layer, a global magma ocean, or both.
Measurements of the gravity by Juno exclude one of these answers: the tides change the shape of Io too little for a global magma ocean near the surface {cite:p}`Park2025`.

<!-- Fig. 1 of Pettine et al. 2024, rows 2 to 4 -->
```{figure} ../figures/week6/pettine_2024_io.avif
:name: fig:w6-io
:alt: Six coloured globes of Io, with a few bright spots in the observed maps, smooth patterns brightest at the poles for deep heating, and brightest near the equator for shallow heating.
:width: 100%
:align: center

Volcanoes of Io and two of the three models in the paper. Left: infrared light at 4.8 micrometres, measured by Juno. Middle and right: heat flow if tides heat the deep mantle or a shallow layer (asthenosphere). Upper row: the side that faces Jupiter, from the north. Lower row: the opposite side, from the south. The half dots are not volcanoes: they mark the north pole (red), the south pole (white), the point that faces Jupiter (yellow) and the point opposite to it (black). Left colour bar: brightness in the infrared. Right colour bar: heat flow in the models. Rearranged from {cite:t}`Pettine2024`.
```

### A claim to judge: volcanoes on L 98-59 b

Tides may also heat rocky planets of other stars, and L 98-59 b is a promising candidate.
It has about 0.84 Earth radii {cite:p}`Christiansen2025` and orbits a nearby M dwarf.
{cite:t}`BelloArufe2025` observed four of its transits with JWST and published "evidence for a volcanic atmosphere".

**What was measured** is a transmission spectrum, which is the depth of the transit at each infrared wavelength ({numref}`fig:w6-l9859b`, {ref}`week 2 <week2>`).
A model with an atmosphere of sulfur dioxide is preferred by 3.6 sigma in a Bayesian comparison over a flat line, which stands for a planet without air.
Volcanoes on Earth and Io release this gas, but starlight can also make it from water and hydrogen sulfide ({ref}`week 2 <week2>`).
An analysis with a second computer code prefers sulfur dioxide over other atmospheres by 2.2 sigma, but finds only a weak preference for an atmosphere over a flat line.
According to the authors, neither a planet without air nor spots on the star can be formally rejected.
They do not claim a detection.

**What was assumed** is, first, that the signal comes from the planet and not from spots on the star or from the instrument.
Without a supply, an atmosphere with a pressure of 10 bar would escape within about 0.01 billion years, and volcanoes are the proposed supply.
In this estimate, the volcanoes must be at least eight times as active as those of Io per unit of mass, a number that depends on the assumed rate of escape and on the assumed gas in the magma.
Tides on an elongated orbit are thought to provide the heat, which grows with the square of the eccentricity.
Newer data give an eccentricity of about 0.03 with an error of about 0.02, and in one model this is enough for a partly molten mantle and a heat flow like that of Io {cite:p}`Cadieux2025`.
Neither a volcano nor the tidal heat has been observed directly.

<!-- Fig. 2 of Bello-Arufe et al. 2025 -->
```{figure} ../figures/week6/belloarufe_2025_spectrum.avif
:name: fig:w6-l9859b
:alt: Infrared spectrum in which the model curves with sulfur dioxide reach about 10 to 17 parts per million above a flat line near 4 micrometres, which is less than the error bar of one point.
:width: 90%
:align: center

Transit depth of L 98-59 b in parts per million. White points: data in wide bins. Grey points: the same data in narrow bins, which were used for the fits. Coloured curves: models with sulfur dioxide, one of them a prediction from {cite:t}`Seligman2024`. Orange band: 2 sigma range of the best-fit atmosphere. Dashed line: a planet without an atmosphere, with one level for each detector. Reproduced from {cite:t}`BelloArufe2025`.
```

```{admonition} Judge for yourself
:class: tip
Look at {numref}`fig:w6-l9859b` before you read on.

- How large is the difference between the model with sulfur dioxide and the flat line, compared with the error bars?
- Which step is the weakest: from the spectrum to a gas, from the gas to volcanoes, or from volcanoes to tides?
- Which single observation would change your mind?
```

The tidal heat itself is uncertain, because tides can limit themselves.
Friction is strongest in rock that is neither very stiff nor very soft {cite:p}`Nicholls2025`, because stiff rock hardly deforms and soft rock hardly resists.
When tides heat the mantle strongly, it melts partly and becomes softer, so that the friction decreases and the heating becomes weaker ({numref}`fig:w6-brake`).
A model of three planets of the star L 98-59 includes this loop and an atmosphere that slows the loss of heat {cite:p}`Nicholls2025`.
Over the 200 million years that it covers, the mantles stay hot and soft if the planets have thick atmospheres and orbits that are elongated enough.
The tidal heat is then up to 100 times lower than earlier estimates.

```{figure} ../figures/week6/tidal_brake.avif
:name: fig:w6-brake
:alt: Loop of three boxes in which tidal heat makes the mantle hotter and softer, soft rock has less friction, and less friction lowers the tidal heat. A box beside the loop says that an atmosphere slows the loss of heat.
:width: 90%
:align: center

The loop that limits tidal heating in a mantle that is already hot and partly molten. In stiff rock, by contrast, softening increases the heating. An atmosphere slows the loss of heat, so that less tidal heat is enough to keep the mantle hot. A sketch after {cite:t}`Nicholls2025`. Course-original figure ({script}`week6/tidal_brake`).
```

### Starlight: a surface that melts from outside

The day side of a planet that is very close to its star can be hot enough to melt rock.
Such a planet is a **lava planet**.
One example is K2-141 b, which orbits its star in less than seven hours {cite:p}`Christiansen2025`.
Infrared observations show a day side at 2,050 ± 360 K, whereas the night side was not detected {cite:p}`Meier2026`.

A surface at 2,000 K radiates about 900,000 W/m², about ten million times the heat flux from the interior of Earth.
Almost all of this energy is starlight, which the surface radiates again and which does not heat the deep mantle.

Nevertheless, the contrast between day and night can steer the flow of the mantle.
In a model of K2-141 b, the magma ocean on the day side is only 200 to 300 km deep, or 2 to 3 percent of the radius ({numref}`fig:w6-lava`) {cite:p}`Meier2026`.
This model has a day side at 3,000 K, hotter than the measured value.
If the lithosphere of the model is strong, hot rock rises below the centres of both sides, and cold rock sinks near the border between day and night.
The night side then has a cold solid surface with some melt below it, so that volcanoes can erupt there.

```{figure} ../figures/week6/lava_planet.avif
:name: fig:w6-lava
:alt: Cut through a planet with starlight from the left, a thin magma ocean on the day side, a dark solid shell on the night side, hot rock that rises below both sides, and cold rock that sinks between the two.
:width: 100%
:align: center

Cut through the lava planet K2-141 b in models with a strong lithosphere and a day side of 3,000 K. Red: hot rock rises. Blue: cold rock sinks. Black: flow towards the border between day and night. Orange: melt. The magma ocean and the shell are drawn too thick. A model result that nobody has observed, sketched after {cite:t}`Meier2026`. Course-original figure ({script}`week6/lava_planet`).
```

## Magnetic fields, and three windows into a planet

### What a dynamo requires

The magnetic field of Earth originates in its core, where a solid **inner core** of iron is surrounded by a liquid **outer core**.
Liquid iron conducts electricity, and when it moves through a magnetic field, it produces electric currents, which in turn produce a magnetic field.
If the liquid moves fast enough and in a suitable pattern, the field maintains itself, and this process is called a **dynamo** ({numref}`fig:w6-dynamo`).
The rotation of the planet helps to order the flow and to produce a large, regular field.

```{figure} ../figures/week6/dynamo.avif
:name: fig:w6-dynamo
:alt: Cut through Earth with a small solid inner core, a liquid outer core with circling arrows, a mantle that carries heat outward, and magnetic field lines outside.
:width: 100%
:align: center

How the dynamo of Earth works. Arrows in the outer core: liquid iron rises (red), loses heat at the top and sinks again (blue). Red arrows in the mantle: heat that leaves the core. Blue lines outside Earth: the magnetic field. A sketch. The radii of the inner core and the outer core are to scale {cite:p}`Dziewonski1981`. Course-original figure ({script}`week6/dynamo`).
```

The liquid moves partly because the mantle removes heat from the core, so that the iron at the top cools and sinks.
In addition, iron freezes onto the inner core while the core cools, and the light elements that do not fit into the solid stay in the liquid and rise.
In the model of {cite:t}`Tachinami2011`, the dynamo stops when the mantle removes less heat than the iron can transport by conduction alone, because the iron then does not have to move.
This rule leaves out the stirring by the light elements, which can keep a dynamo running with less cooling.
Hence, the magnetic field depends on the convection of the mantle as well as on the core.

How long the field lasts depends on the model, and the viscosity of deep rock is again a main unknown.
The model of Tachinami and colleagues covers planets from 0.1 to 10 Earth masses ({numref}`fig:w6-lifetime`).
If the core starts about 1,000 K hotter than the mantle, the field lasts longest at about one Earth mass, for about 12 billion years.
On heavier planets the pressure makes the mantle so stiff that it no longer cools the core efficiently, and the field disappears much earlier.
If the core starts even hotter, larger planets can also keep their field for a long time.

<!-- Fig. 10a of Tachinami et al. 2011 -->
```{figure} ../figures/week6/tachinami_2011_lifetime.avif
:name: fig:w6-lifetime
:alt: Line plot in which the lifetime rises from about 4 to 12 billion years up to one Earth mass and then drops below 1 billion years for the coolest core, but not for the hottest.
:width: 65%
:align: center

Lifetime of the magnetic field (IMF, intrinsic magnetic field) against planet mass in one model, on logarithmic axes. Each line has a different value of $\Delta T_\mathrm{CMB}$, which is how much hotter the core starts than the mantle above it. In three of the four lines the lifetime falls sharply above a critical mass, which is larger when the core starts hotter. Reproduced from {cite:t}`Tachinami2011`.
```

No magnetic field of a rocky exoplanet has been confirmed.
The search uses radio waves, because electrons that spiral in the magnetic field of a planet emit them.
A well-studied case is the giant planet tau Bootis b, from whose system the radio telescope LOFAR recorded two possible signals in 2017.
New observations in 2020 covered 70 percent of the orbit, including the positions of the first signals, and found no emission ({numref}`fig:w6-radio`) {cite:p}`Turner2024`.
Two main explanations remain: an error of the instrument in 2017 or an emission that changes with the activity of the star.
However, silence does not exclude a field.
The highest frequency of these waves is proportional to the strength of the field, so a weak field emits below the observed range.

```{figure} ../figures/week6/radio_signal.avif
:name: fig:w6-radio
:alt: Two horizontal bars for one orbit, with short observed parts and two possible signals in 2017, and long observed parts without a signal in 2020.
:width: 100%
:align: center

Parts of the orbit of tau Bootis b that LOFAR observed in 2017 and in 2020 (blue). Position 0 is the point closest to the star. Hatched bars: possible signals in 2017, which were absent at the same positions in 2020. The observation between 0.15 and 0.25 is drawn in full, although radio interference spoiled its first five hours. Values from {cite:t}`Turner2024`. Course-original figure ({script}`week6/radio_signal`).
```

For beta Pictoris b, a young giant planet, a preprint of 2026 reports radio bursts that require a field of at least 0.63 or 1.25 kilogauss, depending on how the waves form {cite:p}`OrtizCeballos2026`.
The position of the bursts on the sky fits the planet and not its star.
For comparison, the field at the magnetic poles of Earth is about 0.6 gauss, calculated from the magnetic moment in {cite:t}`Gunell2018`.
If other groups confirm the bursts, this will be the first direct limit on the field strength of an exoplanet.

### How can we see the interior of an exoplanet?

The interior of an exoplanet cannot be observed directly, but there are three indirect tests, each with its own weakness ({numref}`fig:w6-windows`).

```{figure} ../figures/week6/three_windows.avif
:name: fig:w6-windows
:alt: Diagram with three arrows from a planet to gas from volcanoes, light of the bare surface, and exact mass and radius, each with what it tells and how it misleads.
:width: 100%
:align: center

Three windows into the interior of a rocky exoplanet, with what each one can tell and how it can mislead us. Course-original figure ({script}`week6/three_windows`).
```

The first test is gas from volcanoes, as proposed for L 98-59 b.
Such gas would show that rock melts inside the planet.
The same gas can also have another source, however.

The second test is the infrared light of a planet without air, because each mineral absorbs and emits at its own wavelengths.
Laboratory measurements allow us to calculate this light for a planet like LHS 3844 b, a hot rocky planet without thick air ({ref}`week 7 <week7>`) {cite:p}`Paragas2025`.
The total reflectivity of one rock can change by up to a factor of seven between a solid slab and a fine powder, and the infrared light changes, too ({numref}`fig:w6-rocks`).
The wavelengths at which the minerals absorb are nevertheless a better guide to the type of rock than the total reflectivity.

<!-- Fig. 8 (middle and lower panel) of Paragas et al. 2025 -->
```{figure} ../figures/week6/paragas_2025_rocks.avif
:name: fig:w6-rocks
:alt: Two plots of infrared light against wavelength for the same granite, in which the powder is much fainter than the slab near 4 micrometres and all three dip near 9 micrometres.
:width: 60%
:align: center

Calculated infrared light of a planet like LHS 3844 b covered by granite, as a solid slab (blue), crushed (green) and as a fine powder (gold). Top: eclipse depth. Bottom: temperature of an equally bright black body. Dashed lines: surfaces that emit equally well at all wavelengths. Marked: scattering by fine grains (transparency) and absorption by bonds of silicon and oxygen (Si-O stretching). Reproduced from {cite:t}`Paragas2025`.
```

The type of rock matters, because granite, which is rich in silica, forms on Earth with the help of water and plate tectonics {cite:p}`Zieba2026`.
However, rock with much silica can also form without water, when a thick crust of basalt, the dark rock of many lava flows, melts again {cite:p}`Zieba2026`.
Basalt in turn does not exclude plates, because it forms the crust below the oceans of Earth.
Three eclipses of LHS 3844 b, observed with JWST, agree best with a dark surface that is poor in silica ({numref}`fig:w6-lhs3844`) {cite:p}`Zieba2026`.
One example is basalt with 51 percent silica, whereas a granite with 73 percent silica disagrees with the data.

<!-- Fig. 2 of Zieba et al. 2026 -->
```{figure} ../figures/week6/zieba_2026_spectrum.avif
:name: fig:w6-lhs3844
:alt: Spectrum in which the points follow the curves of two dark rocks and of a black body, while the granite curve lies clearly below them, most of all near 9 micrometres.
:width: 80%
:align: center

Infrared light of LHS 3844 b relative to its star. Red points: the first three eclipses with JWST. Blue square: Spitzer. Curves: calculations for a black body and for slabs of three rocks, rich in silica (felsic) or poor in it (mafic, ultramafic). In brackets: the disagreement with the data. A second granite with less silica, the rock in {numref}`fig:w6-rocks`, is not shown and still fits as a slab (1.7 sigma). Reproduced from {cite:t}`Zieba2026`.
```

Eight more eclipses speak against loose, fine grains {cite:p}`Paragas2026`.
The combined spectrum of all eleven eclipses also shows a weak feature between 10 and 12 micrometres (1.9 to 3.5 sigma), which may come from the instrument.
If this feature is real, none of the rock samples in two laboratory collections matches well, whereas fayalite, a mineral rich in iron, could explain it.
The type of rock therefore remains open.

The third test is a very exact mass and radius, with the limits described above.
Because each test can mislead us, a convincing case requires more than one of them.

## How sure are we?

```{table} Five claims of this week with their evidence.
:name: tab:w6-evidence

| Claim | What was measured | What was assumed | How sure |
|---|---|---|---|
| The TRAPPIST-1 planets contain less iron than Earth, or more light material {cite:p}`Agol2021,Rogers2010`. | Four years of shifted transit times give the masses to 3 to 6 percent. With the radii, all seven planets follow one mass-radius curve, with lower densities than a planet like Earth. | No thick atmosphere, layers like in Earth, the behaviour of rock, iron and water at high pressure, and the mass and radius of the star. | **High for the low density, low for the cause.** Less iron, a water layer on the outer four planets, or oxidised iron without a core fit the same data. |
| The iron content of rocky planets follows the iron content of their stars {cite:p}`Brinkman2024`. | Masses and radii of 20 planets, and the iron and magnesium in the light of their stars. | The surface of the star shows the composition of the disk. The planets have only a core and a mantle, without much water or gas. | **Low to medium.** Two methods give slopes of 1.3 ± 1.0 and 5.6 ± 1.6 for the same data. About 75 percent of the planets agree with their star within 1 sigma, but in our reading the large errors help this agreement. |
| Rocky planets that are larger than Earth have plate tectonics {cite:p}`Korenaga2010,Noack2014,ONeill2016,ONeill2007`. | Nothing on exoplanets. One planet with plates today, and data on the surfaces of Venus and Mars. | The strength of the lithosphere, the amount of water, the viscosity at high pressure and the temperature after formation. | **Low.** The answer changes with the assumptions, and plates may be only a phase in time. |
| L 98-59 b has volcanoes that are driven by tides and feed an atmosphere of sulfur dioxide {cite:p}`BelloArufe2025,Nicholls2025`. | The transmission spectrum from four transits with JWST. A model with sulfur dioxide is preferred over a flat line by 3.6 sigma, a value that looks too strong ({ref}`week 2 <week2>`). A second computer code prefers sulfur dioxide over other atmospheres by 2.2 sigma, but finds only a weak preference for an atmosphere over a flat line. | The signal comes from the planet and not from spots on the star. Volcanoes replace the gas that escapes. The orbit stays slightly elongated. | **Low.** A planet without air also fits the data. Volcanoes and tidal heat are not seen, and models of the tidal heat differ by up to a factor of 100. |
| The surface of LHS 3844 b is dark and is not the granite with the most silica {cite:p}`Paragas2026,Zieba2026`. | Eleven eclipses with JWST from 5 to 12 micrometres, and an older measurement with Spitzer. In the first three eclipses, slabs of basalt and of a granite with less silica fit, and the granite with the most silica disagrees at 8.9 sigma. | The surface has no air above it and resembles rocks from laboratory collections. | **High for the dark surface, low for the type of rock.** The combined spectrum of all eleven eclipses has a weak feature beyond 10 micrometres, which none of the rock samples in two laboratory collections fits, unless it comes from the instrument. The first data also fit a powder that small impacts and the stellar wind have darkened. The later data speak against loose grains. |
```

## Where beginners get lost

- **The mantle of Earth is not liquid magma.** Hot solid rock flows very slowly, and only a small part of it melts, mostly near the surface. A magma ocean ({ref}`week 5 <week5>`) is a different state.
- **A higher Rayleigh number does not mean plate tectonics.** It means strong convection. Plates also need a lithosphere that breaks.
- **Starlight is not one more source of heat for the interior.** It heats the surface, and almost all of it goes back to space.
- **A magnetic field is not a proven shield for an atmosphere.** A field stops some types of loss and can help others ({ref}`week 4 <week4>`). Venus has no strong field of its own today, but it has a thick atmosphere.

## Open questions

- **Which observation could show whether a rocky exoplanet has moving plates or one fixed lid?** Start with {cite:t}`Korenaga2010`, {cite:t}`Noack2014` and {cite:t}`ONeill2016`.
- **Do volcanoes replace the lost atmospheres of small planets around small stars, and can we prove that a gas comes from a volcano?** Start with {cite:t}`BelloArufe2025`, {cite:t}`Nicholls2025` and {cite:t}`Meier2026`.
- **Do rocky exoplanets have magnetic fields, and how can we detect one?** Start with {cite:t}`Tachinami2011`, {cite:t}`Turner2024` and {cite:t}`OrtizCeballos2026`.

```{admonition} Links to the other weeks
:class: seealso
- {ref}`Week 1 <week1>` introduced the mass-radius diagram, super-Earths, M dwarfs and locked rotation.
- {ref}`Week 2 <week2>` explains the transmission spectrum, the eclipse, the spots of the star and the comparison of models.
- {ref}`Week 3 <week3>` explains the disk that star and planets share, and orbital resonances.
- {ref}`Week 4 <week4>` explains how an atmosphere escapes. Volcanoes can replace the lost gas.
- {ref}`Week 5 <week5>` explains core, mantle and magma ocean.
- {ref}`Week 7 <week7>` needs the lava planet and the bare rock surface.
- {ref}`Week 8 <week8>` needs volcanoes and plates for the carbon cycle.
```

## References

```{bibliography}
:filter: docname in docnames
```

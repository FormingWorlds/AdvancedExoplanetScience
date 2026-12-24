(week2)=

# Week 2: Observations and atmospheric retrievals

How we detect exoplanets, how we measure their spectra, and how we infer the composition and temperature of their atmospheres.

## Sessions

| Session | Date | Time | Room | Led by |
|---|---|---|---|---|
| Lecture | Tue 16 Feb | 13:00 to 15:00 | 5419.0257 | Tim Lichtenberg |
| Tutorial | Thu 18 Feb | 11:00 to 13:00 | 5419.0257 | Ioannis Panagiotou |
| Discussion | Fri 19 Feb | 11:00 to 13:00 | 5419.0257 | Emeline Decocq, Saphira Brandenberger |

## Materials

| Material | Link |
|---|---|
| Lecture slides | [Slides of week 2 (PDF)](../_static/slides/week2.pdf) |
| Papers for the student talks | Coming soon |
| Worksheet | Coming soon |

```{admonition} Learning goals
:class: tip
After this week you can

- explain what a scale height is, and estimate how large the signal of an atmosphere is in a transit,
- say what we measure when a planet stands in front of its star, behind it and next to it, and which side of the planet we see,
- read a spectrum of an exoplanet, and name clouds, star spots and noise as other reasons for its shape,
- explain what a retrieval, a prior and a posterior are, and judge how strong the evidence for a molecule is.
```

{ref}`Week 1 <week1>` showed how we find a planet and how we measure its size and its mass, but these numbers say little about the air of the planet, and no spacecraft can travel there to take a sample.
What we know about the atmospheres of exoplanets comes from light.
We split it into its wavelengths and measure the brightness at each one, and the result is a **spectrum**.
This chapter explains how the spectrum of an exoplanet arises, how we read it, and how far we can trust what we read.
Several terms from week 1 return here, among them the transit, the transit depth and the spots of a star.

## What an atmosphere is and how it absorbs light

An **atmosphere** is a layer of gas that the gravity of a planet holds.
It has no sharp upper edge, because the gas becomes thinner with height until it ends in empty space.

### The scale height: how fast the pressure falls

The pressure at each level carries the weight of all the gas above it, and therefore falls with height.
The **scale height** is the height over which it falls by a factor of about 2.7.
This height is about 8 km on Earth and about 24 km on Jupiter, while it reaches about 900 km on WASP-39 b ({numref}`fig:w2-pressure-height`).
WASP-39 b is a hot giant planet with 0.28 Jupiter masses and 1.27 Jupiter radii {cite:p}`Wakeford2018`, and it is the main example of this chapter.

```{figure} ../figures/week2/pressure_height.avif
:name: fig:w2-pressure-height
:width: 100%
:align: center

Height against pressure for Earth, Jupiter and WASP-39 b, starting at 1 bar. The pressure axis is logarithmic. The two panels show the same three planets with a different height axis. The thick bars mark one scale height. Calculated with Eq. {eq}`eq:w2-scale-height` for a constant temperature of 288 K, 165 K and 1100 K and a mean mass of a gas particle of 29, 2.2 and 2.3 hydrogen atoms. Course-original figure ({script}`week2/pressure_height`).
```

If the temperature is the same at all heights, the pressure $P$ at the height $z$ is

```{math}
:label: eq:w2-pressure
P(z) = P_0\, e^{-z/H}
```

Here $P_0$ is the pressure at the bottom and $H$ is the scale height, so the factor of about 2.7 is the number $e$.
The scale height depends on the temperature, the particle mass and the gravity {cite:p}`Brown2001`.

```{math}
:label: eq:w2-scale-height
H = \frac{k_{\mathrm{B}}\,T}{\mu\, m_{\mathrm{H}}\, g}
```

Here $T$ is the temperature of the gas, $g$ is the gravity of the planet, $\mu$ is the mean mass of a gas particle in units of the hydrogen atom, $m_{\mathrm{H}}$ is the mass of the hydrogen atom, and $k_{\mathrm{B}}$ is the Boltzmann constant.
A hot and light gas on a planet with low gravity therefore produces a tall atmosphere, whereas a cold and heavy gas produces a thin one.

```{admonition} Example in numbers
:class: note
WASP-39 b with $T = 1100$ K, $\mu = 2.3$ (mostly hydrogen and helium) and $g = 4.3$ m/s² has $H = 920$ km.
Earth with $T = 288$ K and $\mu = 29$ (mostly nitrogen and oxygen) has $H = 8.4$ km.
If the gas of WASP-39 b were pure water vapour, with $\mu = 18$, its scale height would be only about 120 km.
```

### The temperature can fall or rise with height

The ground of Earth is warm, and the air above it becomes colder with height.
Between about 20 and 50 km the temperature rises again ({numref}`fig:w2-temperature-height`), because ozone absorbs the ultraviolet light of the Sun there and heats the air.
Above this layer the temperature falls once more up to about 90 km.
Higher still it rises to about 1000 K ([U.S. Standard Atmosphere 1976](https://ntrs.nasa.gov/citations/19770009539)), because the very thin gas there absorbs the most energetic ultraviolet light.
A region in which the temperature rises with height is called a **thermal inversion**.
A giant planet close to its star can have an inversion too, if a gas or fine particles high in its atmosphere absorb much starlight.
Without such an absorber the temperature usually falls.

```{figure} ../figures/week2/temperature_height.avif
:name: fig:w2-temperature-height
:width: 100%
:align: center

Left: mean temperature of the air of Earth against height, from the [U.S. Standard Atmosphere 1976](https://ntrs.nasa.gov/citations/19770009539). The blue zone marks where ozone warms the air. Right: two possible profiles of a hot giant planet, one that only falls and one with an inversion at the top. The right panel is schematic. Course-original figure ({script}`week2/temperature_height`).
```

### Each gas absorbs its own wavelengths

A molecule can rotate and vibrate only with certain energies, so it absorbs light only at certain wavelengths, which differ from gas to gas.
Many neighbouring lines together form a **band**, and the pattern of the bands works like a fingerprint ({numref}`fig:w2-gas-fingerprints`).
Single atoms such as sodium absorb in a few separate lines.
In the infrared, where wavelengths are measured in micrometres (µm), water has many bands between 1 and 8 µm.
Carbon dioxide has a very strong band at 4.3 µm, where water and methane absorb much less.
Methane is strong at 3.3 µm and carbon monoxide at 4.7 µm.

```{figure} ../figures/week2/gas_fingerprints.avif
:name: fig:w2-gas-fingerprints
:width: 100%
:align: center

Absorption strength of one molecule of four gases against wavelength, at 900 K and 0.01 bar. Each curve is the mean over narrow intervals of wavelength, so single lines are not visible. Both axes are logarithmic. Values below 10⁻²⁶ cm² are drawn at the lower edge. The dashed line marks the strong band of carbon dioxide at 4.3 µm. Data of the software petitRADTRANS {cite:p}`Molliere2019`. Course-original figure ({script}`week2/gas_fingerprints`).
```

### Why a planet looks larger in one colour

Imagine a planet in front of its star, where a small part of the starlight passes through the thin ring of atmosphere around the planet.
At a wavelength that the gas does not absorb, the ring is transparent, and we see only the shadow of the planet itself.
At a wavelength that the gas absorbs strongly, the ring is opaque up to a greater height, so the planet blocks a little more light and the transit is a little deeper ({numref}`fig:w2-ring-two-colours`).
The transit depth measured at many wavelengths is the **transmission spectrum**.

```{figure} ../figures/week2/ring_two_colours.avif
:name: fig:w2-ring-two-colours
:width: 100%
:align: center

The same planet in front of its star at two wavelengths. At wavelength A the ring of atmosphere is transparent. At wavelength B it is opaque, and the transit is deeper (the dashed line repeats the depth at A). Right: the transit depth against wavelength is the transmission spectrum. The ring is drawn far too thick. Course-original figure ({script}`week2/ring_two_colours`).
```

{cite:t}`Seager2000` predicted this effect, and {cite:t}`Brown2001` worked out how large the signal is.
The change of the transit depth is approximately

```{math}
:label: eq:w2-signal
\Delta \delta \approx \frac{2\, R_{\mathrm{p}}\, n\, H}{R_{\star}^{2}}
```

Here $R_{\mathrm{p}}$ is the radius of the planet, $R_\star$ is the radius of the star, and $H$ is the scale height.
The number $n$ counts the scale heights between the level that we see at a wavelength with weak absorption and the level that we see at a wavelength with strong absorption.
The ring between these two levels has the area $2\pi R_{\mathrm{p}}\, n H$, which we divide by the area of the star, $\pi R_\star^2$.
Because the gas thins out exponentially, $n$ is about the natural logarithm of the ratio of the absorption strengths.
A band that is 10,000 times stronger than its surroundings therefore corresponds to $n \approx 9$.

```{admonition} Example in numbers
:class: note
WASP-39 b orbits a star of about 0.9 solar radii {cite:p}`Christiansen2025`, and its transit depth is 2.1 percent.
One scale height ($n = 1$) changes this depth by about 425 parts per million, or 0.0425 percent.
Earth in front of the Sun gives 0.2 parts per million for one scale height.
Earth in front of a small star with 0.12 solar radii gives 15 parts per million.
```

Hot giant planets were therefore studied first.
They are large, and their gas is hot and light.
Rocky planets can be studied in this way only around small stars, and even there the signal is close to the limit of our instruments.

## Three views of a planet

A planet can stand in front of its star, behind it, or next to it ({numref}`fig:w2-three-views`).

```{figure} ../figures/week2/three_views.avif
:name: fig:w2-three-views
:width: 100%
:align: center

Three positions of a planet on its orbit, seen from above, and what we measure at each one. The coloured arcs mark the part of the planet that sends the signal to us: the edge (1), the day side (2), and the side that faces us (3). The light half of each planet is its day side. A single planet is rarely seen in all three ways, because an image requires a planet far from its star. Not to scale. Course-original figure ({script}`week2/three_views`).
```

### In front of the star: the edge of the atmosphere

During a transit the night side of the planet faces us, and it is dark.
The signal comes from the starlight that passes through the edge of the atmosphere, which is the border between day and night.
The transmission spectrum shows which gases are present at this border.
It tells us less about the temperature, which changes the signal mainly through the scale height, together with the gravity and the mass of the gas particles.

### Behind the star: the light of the day side

Half an orbit later the planet goes behind its star, which is called an **eclipse** or secondary eclipse.
Just before that, we receive the light of the star together with the light of the day side of the planet, while during the eclipse only the light of the star remains.
The small loss is the brightness of the day side, and in the infrared most of it is the heat of the planet itself.
The brightness of the planet at many wavelengths is its **emission spectrum**.

In 2005 two teams published the first eclipses of hot Jupiters, both observed with the infrared space telescope Spitzer.
{cite:t}`Deming2005` observed HD 209458 b, the first planet that was seen in transit, while {cite:t}`Charbonneau2005` observed TrES-1 ({numref}`fig:w2-charbonneau-eclipse`).
The eclipse of TrES-1 is 0.066 percent deep at 4.5 µm and 0.225 percent at 8.0 µm, which corresponds to a temperature of about 1060 K if the planet shines like a black body.
However, one black body fits the two depths only roughly, which was an early hint that gases shape the light of the planet.

<!-- Fig. 1 and Fig. 2 (upper panels) of Charbonneau et al. 2005 -->
```{figure} ../figures/week2/charbonneau_2005_eclipse.avif
:name: fig:w2-charbonneau-eclipse
:width: 100%
:align: center

Brightness of the star TrES-1 and its planet around the predicted time of the eclipse, at 4.5 µm (left) and 8.0 µm (right). The vertical axis is relative brightness, and the horizontal axis is time in days. The black line is the best model: the light drops a little while the planet is hidden. At 4.5 µm the black line does not use the points between -0.05 and -0.03 days, and the grey line does. The dashed lines show the same depth at the predicted time. Note the different vertical axes. Reproduced from {cite:t}`Charbonneau2005`.
```

An emission spectrum also shows how the temperature changes with height.
At a wavelength that a gas absorbs, we cannot look deep, so the light that we receive comes from high in the atmosphere.
If it is colder there, the planet is fainter at this wavelength and the gas produces a dip, whereas the same gas produces a peak if it is hotter there ({numref}`fig:w2-dip-or-peak`).

```{figure} ../figures/week2/dip_or_peak.avif
:name: fig:w2-dip-or-peak
:width: 100%
:align: center

The band of water at 1.4 µm in the light of a hot giant planet. Top: the temperature falls with height, and water makes a dip. Bottom: the temperature rises with height, and water makes a peak. The dashed lines show a planet with the same temperature at all heights. Each panel has its own dashed line. Hubble found a dip, as in the top panel, for HD 209458 b {cite:p}`Line2016`. The brightness is calculated for two simple profiles. Course-original figure ({script}`week2/dip_or_peak`).
```

HD 209458 b was the first exoplanet that was suggested to have an inversion, but this claim relied on the brightness through a few broad colour filters.
Better data through the same filters then removed the need for an inversion.
This result was confirmed by a spectrum of the day side from the Hubble Space Telescope, in which water appears as a dip {cite:p}`Line2016`.
Together with data from Spitzer, this spectrum shows that the temperature falls with height between 1 and 0.001 bar.

### Next to the star: a direct image

If a planet is far enough from its star, we can block the light of the star and take a picture of the planet itself, which is called **direct imaging**.
Three giant planets around the star HR 8799 were found in this way, at distances of 24, 38 and 68 au as they appear on the sky ({numref}`fig:w2-marois-planets`) {cite:p}`Marois2008`.
All three travel through space together with the star, so they are not stars in the background.
Images over four years show that b and c move around it in the same direction, and images over two months are consistent with the same motion for d.

<!-- Fig. 1 (lower panel) of Marois et al. 2008; arrows from the positions in Table 1 -->
```{figure} ../figures/week2/marois_2008_planets.avif
:name: fig:w2-marois-planets
:width: 85%
:align: center

Three planets (b, c and d) around the star HR 8799 in the infrared. The light of the star is removed, and the coloured pattern in the centre is what remains of it. The white arrows are added: they show the direction in which each planet moved between the first and the last observation, which is uncertain for d, and their length has no meaning. Reproduced from {cite:t}`Marois2008`.
```

This method works mainly for young giant planets on wide orbits, because a young planet is still hot from its formation and therefore bright in the infrared.
Models of how planets cool turn the brightness and the age into a mass.
The planets of HR 8799 have about 7 to 10 Jupiter masses, if the star is about 60 million years old.
The NASA Exoplanet Archive lists about 6 to 9 for these three planets, and also a fourth planet that was found later and closer to the star {cite:p}`Christiansen2025`.
With little light of the star in the way, the spectra can be very good.
One example is VHS 1256 b, a body of less than 20 Jupiter masses that orbits two stars at about 150 au.
Its spectrum from the James Webb Space Telescope (JWST), measured from 1 to 20 µm, contains water, methane, carbon monoxide, carbon dioxide, sodium and potassium, and also the trace of clouds of silicate, the material of rock {cite:p}`Miles2023`.

The three views complement each other, because transits favour planets close to their star, whereas images favour planets far from it.

### A planet that never transits

Most planets do not pass in front of their star as seen from Earth, but their gases can still be found if a spectrograph separates single lines.
The planet moves quickly on its orbit, so its lines shift back and forth by the Doppler effect, while the lines of the star hardly move.
A search for such moving lines in the light of HD 179949 b, observed with the Very Large Telescope, added up the signal for every possible speed of the planet ({numref}`fig:w2-brogi-velocity`) {cite:p}`Brogi2014`.
The signal is strongest for carbon monoxide and water that move with a radial velocity of up to about 143 km/s.
Star and planet move around their common centre, so the ratio of their speeds gives the ratio of their masses.
With the known mass and motion of the star, the planet has a true mass of 0.98 Jupiter masses.

<!-- Fig. 4 of Brogi et al. 2014 -->
```{figure} ../figures/week2/brogi_2014_velocity.avif
:name: fig:w2-brogi-velocity
:width: 65%
:align: center

Search for the moving lines of carbon monoxide and water in HD 179949 b. The colour is the signal relative to the noise (S/N). "Cross-correlation" in the title means that a model spectrum is shifted to each speed and compared with the data. The vertical axis ($K_\mathrm{P}$) is the assumed largest radial velocity of the planet on its orbit, and the horizontal axis ($V_\mathrm{rest}$) is the shift that is left after this motion is removed. A real planet must appear near zero on the horizontal axis. The dashed line marks an orbit without radial velocity, and the negative half below it shows only what noise looks like. The bright spot at the top is the planet. Reproduced from {cite:t}`Brogi2014`.
```

## What can mislead us

Besides the gases, clouds on the planet, spots on the star and noise in the data also shape a spectrum.

### Clouds and haze hide the gases

**Clouds** are drops or crystals that condense from a gas, like water in the air of Earth.
**Haze** consists of fine particles that form when starlight breaks molecules and the fragments combine.
Both block starlight high in the atmosphere, but they do so in different ways ({numref}`fig:w2-clear-cloudy-hazy`).
A high cloud works like a false ground: we see only the gas above it, and the lower parts of the bands disappear.
Small haze particles block blue light more strongly than red light, so they produce a slope at short wavelengths.

```{figure} ../figures/week2/clear_cloudy_hazy.avif
:name: fig:w2-clear-cloudy-hazy
:width: 100%
:align: center

Transmission spectra of the same planet with a clear atmosphere, with a high cloud layer and with haze. Up means that the planet blocks more light. The sketches show which rays of starlight pass the edge of the planet at a short wavelength outside the bands. Simplified calculation for a planet like WASP-39 b with water and carbon dioxide. Course-original figure ({script}`week2/clear_cloudy_hazy`).
```

A well-known case is GJ 1214 b, a sub-Neptune as in {ref}`week 1 <week1>`, whose spectrum from 12 transits with Hubble is flat ({numref}`fig:w2-kreidberg-flat`) {cite:p}`Kreidberg2014`.
A flat spectrum can mean that the planet has no atmosphere, that a heavy gas has a small scale height, or that something blocks the view.
Here the data were precise enough to reveal even an atmosphere of pure water vapour or pure carbon dioxide without clouds, and neither agrees with them.
The planet cannot be a bare rock either, because its bulk density is only about 2.3 g/cm³ {cite:p}`Christiansen2025`.
The remaining explanation is a layer of clouds or haze high in the atmosphere.

<!-- Fig. 2b of Kreidberg et al. 2014 -->
```{figure} ../figures/week2/kreidberg_2014_flat.avif
:name: fig:w2-kreidberg-flat
:width: 90%
:align: center

Transmission spectrum of GJ 1214 b from Hubble (black points). The vertical axis is the transit depth relative to its mean, in parts per million. The coloured curves are cloud-free atmospheres of pure methane, water and carbon dioxide. The points follow none of them. Reproduced from {cite:t}`Kreidberg2014`.
```

### The spots of the star imitate a planet

The transit depth compares the light behind the planet with the light of the full star, and we usually assume that both have the same colour.
However, this is wrong if the star has spots.
Suppose the planet crosses a clean part of the star, while cool spots cover other parts ({numref}`fig:w2-star-spots`).
Then the planet blocks light that is brighter than the average of the star, and the transit looks too deep.
The effect is stronger at short wavelengths, where a cool spot is especially dark.
Hence, the spectrum is not flat, even if the planet has no air at all.

```{figure} ../figures/week2/star_spots.avif
:name: fig:w2-star-spots
:width: 100%
:align: center

Left: a planet crosses a clean part of a star that has cool spots. Right: the transit depth that we would measure for a planet without an atmosphere. The spots cover 11 percent of the star and are at 2700 K, and the rest of the star is at 3343 K, as in the model of {cite:t}`Moran2023` for the rocky planet GJ 486 b, which follows below. The pale strip is the path of the planet. The sketch is not to scale: the planet is too large, and the drawn spots cover less than 11 percent. Star and spots are treated as black bodies. A real spot also adds bands of water vapour. Course-original figure ({script}`week2/star_spots`).
```

In calculations for M dwarfs, the small and cool stars from week 1, many small spots can change the transit depth more than ten times as much as the expected atmosphere of a rocky planet {cite:p}`Rackham2018`.
Astronomers estimate the area of the spots from how much the brightness of the star varies.
For the same variation, small spots must cover much more of the star than a few giant spots, whose effect is smaller than the signal of the planet in these calculations.
The spots can also imitate molecules, because a spot on a small star is cool enough to contain water vapour.

Two transits of the rocky planet GJ 486 b, observed with JWST, show a spectrum that rises toward short wavelengths {cite:p}`Moran2023`.
Two very different models fit it equally well: an atmosphere rich in water, and a planet without air in front of a star with spots ({numref}`fig:w2-moran-water-or-star`).
The signal itself is not certain.
Judged by the typical distance between points and model, a flat line fits almost as well as the atmosphere rich in water.
However, a comparison of probabilities, which we explain at the end of this chapter, favours spots over a flat line by 16 to 1 up to 255 to 1, depending on how the raw data are processed.
Two eclipses in 2023 then offered another view {cite:p}`WeinerMansfield2024`.
The day side is at 865 K.
This is almost the highest temperature that a bare rock can reach at this distance from the star, whereas a thick atmosphere would carry heat to the night side and make the day side cooler.
Thinner or very dry atmospheres remain possible, whereas the data exclude pure water vapour of more than about 0.1 bar and pure carbon dioxide of more than about 0.0001 bar.
Because this star can also strip thin air over billions of years, the authors conclude that the planet is most likely a rock without air.
The spots of the star then shaped the signal of the transits.

<!-- Fig. 4 (left panel) of Moran et al. 2023 -->
```{figure} ../figures/week2/moran_2023_water_or_star.avif
:name: fig:w2-moran-water-or-star
:width: 65%
:align: center

Transmission spectrum of the rocky planet GJ 486 b with JWST (black points). The blue model is an atmosphere rich in water. The orange model is a planet without air and a star with spots. Both agree with the data equally well. The dark and light shading show where each model lies with a probability of 68 and 95 percent. The two models begin to separate below about 2.5 µm, and they differ more and more toward shorter wavelengths. The unit ppm means parts per million. Reproduced from {cite:t}`Moran2023`.
```

### Noise looks like a signal if we measure only once

The rocky planet GJ 1132 b was observed in two transits, only eight days apart ({numref}`fig:w2-may-two-visits`).
The way from the raw images to a spectrum is called the **reduction** of the data, and {cite:t}`May2023` did it in three independent ways.
The second transit agrees with a flat line, while the first one shows structure in two of the three reductions.
At 4.5 µm the two transits differ by about 100 parts per million, although the expected signal of an atmosphere is only about 20 parts per million.
The authors tested changes of the planet, the star and the instrument, and they consider random noise the most plausible reason.
Therefore, a small signal must be seen more than once before we interpret it.

<!-- Fig. 1 (lower panel) of May et al. 2023 -->
```{figure} ../figures/week2/may_2023_two_visits.avif
:name: fig:w2-may-two-visits
:width: 100%
:align: center

Transmission spectra of GJ 1132 b from two transits, observed with the same instrument and reduced in the same way. The points come from one of the three reductions (Eureka!). The yellow zones mark the wavelengths where the two differ most. The grey zone is a gap between the two detectors (NRS1 and NRS2). The unit ppm means parts per million. Reproduced from {cite:t}`May2023`.
```

## Retrieval from zero: from a spectrum to an atmosphere

How do we get from a spectrum to the amount of water?
We cannot calculate it backward, because many different atmospheres can produce nearly the same spectrum.
We can only calculate forward: we assume an atmosphere, compute its spectrum, and compare it with the data.
A **retrieval** repeats this for very many possible atmospheres, and assigns each one a weight that says how well it agrees with the data.
Early retrievals treated hot Jupiters, whose gas is mostly hydrogen, and the method was then extended to planets whose main gas is unknown {cite:p}`Benneke2012`.

### An example with two unknowns

We build the smallest possible case: a hot giant planet whose transmission spectrum has one band of water, with two unknowns, the amount of water and the height of a cloud.
Real retrievals have many more unknowns.
The transit measures the radius of the planet, but it does not tell us the pressure of the gas at this radius.
If the level of 1 bar were slightly higher, the full spectrum would shift up, so only the differences between the points count.
{numref}`fig:w2-three-models` shows data that we simulated with 0.1 percent of water, and three models.
Model A has 1 percent of water, but a high cloud hides most of the band, while model B has 0.01 percent and a cloud that lies much deeper.
Model C has as much water as A with a cloud between those of A and B, and its band is too large.
Models A and B look almost the same, and both fit the data.

```{figure} ../figures/week2/three_models.avif
:name: fig:w2-three-models
:width: 70%
:align: center

Simulated transit depths with error bars around one band of water, and three models. A and B fit the data equally well, although B has a hundred times less water than A. C does not fit. The data are simulated and belong to no real planet. Course-original figure ({script}`week2/three_models`).
```

Before we start, we must say which values are possible at all, and this choice is the **prior**: what we allow before we look at the data.
In our example, every amount of water between 0.001 and 10 percent and every cloud top between 0.00001 and 1 bar has the same chance, on a logarithmic scale.
The **posterior** is what remains probable after we use the data ({numref}`fig:w2-posterior-stripe`).
Here it is not a round spot around one best answer, but a long and narrow stripe: more water is possible if the cloud is higher.
With a known radius at 1 bar, the overall depth would show the height of the cloud, and the stripe would shrink to a small spot.

```{figure} ../figures/week2/posterior_stripe.avif
:name: fig:w2-posterior-stripe
:width: 75%
:align: center

Posterior of the example in {numref}`fig:w2-three-models`. The horizontal axis is the amount of water in the gas, and the vertical axis is the pressure at the top of the cloud, with high clouds at the top. Dark blue means probable. The further a shape at the side reaches from its base, the more probable is this value of the unknown alone. The circles are the three models. The stripe appears because the pressure at the measured radius is unknown. Course-original figure ({script}`week2/posterior_stripe`).
```

The shapes at the sides of the plot show each unknown alone, and there the amount of water stays open over a factor of more than a thousand.
This range begins where the prior begins: the data exclude very much water, but they give no lower limit.
Where a posterior ends at the same place as its prior, we see our own choice and not a measurement.
Taken together, however, water and cloud are tied to each other closely.

What can shorten such a stripe?
Better data can reject a single model: with error bars four times smaller, the data would be about 1,000 times more probable with B than with A, because much water makes the gas slightly heavier and the band of A a little smaller.
However, as much water as in A with a slightly lower cloud would fit again, and the data would still give no lower limit on the water.
Information of another kind is therefore required.
Gas molecules also scatter light, and blue light most of all.
This effect is called **Rayleigh scattering**.
In a hot giant planet most of the scattering comes from hydrogen, so its strength shows the pressure at the measured radius, which was the missing number.
In calculations without haze, the slope and strength of this signal can determine the amounts of the absorbing gases and of up to two gases without bands, if the data also contain at least one band of each absorbing gas {cite:p}`Benneke2012`.
Haze, however, adds its own slope at short wavelengths and can hide the signal.

### The real case: WASP-39 b

WASP-39 b has the mass of Saturn, but it orbits its star in about four days, and its large scale height makes it one of the best targets.
Its spectrum from Hubble contains three bands of water, at 0.95, 1.2 and 1.4 µm, of which the largest spans up to 2.4 scale heights {cite:p}`Wakeford2018`.

In 2022 JWST observed the same planet, and the first result was a strong band of carbon dioxide at 4.3 µm {cite:p}`JWSTTransitingExoplanetCommunityEarlyReleaseScienceTeam2023`.
A second study then covered the range from 0.5 to 5.5 µm in one piece ({numref}`fig:w2-rustamkulov-spectrum`) {cite:p}`Rustamkulov2023`.
Find sodium at the left edge, the repeated bands of water between 1 and 3 µm, and the tall peak of carbon dioxide, where carbon monoxide adds absorption on the right side.
The small bump near 4 µm, just before the peak, returns below.
The coloured areas belong to one model, which also contains methane, hydrogen sulfide and potassium, but the data do not detect these three.

<!-- Fig. 4 of Rustamkulov et al. 2023 -->
```{figure} ../figures/week2/rustamkulov_2023_spectrum.avif
:name: fig:w2-rustamkulov-spectrum
:width: 100%
:align: center

Transmission spectrum of WASP-39 b with JWST (black points) and the best model (grey line). The vertical axis is the transit depth in percent, so an absorbing gas makes a peak. The coloured areas show which gas causes which part of this model, and not which gases are detected. The clouds of the model hide the grey zone at the bottom. A few points lie inside it, where this model does not fit. Reproduced from {cite:t}`Rustamkulov2023`.
```

The bands also constrain how much of each gas is present.
In astronomy, all elements heavier than helium are called **heavy elements** or **metals**, and their amount relative to hydrogen, compared with the same ratio in the Sun, is the **metallicity**.
For the metallicity of WASP-39 b, the published values do not agree ({numref}`fig:w2-heavy-elements`).
A retrieval with data from Hubble, the Very Large Telescope and Spitzer found 151 times the value of the Sun, with an uncertainty of about 50 {cite:p}`Wakeford2018`.
The first models for the JWST data preferred about 10 times the value of the Sun, although their authors stated that they could not provide a reliable error bar {cite:p}`JWSTTransitingExoplanetCommunityEarlyReleaseScienceTeam2023`.
In the study of {cite:t}`Rustamkulov2023`, three sets of models preferred about 10, while a fourth one, which covers fewer cases and fits the data worse, preferred 100.
In the mid-infrared, {cite:t}`Powell2024` found 7.1 to 8.0 times the value of the Sun with models that include photochemistry, which is explained below, and 10 to 30 times with other models.
The published values range from less than the value of the Sun to 300 times this value {cite:p}`JWSTTransitingExoplanetCommunityEarlyReleaseScienceTeam2023,Ma2026`.

```{figure} ../figures/week2/heavy_elements.avif
:name: fig:w2-heavy-elements
:width: 100%
:align: center

Amounts of heavy elements in WASP-39 b relative to the Sun from four studies, on a logarithmic axis. The point with an error bar is a retrieval (151, with a 68 percent interval from 105 to 199), open circles are best models without an error bar (the one at 100 fits worse), and the two bars are ranges of best values, with photochemistry (filled) and without it (open). ERS (Early Release Science) is the name of the first programme of JWST for all astronomers, and VLT is the Very Large Telescope. Course-original figure ({script}`week2/heavy_elements`).
```

An independent test comes from the low density of the planet.
It allows at most about 55 times the value of the Sun (95 percent limit), and even less if a part of the heavy elements is hidden in a solid core at its centre {cite:p}`JWSTTransitingExoplanetCommunityEarlyReleaseScienceTeam2023`.
The value of 151 is hard to reconcile with this limit.
The values probably differ because the data improved and because the models were different.
An error bar contains the noise of the data, but it does not include the choice of the model.
The detection of water, in contrast, did not change.

## Which gases do we expect?

A retrieval can find only the gases that are on its list, and chemistry tells us which gases belong there.

### Chemistry in balance

In a hot and deep layer, molecules collide often and reactions are fast.
Every reaction then runs as often forward as backward, and the mixture no longer changes.
This is **chemical equilibrium**, or chemistry in balance.
The result depends on the temperature, the pressure and the mix of elements.

Carbon is the best example, because in an atmosphere of hydrogen a cool gas holds its carbon mostly as methane, while a hot gas holds it mostly as carbon monoxide.
At 1 bar the change happens near 1150 K ({numref}`fig:w2-balance`).
A planet with much methane should therefore be cool, whereas a hot planet should have very little.
The spectrum of WASP-39 b, however, probes the edge of the planet at only about 0.0001 to 0.002 bar.
At such low pressures the change happens at only about 650 to 750 K.
Models in three dimensions predict about 600 to 900 K there, instead of the 1100 K used above {cite:p}`Wakeford2018`.
In the cooler part of this range, a gas with the elements of the Sun should contain enough methane to be seen, but JWST found no clear sign of it {cite:p}`Rustamkulov2023`.
More heavy elements can explain this, because they make carbon monoxide and carbon dioxide more common compared with methane.
A hotter edge can explain it too.
Later spectra suggest 889 K on the morning side and 1068 K on the evening side, with errors of about 50 to 60 K {cite:p}`Espinoza2024`.
In our calculation, a gas in balance at these temperatures contains less methane than JWST could detect, even with the elements of the Sun.
The missing methane alone therefore does not prove that the planet has more heavy elements.
The strong band of carbon dioxide is the better sign of them {cite:p}`JWSTTransitingExoplanetCommunityEarlyReleaseScienceTeam2023`.

```{figure} ../figures/week2/balance.avif
:name: fig:w2-balance
:width: 100%
:align: center

Left: the part of methane and of carbon monoxide in a gas with the elements of the Sun, in chemical equilibrium at 1 bar. The vertical axis is logarithmic. Right: the three layers of an atmosphere. Reactions are in balance at the bottom, mixing dominates in the middle, and ultraviolet light dominates at the top. The right panel is schematic. Course-original figure ({script}`week2/balance`).
```

### Two ways to break the balance

Higher up, the gas is thinner and often cooler, and reactions become slow.
Two processes can then break the balance.
The first is mixing: gas moves up faster than it can react, so it carries the mixture of a deep layer to a high one.
The second is ultraviolet light from the star, which splits molecules, and the fragments form new ones.
This is **photochemistry**.

In calculations for the hot Jupiters HD 189733 b and HD 209458 b, carbon monoxide, water and nitrogen stay close to their balance, whereas mixing makes methane and ammonia more common than in balance {cite:p}`Moses2011`.
This happens mainly on the cooler planet HD 189733 b.
Higher up, starlight destroys methane and ammonia again.
A gas that is out of balance therefore tells us about mixing and starlight.
{ref}`Week 8 <week8>` asks whether it can even indicate life.

### Which gas causes the bump?

The bump in the spectrum of WASP-39 b lies near 4.05 µm, and none of the gases that were first expected in balance explains it.
{cite:t}`Rustamkulov2023` tested several candidates and named **sulfur dioxide** as the most promising one.
In balance this gas should be rare.
However, starlight can produce much more of it from water and hydrogen sulfide {cite:p}`Powell2024`.
A second instrument of JWST then showed two other bands that agree with this gas, at 7.7 and 8.5 µm {cite:p}`Powell2024`.
Sulfur dioxide is the usual interpretation today.
It would be a direct trace of photochemistry on an exoplanet.

{cite:t}`Ma2026` propose a rival explanation, silicon monoxide.
In their model this gas causes most of the bump, and clouds of silicate explain the absorption at 7.7 and 8.5 µm, so no photochemistry is required.
The authors describe the gases as consistent with chemistry in balance.
However, they adjusted the amounts to fit the data, and in their own calculation most of the silicon monoxide disappears when clouds of silicate form.
They do not exclude sulfur dioxide or claim that their solution is unique.
In {numref}`fig:w2-one-bump` the bump consists of only a few points, but data with higher resolution also show it {cite:p}`Rustamkulov2023`, so noise is an unlikely cause.

```{figure} ../figures/week2/one_bump.avif
:name: fig:w2-one-bump
:width: 75%
:align: center

The bump near 4.05 µm in the spectrum of WASP-39 b. The points are the JWST data of {cite:t}`Rustamkulov2023`. The curves without an extra gas and with sulfur dioxide are the models of {cite:t}`Thorngren2026`, and the curve with silicon monoxide is the model of {cite:t}`Ma2026`. That model was fitted to the data of several instruments with small shifts between them, so the figure cannot show which gas fits better. All values are read from the figures of the last two papers. The points lie about 0.024 percent lower than in {numref}`fig:w2-rustamkulov-spectrum`, as in the figure of {cite:t}`Thorngren2026`. Course-original figure ({script}`week2/one_bump`).
```

### When is a molecule detected?

A telescope measures a spectrum, so a molecule is always inferred.
We compare two models, one with the molecule and one without it.
For each model we average the agreement with the data over all values that the prior allows.
The ratio of the two averages is the **Bayes factor**.
A value of 10 means odds of 10 to 1: the data are ten times more probable with one model than with the other.

Many papers translate this number into **sigma**, which says how rarely noise alone would produce such a signal, counted in standard deviations (3 sigma means 0.27 percent).
However, {cite:t}`Thorngren2026` showed that the usual translation is wrong and makes results look too strong, with the sulfur dioxide of WASP-39 b as their example ({numref}`fig:w2-evidence-scale`).
The translation reverses a formula that only limits how large the Bayes factor for a given sigma can be.
The study that first named the gas reported 2.7 sigma, which is also a converted value and corresponds to odds of only about 9 to 1 {cite:p}`Rustamkulov2023`.
With their own model, {cite:t}`Thorngren2026` prefer the model with sulfur dioxide by odds of 221 to 1, which the usual conversion turns into about 3.7 sigma, above the common limit of 3 sigma.
The two analyses use different parts of the spectrum and different methods.
We cannot separate these causes here, but the difference shows how strongly the odds depend on the analysis.
Odds of 221 to 1 leave a probability of about 0.0045 for the model without the gas, but such a probability has no exact equivalent in sigma.
Another prior for the amount of sulfur dioxide could also change the odds substantially.
Moreover, the probability of 0.0045 holds only if exactly these two models are possible and both had the same chance at the start.
Silicon monoxide was not one of them.
The authors conclude that these data alone cannot clearly establish more than 3 sigma.
Still, they strongly favour sulfur dioxide, and later observations support it more firmly.

```{figure} ../figures/week2/evidence_scale.avif
:name: fig:w2-evidence-scale
:width: 100%
:align: center

One result, expressed in two ways. The horizontal axis gives the odds between the model with and the model without sulfur dioxide for WASP-39 b, on a logarithmic scale. The diamond marks 221 to 1. Top: the usual conversion, which overstates the evidence, puts it above 3 sigma. Bottom: the probability of the model without sulfur dioxide, if one of the two models is right. Numbers from {cite:t}`Thorngren2026`. Course-original figure ({script}`week2/evidence_scale`).
```

There is no agreed rule for when a molecule counts as detected.
Until there is one, three questions help with each claim.
Which models were compared?
Which other gases, and which properties of the star, were tested?
Has the signal been seen more than once, and with more than one instrument?

## How sure are we?

{numref}`tab:w2-evidence` sorts four claims of this week.

```{table} Four claims of this week with their evidence.
:name: tab:w2-evidence

| Claim | What was measured | What was assumed | How sure |
|---|---|---|---|
| The atmosphere of WASP-39 b contains water and carbon dioxide {cite:p}`Wakeford2018,JWSTTransitingExoplanetCommunityEarlyReleaseScienceTeam2023,Rustamkulov2023,Ma2026`. | The transit depth against wavelength, with Hubble (water at 0.95, 1.2 and 1.4 µm) and with JWST (a strong band at 4.3 µm). | The absorption data of the gases are correct, and the star does not make these bands. | **High.** The bands are strong, two telescopes see water, and studies that disagree about other gases still find both. |
| WASP-39 b has more heavy elements relative to hydrogen than the Sun {cite:p}`Wakeford2018,JWSTTransitingExoplanetCommunityEarlyReleaseScienceTeam2023,Ma2026`. | The size and the shape of the bands of water and, with JWST, of carbon dioxide. | One mean profile describes the full edge of the planet, clouds are simple, and in many models the gases are in balance. | **Medium.** Many studies find more than the Sun, but the published values range from less than the value of the Sun to 300 times this value. The error bar of one study does not include the choice of the model. |
| The bump near 4.05 µm in WASP-39 b is sulfur dioxide that starlight makes {cite:p}`Rustamkulov2023,Powell2024,Thorngren2026,Ma2026`. | A small extra absorption near 4.05 µm, and features between 7 and 9 µm with a second instrument. | The list of possible gases is complete, and the model without sulfur dioxide is a fair comparison. | **Medium to high.** Two instruments support it. One study explains the same data with silicon monoxide and silicate clouds, and another shows that sigma values converted from Bayes factors overstate the evidence. The study that first named the gas found odds of only about 9 to 1 (2.7 sigma after conversion), but later data support the gas more firmly. |
| The rocky planet GJ 486 b has an atmosphere rich in water {cite:p}`Moran2023,Rackham2018,WeinerMansfield2024`. | A spectrum from two transits that differs from a flat line by 2.2 to 3.3 sigma (converted Bayes factors, so probably too high). | The light behind the planet is the same as the mean light of the star. | **Low.** A star with spots explains the transits equally well, and the hot day side excludes pure water vapour of more than about 0.1 bar. |
```

## Where beginners get lost

- **Peak or dip?** In a transmission spectrum the vertical axis is usually the transit depth, so an absorbing gas produces a peak. In the light of the planet itself, the same gas produces a dip if the temperature falls with height. Therefore, check first what "up" means in a figure.
- **A large planet alone does not make a large signal.** The signal grows with the radius of the planet times the scale height, divided by the square of the radius of the star, and an atmosphere made mainly of a heavy gas such as carbon dioxide has a small scale height. A flat spectrum can therefore mean clouds, a heavy gas, or no atmosphere.
- **A posterior is not a direct measurement.** It is correct only for the chosen model, the chosen prior and the listed gases. If the right gas or the spots of the star are missing in the model, the result can be narrow and wrong.
- **A value of 3 sigma does not mean that the molecule is there with a probability of 99.7 percent.** In a classic test it says how rare such data would be without the signal. In many retrieval papers it is only a converted Bayes factor, and this conversion makes the claim look too strong {cite:p}`Thorngren2026`.

## Open questions

- **When is a molecule detected?** There is no agreed rule for the strength of the evidence, for the list of other gases that must be tested, or for the number of repeated observations. Start with {cite:t}`Thorngren2026`, {cite:t}`Ma2026` and {cite:t}`May2023`.
- **Can we remove the signal of star spots well enough to see the thin atmosphere of a rocky planet around a small star?** Start with {cite:t}`Rackham2018` and {cite:t}`Moran2023`.
- **What are clouds and haze on exoplanets made of, where do they form, and how much do they change the gas amounts that we retrieve?** Start with {cite:t}`Kreidberg2014` and {cite:t}`Miles2023`.

```{admonition} Links to the other weeks
:class: seealso
- {ref}`Week 1 <week1>` explains the transit, the transit depth, the spots of a star, M dwarfs and the radial velocity.
- {ref}`Week 3 <week3>` uses the ratio of carbon to oxygen from such spectra as a possible trace of the birth place of a planet.
- {ref}`Week 4 <week4>` needs the scale height for the upper end of an atmosphere, and transits in lines of hydrogen and helium show gas that escapes.
- {ref}`Week 5 <week5>` builds the greenhouse effect on the temperature profile and on the absorption of infrared light. It also explains which gases come out of magma.
- {ref}`Week 6 <week6>` applies transmission spectra, star spots and the comparison of models to L 98-59 b, a rocky planet that may have volcanoes.
- {ref}`Week 7 <week7>` uses eclipses and emission spectra for rocky planets, and clouds and haze for gaseous ones. GJ 1214 b returns there with new data. WASP-39 b returns too, with an explanation of why its morning and evening edges differ.
- {ref}`Week 8 <week8>` returns to the prior, the posterior and the question of when a molecule is detected, with the planet K2-18 b.
```

## References

```{bibliography}
:filter: docname in docnames
```

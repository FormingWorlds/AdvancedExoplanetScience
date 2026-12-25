---
myst:
  html_meta:
    description: "How spectra from transits, eclipses and direct images show the gases of an exoplanet atmosphere, and what a retrieval can and cannot tell."
---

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

{ref}`Week 1 <week1>` showed how we find a planet and how we measure its size and its mass, but these numbers say little about the air of the planet.
What we know about the atmospheres of exoplanets comes from light, which we split into its wavelengths to measure the brightness at each one.
The result is a **spectrum**.

## What an atmosphere is and how it absorbs light

An **atmosphere** is a layer of gas that the gravity of a planet holds.
It has no sharp upper edge, because the gas becomes thinner with height until it ends in empty space.

### The scale height: how fast the pressure falls

The pressure at each level carries the weight of all the gas above it, and therefore falls with height.
The **scale height** is the height over which it falls by a factor of about 2.7.
It is about 8 km on Earth, about 24 km on Jupiter and about 900 km on WASP-39 b ({numref}`fig:w2-pressure-height`).
WASP-39 b is a hot giant planet with 0.28 Jupiter masses and 1.27 Jupiter radii {cite:p}`Wakeford2018`, and the main example of this chapter.

```{figure} ../figures/week2/pressure_height.avif
:name: fig:w2-pressure-height
:alt: Two line plots of height against pressure in which the pressure falls with height for three planets, within 80 km on Earth, more slowly on Jupiter, and only over thousands of kilometres on WASP-39 b.
:width: 100%
:align: center

Height against pressure for Earth, Jupiter and WASP-39 b, starting at 1 bar. The two panels show the same planets with a different height axis. The thick bars mark one scale height. Calculated with Eq. {eq}`eq:w2-scale-height` for a constant temperature of 288 K, 165 K and 1100 K and a mean particle mass of 29, 2.2 and 2.3 hydrogen atoms. Course-original figure ({script}`week2/pressure_height`).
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
However, between about 20 and 50 km the temperature rises again ({numref}`fig:w2-temperature-height`), because ozone absorbs the ultraviolet light of the Sun there and heats the air.
A region in which the temperature rises with height is called a **thermal inversion**.
A giant planet close to its star can have an inversion too, if a gas or fine particles high in its atmosphere absorb much starlight.
Without such an absorber the temperature usually falls.

```{figure} ../figures/week2/temperature_height.avif
:name: fig:w2-temperature-height
:alt: Two line plots, left the temperature of Earth that falls, rises again between 20 and 50 km and then falls, right a hot giant planet with and without a rise at the top.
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
:alt: Four stacked plots of absorption strength against wavelength, in which water absorbs over almost the whole range, carbon dioxide has its tallest peak at 4.3 micrometres, methane peaks near 3.3 and 8, and carbon monoxide has three clear and narrow bands.
:width: 100%
:align: center

Absorption strength of one molecule of four gases against wavelength, at 900 K and 0.01 bar, on logarithmic axes. Each curve is the mean over narrow intervals of wavelength, so single lines are not visible. Values below 10⁻²⁶ cm² are drawn at the lower edge. The dashed line marks 4.3 µm. Data of the software petitRADTRANS {cite:p}`Molliere2019`. Course-original figure ({script}`week2/gas_fingerprints`).
```

### Why a planet looks larger in one colour

During a transit (week 1), a small part of the starlight passes through the thin ring of atmosphere around the planet.
At a wavelength that the gas does not absorb, the ring is transparent, and we see only the shadow of the planet itself.
At a wavelength that the gas absorbs strongly, the ring is opaque up to a greater height, so the planet blocks a little more light and the transit is a little deeper ({numref}`fig:w2-ring-two-colours`).
The transit depth measured at many wavelengths is the **transmission spectrum**.

```{figure} ../figures/week2/ring_two_colours.avif
:name: fig:w2-ring-two-colours
:alt: Sketch of a planet in front of its star with a transparent and an opaque ring, the deeper light curve for the opaque ring, and a spectrum with one peak at that wavelength.
:width: 100%
:align: center

The same planet in front of its star at two wavelengths. At wavelength A the ring of atmosphere is transparent. At wavelength B it is opaque, and the transit is deeper (the dashed line repeats the depth at A). Right: the transit depth against wavelength is the transmission spectrum. The ring is drawn far too thick. Course-original figure ({script}`week2/ring_two_colours`).
```

{cite:t}`Seager2000` predicted this effect.
The change of the transit depth is approximately {cite:p}`Brown2001`

```{math}
:label: eq:w2-signal
\Delta \delta \approx \frac{2\, R_{\mathrm{p}}\, n\, H}{R_{\star}^{2}}
```

Here $R_{\mathrm{p}}$ is the radius of the planet, $R_\star$ is the radius of the star, and $H$ is the scale height.
The number $n$ counts the scale heights between the height up to which the ring is opaque at weak absorption and the height up to which it is opaque at strong absorption.
The equation is the area of the ring between these two heights, $2\pi R_{\mathrm{p}}\, n H$, divided by the area of the star, $\pi R_\star^2$.
Because the gas thins out exponentially, $n$ is about the natural logarithm of the ratio of the absorption strengths, where we count all gases together.
If the mixture absorbs 10,000 times more strongly in the band than beside it, $n$ is about 9.

```{admonition} Example in numbers
:class: note
WASP-39 b orbits a star of about 0.9 solar radii {cite:p}`Christiansen2025`, and its transit depth is 2.1 percent.
The planet has 1.27 Jupiter radii, and one Jupiter radius is 0.103 solar radii.
One scale height ($n = 1$) then changes the depth by about 425 parts per million, or 0.0425 percent.
Earth in front of the Sun gives 0.2 parts per million for one scale height.
Earth in front of a small star with 0.12 solar radii gives 15 parts per million.
```

Hot giant planets were studied first, because they are large and their light, hot gas has a large scale height.
Rocky planets can be studied in this way only around small stars, and even there the signal is close to the limit of our instruments.
We therefore cannot see yet whether a planet like Earth, around a star like the Sun, has air like ours.

## Three views of a planet

A planet can stand in front of its star, behind it, or next to it ({numref}`fig:w2-three-views`).

```{figure} ../figures/week2/three_views.avif
:name: fig:w2-three-views
:alt: Sketch of an orbit around a star with the planet in front, behind and beside it, and three boxes that show a deep dip, a shallow dip and an image of the planet.
:width: 100%
:align: center

Three positions of a planet on its orbit, seen from above, and what we measure at each one. The coloured arcs mark the part of the planet that sends the signal to us: the edge (1), the day side (2), and the side that faces us (3). The light half of each planet is its day side. Not to scale. Course-original figure ({script}`week2/three_views`).
```

### In front of the star: the edge of the atmosphere

During a transit the dark night side of the planet faces us.
The signal comes from the starlight that passes through the edge of the atmosphere, which is the border between day and night.
The transmission spectrum shows which gases are present at this border.
It tells us less about the temperature, which changes the signal mainly through the scale height.

### Behind the star: the light of the day side

Half an orbit later the planet goes behind its star, which is called an **eclipse** or secondary eclipse.
Just before that, we receive the light of the star and of the day side of the planet, while during the eclipse only the star remains.
The small loss is the brightness of the day side, and in the infrared most of it is the heat of the planet itself.
The brightness of the planet at many wavelengths is its **emission spectrum**.

In 2005 two studies reported the first eclipses of hot Jupiters, both observed with the infrared space telescope Spitzer: HD 209458 b {cite:p}`Deming2005` and TrES-1 ({numref}`fig:w2-charbonneau-eclipse`) {cite:p}`Charbonneau2005`.
The eclipse of TrES-1 is 0.066 percent deep at 4.5 µm and 0.225 percent at 8.0 µm, which corresponds to a temperature of about 1060 K if the planet shines like a black body.
However, one black body fits the two depths only roughly, as we expect if gases change the brightness at some wavelengths.

<!-- Fig. 1 and Fig. 2 (upper panels) of Charbonneau et al. 2005 -->
```{figure} ../figures/week2/charbonneau_2005_eclipse.avif
:name: fig:w2-charbonneau-eclipse
:alt: Two plots of brightness against time in which scattered points follow a line that drops slightly in the middle for about 0.1 days and then returns to its first level.
:width: 100%
:align: center

Brightness of the star TrES-1 and its planet around the predicted time of the eclipse, at 4.5 µm (left) and 8.0 µm (right). The vertical axes differ. The black line is the best model. At 4.5 µm it leaves out the points between -0.05 and -0.03 days, while the grey line includes them. The dashed lines show the same depth at the predicted time. Reproduced from {cite:t}`Charbonneau2005`.
```

An emission spectrum also shows how the temperature changes with height.
At a wavelength that a gas absorbs, we cannot look deep, so the light that we receive comes from high in the atmosphere.
If it is colder there, the planet is fainter at this wavelength and the gas produces a dip, whereas the same gas produces a peak if it is hotter there ({numref}`fig:w2-dip-or-peak`).

```{figure} ../figures/week2/dip_or_peak.avif
:name: fig:w2-dip-or-peak
:alt: Two rows of plots in which a temperature that falls with height goes with a dip in the spectrum near 1.4 micrometres, and a rising temperature goes with a peak there.
:width: 100%
:align: center

The band of water at 1.4 µm in the light of a hot giant planet, calculated for two simple profiles. Top: the temperature falls with height, and water makes a dip. Bottom: the temperature rises with height, and water makes a peak. The dashed lines show a planet with the same temperature at all heights. Course-original figure ({script}`week2/dip_or_peak`).
```

HD 209458 b was the first exoplanet with a suggested inversion, based on its brightness through a few broad colour filters.
Better data through the same filters then required no inversion, and a spectrum of the day side from the Hubble Space Telescope showed water as a dip, so its temperature falls with height {cite:p}`Line2016`.

### Next to the star: a direct image

If a planet is far enough from its star, we can block the light of the star and take a picture of the planet itself.
This is called **direct imaging**.
Three giant planets around the star HR 8799 were found in this way, at distances of 24, 38 and 68 au as they appear on the sky ({numref}`fig:w2-marois-planets`) {cite:p}`Marois2008`.

<!-- Fig. 1 (lower panel) of Marois et al. 2008; arrows from the positions in Table 1 -->
```{figure} ../figures/week2/marois_2008_planets.avif
:name: fig:w2-marois-planets
:alt: Infrared image with a colourful pattern of remaining starlight in the centre and three small red dots labelled b, c and d around it, each with a white arrow.
:width: 85%
:align: center

Three planets (b, c and d) around the star HR 8799 in the infrared. The light of the star is removed, and the coloured pattern in the centre is what remains of it. The colours are not real: they combine images through three infrared filters. The bar shows 0.5 arcseconds on the sky, with north and east marked. The white arrows are added: they show only the direction in which each planet moved between the first and the last observation, which is uncertain for d. Reproduced from {cite:t}`Marois2008`.
```

This method works mainly for young giant planets on wide orbits, because a young planet is still hot from its formation and therefore bright in the infrared.
Models of how planets cool turn the brightness and the age into a mass, which is about 7 to 10 Jupiter masses for these three planets if the star is about 60 million years old {cite:p}`Marois2008`.
The NASA Exoplanet Archive lists about 6 to 9 Jupiter masses for them, and it also lists a fourth planet closer to the star {cite:p}`Christiansen2025`.
Because little light of the star is in the way, the spectra can be very good.
One example is VHS 1256 b, a companion of less than 20 Jupiter masses that orbits a pair of small stars.
Its spectrum from the James Webb Space Telescope (JWST) contains water, methane, carbon monoxide and carbon dioxide, and also the trace of clouds of silicate, the material of rock {cite:p}`Miles2023`.

The three views complement each other, because transits favour planets close to their star, whereas images favour planets far from it.
One planet is rarely seen in all three ways.

### A planet that never transits

Most planets do not pass in front of their star as seen from Earth.
If such a planet is hot and orbits close to a bright star, a spectrograph that separates single lines can still find its gases.
The planet moves quickly on its orbit, so its lines shift back and forth by the Doppler effect, while the lines of the star hardly move.
In the light of HD 179949 b, observed with the Very Large Telescope, such moving lines of carbon monoxide and water show that the planet reaches a radial velocity of about 143 km/s ({numref}`fig:w2-brogi-velocity`) {cite:p}`Brogi2014`.
Star and planet move around their common centre of mass, so the ratio of their speeds gives the ratio of their masses.
The tilt of the orbit reduces both measured speeds by the same factor, so it does not change this ratio.
With the known mass of the star, the planet has a true mass of 0.98 Jupiter masses.

<!-- Fig. 4 of Brogi et al. 2014 -->
```{figure} ../figures/week2/brogi_2014_velocity.avif
:name: fig:w2-brogi-velocity
:alt: Colour map of dark red diagonal stripes with one bright white spot near the top, close to zero on the horizontal axis and near 140 kilometres per second on the vertical axis.
:width: 65%
:align: center

Search for the moving lines of carbon monoxide and water in HD 179949 b. Colour: how well the data agree with a model spectrum that is shifted by each assumed speed (cross-correlation), relative to the noise (S/N). Vertical axis ($K_\mathrm{P}$): the assumed largest radial velocity of the planet. Horizontal axis ($V_\mathrm{rest}$): the shift left after this motion is removed, near zero for a real planet. The bright spot is the planet, and the dashed line marks a planet without motion. Reproduced from {cite:t}`Brogi2014`.
```

## What can mislead us

Clouds on the planet, spots on the star and noise in the data also shape a spectrum.

### Clouds and haze hide the gases

**Clouds** are drops or crystals that condense from a gas at the heights where the air is cold enough.
**Haze** consists of fine particles that form higher up, where starlight breaks molecules and the fragments combine.
Both block starlight high in the atmosphere ({numref}`fig:w2-clear-cloudy-hazy`).
A high cloud works like a false ground: we see only the gas above it, and the lower parts of the bands disappear.
Small haze particles block blue light more strongly than red light, so they produce a slope at short wavelengths.

```{figure} ../figures/week2/clear_cloudy_hazy.avif
:name: fig:w2-clear-cloudy-hazy
:alt: Sketches of three atmospheres and their spectra, in which a high cloud cuts off the lower parts of the bands and haze raises the spectrum strongly toward short wavelengths.
:width: 100%
:align: center

Transmission spectra of the same planet with a clear atmosphere, with a high cloud layer and with haze. Up means that the planet blocks more light. The sketches show which rays of starlight pass the edge of the planet at a short wavelength outside the bands. Simplified calculation for a planet like WASP-39 b with water and carbon dioxide. Course-original figure ({script}`week2/clear_cloudy_hazy`).
```

A well-known case is GJ 1214 b, a sub-Neptune ({ref}`week 1 <week1>`) whose spectrum from 12 transits with Hubble is flat ({numref}`fig:w2-kreidberg-flat`) {cite:p}`Kreidberg2014`.
A flat spectrum can mean that the planet has no atmosphere, that a heavy gas has a small scale height, or that something blocks the view.
Here the data were precise enough to reveal even an atmosphere of pure water vapour or pure carbon dioxide without clouds, and neither agrees with them.
The planet cannot be a bare rock either, because its bulk density is only about 2.3 g/cm³ {cite:p}`Christiansen2025`.
The remaining explanation is a layer of clouds or haze high in the atmosphere.

<!-- Fig. 2b of Kreidberg et al. 2014 -->
```{figure} ../figures/week2/kreidberg_2014_flat.avif
:name: fig:w2-kreidberg-flat
:alt: Plot of relative transit depth against wavelength in which black data points scatter around zero, while the curves for pure methane and water swing far above and below them and the one for carbon dioxide less far.
:width: 90%
:align: center

Transmission spectrum of GJ 1214 b from Hubble (black points). The vertical axis is the transit depth relative to its mean, in parts per million. The coloured curves are cloud-free atmospheres of pure methane, water and carbon dioxide. The points follow none of them. Reproduced from {cite:t}`Kreidberg2014`.
```

### The spots of the star imitate an atmosphere

The transit depth compares the light behind the planet with the light of the full star, and we usually assume that both have the same colour.
Spots break this assumption.
Suppose the planet crosses a clean part of the star, while cool spots cover other parts ({numref}`fig:w2-star-spots`).
Then the planet blocks light that is brighter than the average of the star, and the transit looks too deep.
The effect is stronger at short wavelengths, where a cool spot is especially dark, so the spectrum is not flat even if the planet has no air at all.

```{figure} ../figures/week2/star_spots.avif
:name: fig:w2-star-spots
:alt: Sketch of a star with three dark spots beside the path of a small planet, and a curve of the transit depth that rises steeply toward short wavelengths above a flat dashed line.
:width: 100%
:align: center

Left: a planet crosses a clean part of a star with cool spots, and the pale strip is its path. Not to scale. Right: the transit depth for a planet without an atmosphere, if star and spots shine like black bodies. The spots cover 11 percent of the star and are at 2700 K, and the rest is at 3343 K, as in the model of {cite:t}`Moran2023` for GJ 486 b. Course-original figure ({script}`week2/star_spots`).
```

In calculations for M dwarfs, the small and cool stars from week 1, many small spots can change the transit depth more than ten times as much as the expected atmosphere of a rocky planet {cite:p}`Rackham2018`.
In the same calculations, the effect of a few giant spots is smaller than the signal of the planet, because giant spots cover less of the star for the same change of its brightness.
Many small spots are spread over the whole star, so the brightness hardly changes when the star rotates, although the spots cover a large area.
The spots can also imitate molecules, because a spot on a small star is cool enough to contain water vapour.

Two transits of the rocky planet GJ 486 b, observed with JWST, show a spectrum that rises toward short wavelengths {cite:p}`Moran2023`.
Two very different models fit it equally well: an atmosphere rich in water, and a planet without air in front of a star with spots ({numref}`fig:w2-moran-water-or-star`).
Judged by the typical distance between points and model, even a flat line fits almost as well.
The data are nevertheless 16 to 255 times more probable with spots than with a flat line, depending on how the raw data are processed.
Two eclipses in 2023 then tested the two models, and they showed that the day side is at 865 K {cite:p}`WeinerMansfield2024`.
This is almost the highest temperature that a bare rock can reach at this distance from the star, whereas a thick atmosphere would carry heat to the night side and make the day side cooler.
The light of the day side also lacks the bands of water that an atmosphere rich in water would show.
Thin or very dry atmospheres remain possible, whereas the data exclude pure water vapour of more than about 0.1 bar and pure carbon dioxide of more than about 0.0001 bar.
Because the planet may also have lost thin air to space over more than six billion years, the authors conclude that the planet is most likely a rock without air.
The eclipses therefore suggest that the spots of the star shaped the signal of the transits.

<!-- Fig. 4 (left panel) of Moran et al. 2023 -->
```{figure} ../figures/week2/moran_2023_water_or_star.avif
:name: fig:w2-moran-water-or-star
:alt: Plot of transit depth against wavelength with scattered black points between about 2.8 and 5.2 micrometres and two model curves that overlap there, while the orange one rises far above the blue one at short wavelengths.
:width: 65%
:align: center

Transmission spectrum of the rocky planet GJ 486 b with JWST (black points). Blue: an atmosphere rich in water. Orange: a planet without air and a star with spots. The shading contains 68 (dark) and 95 percent (light) of the probability of each model. Below about 2.5 µm, where there are no data, the models separate more and more. ppm: parts per million. Reproduced from {cite:t}`Moran2023`.
```

### Noise looks like a signal if we measure only once

The rocky planet GJ 1132 b was observed in two transits, only eight days apart ({numref}`fig:w2-may-two-visits`).
The way from the raw images to a spectrum is called the **reduction** of the data, and {cite:t}`May2023` did it in three independent ways.
The second transit agrees with a flat line, while the first one shows structure in two of the three reductions.
At 4.5 µm the two transits differ by about 100 parts per million, although the expected signal of an atmosphere is only about 20 parts per million.
The authors tested the planet, the star and the instrument as causes, and they considered random noise the most plausible reason.
Two more transits then pointed to the star, which probably had more cool spots during the first transit {cite:p}`Bennett2025`.
All four transits together allow a thin atmosphere of steam, but without the first one the spectrum is flat.
Therefore, a small signal must be seen more than once before we interpret it.

<!-- Fig. 1 (lower panel) of May et al. 2023 -->
```{figure} ../figures/week2/may_2023_two_visits.avif
:name: fig:w2-may-two-visits
:alt: Plot of transit depth against wavelength with two sets of points, orange for the first transit and purple for the second, which mostly overlap but differ in two yellow zones near 3.3 and 4.5 micrometres.
:width: 100%
:align: center

Transmission spectra of GJ 1132 b from two transits, observed with the same instrument, from one of the three reductions (Eureka!). The yellow zones mark the wavelengths where the two differ most. The grey zone is a gap between the two detectors (NRS1 and NRS2). The unit ppm means parts per million. Reproduced from {cite:t}`May2023`.
```

## Retrieval from zero: from a spectrum to an atmosphere

How do we get from a spectrum to the amount of water?
We cannot calculate it backward, because many different atmospheres can produce nearly the same spectrum.
We can only calculate forward: we assume an atmosphere, compute its spectrum, and compare it with the data.
A **retrieval** repeats this for very many possible atmospheres, and assigns each one a weight that says how well it agrees with the data.

### An example with two unknowns

We build the smallest possible case: a hot giant planet whose transmission spectrum has one strong band of water, with only two unknowns, the amount of water and the height of a cloud.
The transit measures the radius of the planet, but not the pressure of the gas at this radius.
A model may place any pressure at this radius, which moves its full spectrum up or down, so only the differences between the points count.
{numref}`fig:w2-three-models` shows data that we simulated with 0.1 percent of water, and three models.
Model A has 1 percent of water, but a high cloud hides most of the band, while model B has 0.01 percent and a cloud that lies much deeper.
Both fit the data.
Model C has as much water as A with a cloud between those of A and B, and its band is too large.

```{figure} ../figures/week2/three_models.avif
:name: fig:w2-three-models
:alt: Plot of transit depth with one broad peak near 1.4 micrometres and a low one near 1.15, where curves A and B lie almost on top of each other and curve C rises higher and falls lower.
:width: 70%
:align: center

Simulated transit depths with error bars around one band of water, and three models. B has a hundred times less water than A. The data are simulated and belong to no real planet. Course-original figure ({script}`week2/three_models`).
```

Before a retrieval starts, we must say which values are possible at all.
We also say how probable each value is, and this choice, made before we look at the data, is the **prior**.
In our example, every amount of water between 0.001 and 10 percent and every cloud top between 0.00001 and 1 bar has the same chance, on a logarithmic scale.
The **posterior** is what remains probable after we use the data ({numref}`fig:w2-posterior-stripe`).
Here it is not a round spot around one best answer, but a long and narrow stripe: more water is possible if the cloud is higher.
If the pressure at the measured radius were known, the overall depth would show the height of the cloud, and the stripe would shrink to a small spot.

```{figure} ../figures/week2/posterior_stripe.avif
:name: fig:w2-posterior-stripe
:alt: Map with a narrow dark stripe that runs from little water and a low cloud to much water and a high cloud, with circles A and B on it and C beside it.
:width: 75%
:align: center

Posterior of the example in {numref}`fig:w2-three-models`. The horizontal axis is the amount of water in the gas, and the vertical axis is the pressure at the top of the cloud, with high clouds at the top. Dark blue means probable. The shapes at the sides show the probability of each unknown alone. The circles are the three models. Course-original figure ({script}`week2/posterior_stripe`).
```

The shapes at the sides of the plot show each unknown alone, and there the amount of water stays open over a factor of more than a thousand.
This range begins where the prior begins: the data exclude very much water, but they give no lower limit.
Where a posterior ends at the same place as its prior, we see our own choice and not a measurement.

What can shorten such a stripe?
Better data of the same band can reject a single model such as A, because its water makes the gas heavier and the band slightly smaller.
However, a model with as much water and a slightly lower cloud would fit again, and there would still be no lower limit on the water.
Information of another kind is therefore required, such as the starlight that gas molecules scatter, blue light most of all (**Rayleigh scattering**).
In a hot giant planet most of the scattering comes from hydrogen, the main gas.
Its strength therefore shows how much gas lies at the measured radius, which gives the missing pressure.
In calculations without haze, this signal can therefore determine the amounts of the absorbing gases, if the data also contain at least one band of each of them {cite:p}`Benneke2012`.
Haze, however, adds its own slope at short wavelengths and can hide the signal.
In a real atmosphere, colliding hydrogen molecules also absorb infrared light, which our example leaves out.
With it, the data can give a lower limit on the water, although a cloud of unknown height still leaves the exact amount open {cite:p}`Welbanks2019`.

### The real case: WASP-39 b

WASP-39 b orbits its star in about four days {cite:p}`Christiansen2025`, and its large scale height makes it one of the best targets.
Its spectrum from Hubble contains three bands of water, at 0.95, 1.2 and 1.4 µm {cite:p}`Wakeford2018`.

In 2022 JWST observed the same planet, and the first result was a strong band of carbon dioxide at 4.3 µm {cite:p}`JWSTTransitingExoplanetCommunityEarlyReleaseScienceTeam2023`.
A second study then covered the range from 0.5 to 5.5 µm in one piece ({numref}`fig:w2-rustamkulov-spectrum`) {cite:p}`Rustamkulov2023`.
Find sodium at the left edge, the bands of water between 1 and 3 µm, and the tall peak of carbon dioxide with carbon monoxide on its right side.
A small bump lies near 4 µm, just before this peak, and we return to it below.
The coloured areas belong to one model, which also contains methane, hydrogen sulfide and potassium, but these data do not detect the three. Another instrument of JWST does see potassium {cite:p}`Feinstein2023`.

<!-- Fig. 4 of Rustamkulov et al. 2023 -->
```{figure} ../figures/week2/rustamkulov_2023_spectrum.avif
:name: fig:w2-rustamkulov-spectrum
:alt: Spectrum of the transit depth with black points, several broad bands of water between 1 and 3 micrometres, a small bump near 4 and the tallest peak near 4.3, above coloured areas for each gas.
:width: 100%
:align: center

Transmission spectrum of WASP-39 b with JWST (black points) and the best model (grey line). The vertical axis is the transit depth in percent, so an absorbing gas makes a peak. The coloured areas show which gas causes which part of this model. In the model, clouds block all light in the grey zone, so the few points there do not fit. Reproduced from {cite:t}`Rustamkulov2023`.
```

The bands also constrain how much of each gas is present.
In astronomy, all elements heavier than helium are called **heavy elements** or **metals**, and their amount relative to hydrogen, compared with the same ratio in the Sun, is the **metallicity**.
For WASP-39 b, the published values disagree ({numref}`fig:w2-heavy-elements`).
A retrieval with data from Hubble, the Very Large Telescope and Spitzer found 151 times the value of the Sun, with an uncertainty of about 50 {cite:p}`Wakeford2018`.
The JWST data led to about 10 times the value of the Sun in two studies {cite:p}`JWSTTransitingExoplanetCommunityEarlyReleaseScienceTeam2023,Rustamkulov2023`.
However, the first team stated that it could not provide a reliable error bar, and in the second study one of four sets of models, which fits the data worse, preferred 100.
In the mid-infrared, models with photochemistry (explained below) led to 7.1 to 8.0 times the value of the Sun, and other models to 10 to 30 times {cite:p}`Powell2024`.
With the early studies, the published values range from less than the value of the Sun to 300 times this value {cite:p}`JWSTTransitingExoplanetCommunityEarlyReleaseScienceTeam2023,Ma2026`.

```{figure} ../figures/week2/heavy_elements.avif
:name: fig:w2-heavy-elements
:alt: Chart of the amount of heavy elements compared with the Sun from four studies, with one value near 150, one at 10, one with 10 and 100, and one with a short bar near 7.5 and a long one from 10 to 30.
:width: 100%
:align: center

Amounts of heavy elements in WASP-39 b relative to the Sun from four studies, on a logarithmic axis. Point with an error bar: a retrieval. Open circles: best models without an error bar. Bars: ranges of best values, with photochemistry (filled) and without it (open). ERS (Early Release Science) is the first programme of JWST for all astronomers, and VLT is the Very Large Telescope. Course-original figure ({script}`week2/heavy_elements`).
```

The low density of the planet is an independent test, because heavy elements make a planet denser.
If they are mixed evenly through the planet, the density allows at most about 55 times the value of the Sun (95 percent limit) {cite:p}`JWSTTransitingExoplanetCommunityEarlyReleaseScienceTeam2023`.
The value of 151 is hard to reconcile with this limit.
The values probably differ because the data improved and because the models were different, and an error bar does not include the choice of the model.

## Which gases do we expect?

A retrieval can find only the gases that are on its list, and chemistry tells us which gases belong there.

### Chemistry in balance

In a hot and deep layer, molecules collide often and reactions are fast.
Every reaction then runs as often forward as backward, and the mixture no longer changes.
This is **chemical equilibrium**, or chemistry in balance.
The result depends on the temperature, the pressure and the mix of elements.

Carbon is the best example, because in an atmosphere of hydrogen a cool gas holds its carbon mostly as methane, while a hot gas holds it mostly as carbon monoxide.
At 1 bar the change happens near 1150 K ({numref}`fig:w2-balance`).
The spectrum of WASP-39 b, however, probes the edge of the planet mostly at only about 0.0001 to 0.002 bar, where the change happens at only about 650 to 750 K.
Models in three dimensions predict about 600 to 900 K there, instead of the 1100 K used above {cite:p}`Wakeford2018`.
In the cooler part of this range, a gas with the elements of the Sun should contain enough methane to be seen.
JWST found no clear sign of it {cite:p}`Rustamkulov2023`.
The missing methane has several possible explanations.
One is a larger amount of heavy elements: with more oxygen in the gas, a larger part of the carbon forms carbon monoxide and carbon dioxide, and a smaller part forms methane.
Another is a hotter edge, as a later analysis of the same data suggests.
It finds 889 K where the air comes from the night side (the morning edge) and 1068 K where it comes from the day side (the evening edge), with errors of about 40 to 65 K {cite:p}`Espinoza2024`.
In our calculation, a gas in balance at these temperatures contains less methane than JWST could detect, even with the elements of the Sun.
Mixing and starlight, the topic of the next section, can also change the amount of methane.
The missing methane alone therefore does not prove that the planet has more heavy elements, and the strong band of carbon dioxide is the better sign of them {cite:p}`JWSTTransitingExoplanetCommunityEarlyReleaseScienceTeam2023`.

```{figure} ../figures/week2/balance.avif
:name: fig:w2-balance
:alt: Line plot in which methane falls and carbon monoxide rises with temperature and the two cross near 1150 kelvin, next to a sketch of three layers named balance, mixing and ultraviolet light.
:width: 100%
:align: center

Left: the part of methane and of carbon monoxide in a gas with the elements of the Sun, in chemical equilibrium at 1 bar, on a logarithmic axis. Right: sketch of the three layers of an atmosphere, with balance at the bottom, mixing in the middle and ultraviolet light at the top. Course-original figure ({script}`week2/balance`).
```

### Two ways to break the balance

Higher up, the gas is thinner and often cooler, and reactions become slow.
Two processes can then break the balance.
The first is mixing: gas moves up faster than it can react, so it carries the mixture of a deep layer to a high one.
The second is ultraviolet light from the star, which splits molecules, and the fragments form new ones.
This is **photochemistry**.

In calculations for the hot Jupiters HD 189733 b and HD 209458 b, mixing makes methane and ammonia more common than in balance, mainly on the cooler planet HD 189733 b, while starlight destroys both gases again higher up {cite:p}`Moses2011`.
A gas that is out of balance therefore tells us about mixing and starlight.
{ref}`Week 8 <week8>` asks whether it can even indicate life.

### Which gas causes the bump?

The bump in the spectrum of WASP-39 b lies near 4.05 µm, and none of the gases that were first expected in balance explains it.
{cite:t}`Rustamkulov2023` tested several candidates and named **sulfur dioxide** as the most promising one.
In balance this gas should be rare.
However, starlight can produce much more of it from water and hydrogen sulfide {cite:p}`Powell2024`, so it would be a direct trace of photochemistry on an exoplanet.
A second instrument of JWST then showed two other bands that agree with this gas, at 7.7 and 8.5 µm {cite:p}`Powell2024`.
Sulfur dioxide is the usual interpretation today.

{cite:t}`Ma2026` propose a rival explanation, silicon monoxide.
In their model this gas causes most of the bump, and clouds of silicate explain the absorption at 7.7 and 8.5 µm.
The authors describe the gases as consistent with chemistry in balance, so no photochemistry is required.
However, they adjusted the amounts to fit the data.
In one of their own calculations, an extreme case, most of the silicon monoxide disappears when clouds of silicate form.
They do not exclude sulfur dioxide or claim that their solution is unique.
Water and carbon dioxide are also part of their solution.
In {numref}`fig:w2-one-bump` the bump consists of only a few points, but data with higher resolution also show it {cite:p}`Rustamkulov2023`, so noise is an unlikely cause.

```{figure} ../figures/week2/one_bump.avif
:name: fig:w2-one-bump
:alt: Plot of transit depth against wavelength with a small bump near 4.03 micrometres before a steep rise, where the curves with sulfur dioxide and silicon monoxide lie higher than the one without an extra gas.
:width: 75%
:align: center

The bump near 4.05 µm in WASP-39 b. Points: JWST data of {cite:t}`Rustamkulov2023`. Curves: models of {cite:t}`Thorngren2026` (no extra gas, sulfur dioxide) and {cite:t}`Ma2026` (silicon monoxide). The curve of silicon monoxide was fitted to several instruments with small shifts between them, so the figure cannot show which gas fits better. All values are read from the figures of {cite:t}`Thorngren2026` and {cite:t}`Ma2026`, where the points lie about 240 parts per million lower than in {numref}`fig:w2-rustamkulov-spectrum`. Course-original figure ({script}`week2/one_bump`).
```

### When is a molecule detected?

A telescope measures a spectrum, so a molecule is always inferred.
We compare two models, one with the molecule and one without it.
For each model we average the agreement with the data over all values that the prior allows, and values that the prior calls more probable count more.
The ratio of the two averages is the **Bayes factor**.
A value of 10 means that the data are ten times more probable with one model than with the other.
If both models had the same chance at the start, the odds are then 10 to 1, and we always quote odds in this sense.

Many papers translate this number into **sigma**, which says how rarely noise alone would produce such a signal, counted in standard deviations (3 sigma means 0.27 percent).
However, {cite:t}`Thorngren2026` showed that the usual translation makes results look too strong, because it takes an upper limit of the Bayes factor for its value ({numref}`fig:w2-evidence-scale`).
Their example is the sulfur dioxide of WASP-39 b.
The study that first named the gas reported 2.7 sigma, which is also a converted value and corresponds to odds of only about 9 to 1 {cite:p}`Rustamkulov2023`.
With their own model, {cite:t}`Thorngren2026` prefer the model with sulfur dioxide by odds of 221 to 1, which the usual conversion turns into about 3.7 sigma, above the common limit of 3 sigma.
The two analyses use different parts of the spectrum and different methods, so the odds depend strongly on the analysis.
Odds of 221 to 1 leave a probability of about 0.0045 for the model without the gas, if exactly these two models are possible and both had the same chance at the start.
Silicon monoxide was not one of them, and another prior for the amount of sulfur dioxide could also change the odds substantially.
Such a probability cannot be converted into sigma exactly, but the authors judge that these data alone do not clearly pass 3 sigma.
Still, the data strongly favour sulfur dioxide, and later observations support it more firmly.

```{figure} ../figures/week2/evidence_scale.avif
:name: fig:w2-evidence-scale
:alt: Two parallel scales with one diamond each at odds of 221 to 1, which is about 3.7 sigma on the upper scale and a probability of about 0.0045 on the lower one.
:width: 100%
:align: center

One result, expressed in two ways. The horizontal axis gives the odds between the model with and the model without sulfur dioxide for WASP-39 b, on a logarithmic scale. The diamonds mark 221 to 1. Top: the usual conversion, which overstates the evidence. Bottom: the probability of the model without sulfur dioxide, if one of the two models is right. Numbers from {cite:t}`Thorngren2026`. Course-original figure ({script}`week2/evidence_scale`).
```

There is no agreed rule for when a molecule counts as detected, but three questions help with each claim.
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
| WASP-39 b has more heavy elements relative to hydrogen than the Sun {cite:p}`Wakeford2018,JWSTTransitingExoplanetCommunityEarlyReleaseScienceTeam2023,Ma2026`. | The size and the shape of the bands of water and, with JWST, of carbon dioxide. | One mean temperature profile describes the full edge of the planet, clouds are simple, and in many models the gases are in balance. | **Medium.** Many studies find more than the Sun, but the published values range from less than the value of the Sun to 300 times this value. The error bar of one study does not include the choice of the model. |
| The bump near 4.05 µm in WASP-39 b is sulfur dioxide that starlight makes {cite:p}`Rustamkulov2023,Powell2024,Thorngren2026,Ma2026`. | A small extra absorption near 4.05 µm, and features between 7 and 9 µm with a second instrument. | The list of possible gases is complete, and the model without sulfur dioxide is a fair comparison. | **Medium to high.** Two instruments support it. One study explains the same data with silicon monoxide and silicate clouds, and another shows that sigma values converted from Bayes factors overstate the evidence. The study that first named the gas found odds of only about 9 to 1 (2.7 sigma after conversion), but later data support the gas more firmly. |
| The rocky planet GJ 486 b has an atmosphere rich in water {cite:p}`Moran2023,Rackham2018,WeinerMansfield2024`. | A spectrum from two transits that differs from a flat line by 2.2 to 3.3 sigma (converted Bayes factors, so probably too high). | The light behind the planet is the same as the mean light of the star. | **Low.** A star with spots explains the transits equally well, and the hot day side excludes pure water vapour of more than about 0.1 bar. |
```

## Where beginners get lost

- **Peak or dip?** In a transmission spectrum the vertical axis is usually the transit depth, so an absorbing gas produces a peak. In the light of the planet itself, the same gas produces a dip if the temperature falls with height. Therefore, check first what "up" means in a figure.
- **A large planet alone does not make a large signal.** The signal grows with the radius of the planet times the scale height, divided by the square of the radius of the star, and an atmosphere made mainly of a heavy gas such as carbon dioxide has a small scale height.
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
- {ref}`Week 5 <week5>` builds the greenhouse effect on the temperature profile and on the absorption of infrared light. It also explains which gases come out of magma, which is molten rock.
- {ref}`Week 6 <week6>` applies transmission spectra, star spots and the comparison of models to L 98-59 b, a rocky planet that may have volcanoes.
- {ref}`Week 7 <week7>` uses eclipses and emission spectra for rocky planets, and clouds and haze for gaseous ones. GJ 1214 b returns there with new data. WASP-39 b returns too, with an explanation of why its morning and evening edges differ.
- {ref}`Week 8 <week8>` returns to the prior, the posterior and the question of when a molecule is detected, with the planet K2-18 b.
```

## References

```{bibliography}
:filter: docname in docnames
```

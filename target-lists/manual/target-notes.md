# Imaging notes

Notes that ship with the target database and show in Target Details as
Astryx's note (astryx #530). A user's own note is kept apart from these.
The format is described in `bin/target_notes.py`.

What belongs in a note:

- What the catalogue's numbers don't say and someone planning to image the
  target would want to know: two kinds of nebula in one, which filters suit
  it, a bright star beside it, a very bright core, a faint outer part, a
  neighbour worth framing.
- Facts checked in the sources listed. Magnitudes and separations of targets
  come from the database itself. Which filter suits which light (narrowband
  for emission, broadband for dust, stars and galaxies) is general practice
  and isn't sourced note by note.
- "VizieR ..." in a source line is a catalogue table and the object's name in
  it: line strengths of planetary nebulae (V/84, J/MNRAS/431/2), H-alpha
  equivalent widths of galaxies (J/ApJS/178/247, J/A+A/414/23), and optical
  remarks on supernova remnants (VII/297). A galaxy's "times M 51" compares
  those widths, with M 51 at 18 angstroms.
- Our own words, short, true for any site and equipment. No brands, no
  exposure times, no quotes.
- Agreement with the database's type for the target.

For a planet or a minor planet: what it is, its good dates with the year
(oppositions and flybys, from JPL Horizons, with the magnitude then), what
shows at its size, how fast it moves or changes, and filters for a planet.
Its size and speed tonight are in Target Details, worked out by the app.

One note per object: its twins (M 42, NGC 1976) all show it. Use the name
people know it by.

## IC 63
Sources: https://arxiv.org/abs/2401.06941, https://en.wikipedia.org/wiki/Sh_2-185, https://en.wikipedia.org/wiki/Gamma_Cassiopeiae

Two kinds of nebula in one: a rim glowing in H-alpha, and faint blue dust reflecting the light of Gamma Cassiopeiae.

- Light-polluted sky, color camera: a dual-band filter brings out the H-alpha rim, but blocks most of the reflected light.
- Dark sky: a UV/IR-cut or luminance filter, or RGB, records the reflection part.
- Mono camera: put most of the narrowband time into H-alpha.
- Gamma Cassiopeiae (magnitude 2) is only 23' away. Watch for halos and internal reflections, and try turning or shifting the frame if they fall on the nebula.
- IC 59, 20' away, fits in the same frame.
- Some sources classify it as a reflection nebula rather than an emission nebula.

## IC 59
Sources: https://arxiv.org/abs/2401.06941, https://en.wikipedia.org/wiki/Sh_2-185

The fainter, bluer companion of IC 63. It lacks IC 63's sharp glowing rim, and is mostly dust reflecting the light of Gamma Cassiopeiae.

- Broadband (RGB, luminance or a UV/IR-cut filter) under a dark sky suits it best. A dual-band filter records only its weak H-alpha.
- Gamma Cassiopeiae (magnitude 2) is 26' away. Watch for halos and internal reflections.

## Sh 2-185
Sources: https://arxiv.org/abs/2101.06312, https://en.wikipedia.org/wiki/Sh_2-185

The large, faint H-alpha glow around Gamma Cassiopeiae. The much brighter IC 59 and IC 63 are inside it.

- H-alpha brings it out. The magnitude 2 star is in the middle of the field, so keep single exposures short enough to control its halo.

## IC 405
Sources: https://arxiv.org/abs/astro-ph/0409291, https://en.wikipedia.org/wiki/IC_405

Emission and reflection together: red hydrogen, with blue dust near the star AE Aurigae (magnitude 6).

- Narrowband alone loses the blue part. H-alpha for the structure plus RGB for the dust shows both.
- IC 410 is about 1.6° away: a wide field takes in the two.

## NGC 1977
Sources: https://en.wikipedia.org/wiki/Sh2-279, https://arxiv.org/abs/0809.4006, https://arxiv.org/abs/2005.03917

The Running Man is mostly blue reflected light, with fainter hydrogen emission around it.

- Broadband first. A dual-band filter dims the blue and leaves little of the figure.
- M 42 is 33' south and very much brighter. In a frame with both, its core sets the exposure.
- Some sources classify it as an emission nebula, others as a reflection nebula.

## M 42
Sources: https://en.wikipedia.org/wiki/Orion_Nebula

The brightness range is the challenge: the center is about 50 times brighter per square arcsecond than the bluish outer glow.

- Take a second set of much shorter exposures for the core and the Trapezium, and blend the two.
- Bright enough for narrowband under moonlight. OIII is strong here too.
- The outer parts include dust that broadband shows and narrowband does not.

## M 20
Sources: https://en.wikipedia.org/wiki/Trifid_Nebula

Red emission, blue reflection and dark lanes side by side.

- The blue northern part is reflected starlight. A dual-band filter keeps the red part and loses most of the blue, so use broadband for the natural two-color view.
- H-alpha can be added to RGB to strengthen the red part and the dark lanes.
- M 8 is about 1.4° south, for a wide field.

## M 8
Sources: https://en.wikipedia.org/wiki/Lagoon_Nebula, https://arxiv.org/abs/0809.3380

A bright emission nebula that takes narrowband and broadband equally well.

- The Hourglass, near the center, is much brighter than the rest: a few short exposures keep it from burning out.
- M 20 is about 1.4° north, and NGC 6559 about 1.5° east, for a wide field.

## NGC 6559
Sources: https://arxiv.org/abs/0809.3380

Emission with small blue reflection nebulae and dark dust beside it.

- Broadband shows all three. H-alpha alone shows only the emission.
- M 8 is about 1.5° away.

## M 78
Sources: https://en.wikipedia.org/wiki/Messier_78

Dust reflecting the light of two hot stars, with dark lanes across it.

- Broadband under a dark sky. A dual-band or narrowband filter blocks nearly all of it.
- NGC 2071, 14' away, is part of the same group.
- With a wide field, H-alpha adds the edge of Barnard's Loop nearby.

## NGC 7023
Sources: https://en.wikipedia.org/wiki/Iris_Nebula

Blue dust lit by one star of magnitude 7.4, inside a much larger cloud of faint brown dust.

- Broadband only: there is little for a narrowband filter to pass.
- The outer dust is faint and needs a dark, moonless sky. The center is bright, so watch that it and its star don't burn out.

## M 45
Sources: https://en.wikipedia.org/wiki/Pleiades, https://en.wikipedia.org/wiki/Merope_(star)

The blue haze is dust that the cluster is passing through, reflecting its light. It is brightest around Merope.

- Broadband under a dark, moonless sky. Narrowband and dual-band filters remove the nebula.
- The bright stars cause halos and reflections. Short exposures added to the long ones keep their color.
- Faint dust carries on far beyond the cluster, so take care that background removal doesn't take it away.

## IC 2118
Sources: https://en.wikipedia.org/wiki/IC_2118

Very faint blue dust, lit by Rigel about 2.5° away.

- Broadband, a dark sky and no Moon. Narrowband filters remove it.
- Rigel (magnitude 0) can throw stray light into the frame even from outside it. Try a slightly different framing if a gradient or streak appears.

## IC 434
Sources: https://en.wikipedia.org/wiki/Horsehead_Nebula

The red curtain of hydrogen behind the Horsehead (B 33).

- H-alpha gives the strongest contrast. OIII adds little.
- Alnitak (magnitude 1.8) is about half a degree from the Horsehead. Watch for halos and internal reflections.
- NGC 2023, 15' away, is a blue reflection nebula that only broadband shows.

## B 33
Sources: https://en.wikipedia.org/wiki/Horsehead_Nebula

Dark dust, seen only because hydrogen (IC 434) glows behind it.

- H-alpha makes the outline stand out best, even with some Moon. RGB adds the color of the surroundings.
- It is only about 6' tall, so a long focal length helps. A shorter one takes in the Flame Nebula (NGC 2024) as well.
- Alnitak (magnitude 1.8) is half a degree away. Watch for halos.

## NGC 2024
Sources: https://en.wikipedia.org/wiki/Flame_Nebula

An emission nebula crossed by thick dust, 15' from Alnitak (magnitude 1.8).

- Halos from Alnitak are the main problem. Keep it well inside or well outside the frame, not at the edge.
- H-alpha or a dual-band filter helps the nebula stand out from the star's glare.

## IC 4604
Sources: https://apod.nasa.gov/apod/ap240611.html, https://en.wikipedia.org/wiki/Rho_Ophiuchi_cloud_complex

Blue dust lit by Rho Ophiuchi, in one of the most colorful fields in the sky: yellow dust around Antares, red hydrogen around Sigma Scorpii, dark lanes, and the cluster M 4.

- Broadband and a wide field, under a dark sky with no Moon. A dual-band filter leaves only the red part.
- From northern sites it stays low. Image it close to the meridian.

## IC 4592
Sources: https://en.wikipedia.org/wiki/Nu_Scorpii

Large, faint blue dust lit by Nu Scorpii.

- Broadband, a wide field, a dark sky and no Moon. Narrowband filters remove it.

## NGC 1333
Sources: https://en.wikipedia.org/wiki/NGC_1333

A blue reflection nebula at the edge of a large dark cloud.

- Broadband under a dark sky, for the blue nebula and the brown dust.
- The small red patches are gas struck by jets from newborn stars. H-alpha added to the RGB makes them stand out.

## NGC 2264
Sources: https://en.wikipedia.org/wiki/NGC_2264, https://en.wikipedia.org/wiki/S_Monocerotis

The Christmas Tree Cluster, the Cone and the Fox Fur Nebula in one field. Mostly emission, with some blue reflected light near S Monocerotis.

- H-alpha brings out the Cone. Add RGB to keep the blue dust and the star colors.
- S Monocerotis (magnitude 4.7) can produce halos.
- Hubble's Variable Nebula (NGC 2261) is 1.2° away.

## IC 5146
Sources: https://en.wikipedia.org/wiki/IC_5146

The Cocoon is both emission and reflection, at the end of a long dark cloud, Barnard 168.

- Broadband shows the red gas, the blue dust and the dark trail together. H-alpha can be added for the inner detail.
- Leave room in the frame for the dark trail, much longer than the nebula.

## NGC 1579
Sources: https://en.wikipedia.org/wiki/NGC_1579, VizieR J/A+A/399/141, https://arxiv.org/abs/0809.2276

A small emission region wrapped in dust, around the star LkHa 101.

- Broadband shows its dust, which H-alpha alone misses.
- Sources differ on its kind: Sharpless listed it as an emission nebula (Sh 2-222), while later studies call it mostly a reflection nebula.

## NGC 6726
Sources: https://en.wikipedia.org/wiki/NGC_6729, VizieR J/A+A/399/141

Blue reflection nebulae at the head of the long Corona Australis dust cloud.

- Broadband under a dark sky.
- The variable nebula NGC 6729 is a few arcminutes away, and the globular cluster NGC 6723 about half a degree: a good three-in-one field.
- Some sources list it as an emission nebula as well as a reflection nebula.

## NGC 6729
Sources: https://en.wikipedia.org/wiki/NGC_6729, https://en.wikipedia.org/wiki/R_Coronae_Australis

A variable nebula. Its shape and brightness change as dust near the star R Coronae Australis shadows it.

- Images taken months apart, with the same setup, can show the change.
- Broadband suits it best, though it has some emission as well.

## NGC 2261
Sources: https://en.wikipedia.org/wiki/NGC_2261

Hubble's Variable Nebula. Its shape and brightness change over weeks and months.

- Images taken a few weeks apart, with the same setup, can show the change.
- Small and bright: a long focal length and short exposures in good seeing suit it. Broadband, since the light is reflected.

## NGC 1555
Sources: https://en.wikipedia.org/wiki/NGC_1555

A small reflection nebula lit by the young star T Tauri. It varies over the years.

- Broadband and a long focal length. T Tauri is right beside it, so keep the exposures short enough to separate the two.

## Sh 2-82
Sources: https://arxiv.org/abs/1605.01467

A small Cocoon look-alike: red hydrogen in the middle, with a rim of blue reflected light.

- RGB shows both colors. H-alpha alone loses the blue rim.
- It is only about 7' across, so a long focal length helps.

## Sh 2-263
Sources: https://en.wikipedia.org/wiki/Reflection_nebula, VizieR VII/21 (vdB 38), VizieR J/A+A/399/141

A red hydrogen region with a blue reflecting core, vdB 38.

- Use RGB for the core and add H-alpha for the red part.

## NGC 1499
Sources: https://en.wikipedia.org/wiki/California_Nebula

Almost pure hydrogen light, about 2.5° long.

- H-alpha, or a dual-band filter with a color camera, works very well, even under light pollution. OIII is weak.
- Too large for most telescopes: plan a wide field or a mosaic.

## IC 1396
Sources: https://en.wikipedia.org/wiki/IC_1396

A very large emission nebula. The size in the catalogue is that of the cluster in its middle.

- H-alpha for a wide view. The Elephant's Trunk (IC 1396A) suits a longer focal length.
- Mu Cephei, a deep red star of magnitude 4, is on the edge. RGB keeps its color.

## NGC 7000
Sources: https://en.wikipedia.org/wiki/North_America_Nebula

One large hydrogen cloud with the Pelican (IC 5070), split by dark dust.

- H-alpha is by far the strongest. OIII and SII add color to a narrowband image.
- A wide field takes in both. With a longer focal length, frame the bright ridge at "Mexico" (the Cygnus Wall).
- The star field is very dense: reducing the stars in processing lets the nebula show.

## IC 1318
Sources: https://en.wikipedia.org/wiki/Gamma_Cygni

Hydrogen clouds spread over several degrees around Sadr (magnitude 2.2).

- H-alpha picks the clouds out of the crowded star field.
- Sadr is in the middle of the frame. Watch for halos.

## Sh 2-276
Sources: https://en.wikipedia.org/wiki/Barnard's_Loop, https://arxiv.org/abs/2212.01405

Barnard's Loop: a huge arc of hydrogen around the Belt and Sword of Orion, about 10° long.

- A target for a camera lens, not a telescope, with an H-alpha filter or a camera that passes H-alpha. An unmodified DSLR records little of it.

## Sh 2-264
Sources: https://en.wikipedia.org/wiki/Lambda_Orionis_Cluster

A very large, faint bubble of hydrogen around Meissa, the head of Orion.

- Camera-lens territory, in H-alpha. OIII is weak.

## NGC 6888
Sources: https://arxiv.org/abs/astro-ph/0003053, https://en.wikipedia.org/wiki/Crescent_Nebula

A shell blown by the Wolf-Rayet star WR 136, strong in both H-alpha and OIII.

- The two lines show different things: knotted filaments in H-alpha, a smoother outer envelope in OIII. Give OIII extra time to record the envelope.
- A dual-band filter with a color camera suits it well.

## NGC 2359
Sources: https://en.wikipedia.org/wiki/NGC_2359, https://apod.nasa.gov/apod/ap200612.html

Thor's Helmet glows strongly in OIII, which gives it its blue-green color.

- Give OIII at least as much time as H-alpha.
- A dual-band filter with a color camera suits it well.

## Sh 2-308
Sources: https://apod.nasa.gov/apod/ap240607.html, https://en.wikipedia.org/wiki/Sh_2-308

A bubble around the Wolf-Rayet star EZ Canis Majoris. In narrowband, OIII dominates.

- Spend most of the time on OIII, unlike most nebulae. OIII suffers from moonlight more than H-alpha does, so keep it for dark nights.
- Low from northern sites: image it near the meridian.

## NGC 7635
Sources: https://en.wikipedia.org/wiki/NGC_7635

A bubble blown by a star of magnitude 8.7, inside a larger hydrogen cloud.

- H-alpha and OIII together show the bubble's shell best.
- The bubble itself is small, so a long focal length helps. The star cluster M 52 is close by for a wider frame.

## NGC 6960
Sources: https://en.wikipedia.org/wiki/Veil_Nebula, https://en.wikipedia.org/wiki/52_Cygni

The western Veil. OIII is as important as H-alpha, and each shows different filaments.

- A dual-band filter with a color camera suits it very well. For mono, give both lines similar time.
- 52 Cygni (magnitude 4.2) sits on the nebula. Watch for halos, mostly in OIII.
- The whole Veil is about 3° across: a mosaic, or a short focal length.

## NGC 6992
Sources: https://en.wikipedia.org/wiki/Veil_Nebula

The eastern Veil, brighter and richer in filaments than the western part, with no bright star in the way.

- H-alpha and OIII in similar amounts, or a dual-band filter with a color camera.

## Sh 2-240
Sources: https://en.wikipedia.org/wiki/Simeis_147

A very faint supernova remnant about 3° across, one of the hardest well-known targets.

- H-alpha first, with a very long total exposure. OIII is fainter and is found in fewer places.
- Plan a wide field or a mosaic, and expect to need several nights.

## IC 443
Sources: https://en.wikipedia.org/wiki/IC_443, https://en.wikipedia.org/wiki/Eta_Geminorum

A supernova remnant with one bright edge and a much fainter outer shell.

- H-alpha is strong, and SII is worth the time here, as in many supernova remnants.
- Eta Geminorum (magnitude 3 to 4) is 24' away. Watch for halos.

## Abell 85
Sources: https://arxiv.org/abs/1904.07993, https://en.wikipedia.org/wiki/CTB_1

Listed by Abell as a planetary nebula, but it is a supernova remnant (CTB 1), and extremely faint.

- Narrowband only. H-alpha shows the round shell, and OIII one side of it.
- Plan for many hours, and a fast optical system if there is a choice.

## M 1
Sources: https://en.wikipedia.org/wiki/Crab_Nebula

Two parts: filaments that glow in emission lines, and a smooth bluish glow inside them that isn't line emission.

- Narrowband shows the filaments, broadband the inner glow. Using both gives the full object.
- The remnant is still expanding. Images several years apart, at a long focal length, can show it.

## Sh 2-129
Sources: https://arxiv.org/abs/1407.4617

The Flying Bat, a faint hydrogen region. The Squid (Ou4) lies inside it: a very faint OIII nebula more than 1° long, found by an amateur in 2011.

- H-alpha records the Bat. The Squid shows only in OIII, and needs a very long total exposure without the Moon.

## M 27
Sources: https://en.wikipedia.org/wiki/Dumbbell_Nebula

Bright, and strong in both H-alpha and OIII: a good first target for narrowband or a dual-band filter.

- Short exposures already show the main shape. Long ones, in narrowband, bring up the fainter outer parts.

## M 57
Sources: https://en.wikipedia.org/wiki/Ring_Nebula, https://apod.nasa.gov/apod/ap210818.html

Small and bright. The inside is blue-green from OIII, the rim red from hydrogen and nitrogen.

- A long focal length and good seeing matter more than a dark sky.
- Faint halos surround the ring to nearly 4' across. They need a very long total exposure in H-alpha.

## M 97
Sources: https://en.wikipedia.org/wiki/Owl_Nebula

The Owl is strong in OIII, with a redder outer edge.

- A dual-band filter, or RGB with OIII and H-alpha added, brings out the "eyes".
- The galaxy M 108 is 48' away: a popular pair, and one that needs broadband for the galaxy.

## NGC 7293
Sources: https://en.wikipedia.org/wiki/Helix_Nebula

Large for a planetary nebula, so its light is spread thin. The outer ring reaches about 25' across.

- OIII fills the inside and H-alpha the rim. Both are worth the time.
- Low from northern sites: image it near the meridian.

## NGC 6543
Sources: https://en.wikipedia.org/wiki/Cat's_Eye_Nebula, https://apod.nasa.gov/apod/ap230525.html

A tiny, very bright center, 20" across, inside a very faint halo about 6' across.

- They need separate sets of exposures: very short ones for the center, very long ones in OIII for the halo.

## NGC 3242
Sources: https://en.wikipedia.org/wiki/NGC_3242, https://arxiv.org/abs/0712.2639

Small and very bright, with a faint halo.

- Use short exposures and a long focal length for the center. The halo needs a separate, much deeper set.

## NGC 1514
Sources: https://en.wikipedia.org/wiki/NGC_1514

A planetary nebula around a star of magnitude 9.4, which outshines it.

- OIII brings out the shell and holds back the star.

## M 31
Sources: https://en.wikipedia.org/wiki/Andromeda_Galaxy, https://arxiv.org/abs/2307.06308

About 3° long, with a core far brighter than the arms.

- A short focal length or a mosaic. Add short exposures if the core burns out.
- H-alpha added to RGB picks out the red star-forming regions along the arms.
- An extremely faint arc of OIII lies 1.2° southeast of the core. Amateurs found it, and published it in 2023, by combining hundreds of exposures.

## M 33
Sources: https://en.wikipedia.org/wiki/Triangulum_Galaxy, https://en.wikipedia.org/wiki/NGC_604

Large, but with a low surface brightness: harder than its magnitude suggests, and quickly lost under light pollution.

- Broadband under a dark sky.
- H-alpha is well worth adding. The galaxy is full of hydrogen regions, and the largest, NGC 604, is an object in its own right.

## M 81
Sources: https://en.wikipedia.org/wiki/Messier_81, https://apod.nasa.gov/apod/ap080512.html, https://arxiv.org/abs/2411.06255

A classic pair with M 82, 37' away.

- The whole field is behind very faint dust of our own galaxy (integrated flux nebula). A deep broadband exposure under a dark sky shows it. Don't take it for a gradient and remove it.

## M 82
Sources: https://en.wikipedia.org/wiki/Messier_82, https://arxiv.org/abs/astro-ph/0306334

Gas streams out of its center on both sides, and glows red in H-alpha.

- Add H-alpha to RGB to show the outflow, which broadband alone barely records.
- The disk is bright, so moderate exposures are enough for it.
- M 81 is 37' away.

## M 106
Sources: https://arxiv.org/abs/astro-ph/0106514

Has two extra "arms" of hot gas besides its normal ones, driven by jets from the core.

- They show in H-alpha, so add it to the RGB.

## M 87
Sources: https://en.wikipedia.org/wiki/Messier_87

A jet about 20" long leaves the core.

- A long focal length, good seeing and short exposures show it: in long ones the bright core hides it.

## NGC 1275
Sources: https://arxiv.org/abs/1002.1056, https://en.wikipedia.org/wiki/NGC_1275

The center of the Perseus galaxy cluster, surrounded by a web of hydrogen filaments.

- Broadband for the cluster's many galaxies.
- The filaments are redshifted by about 11 nm (z = 0.018), so a narrow H-alpha filter misses them. It takes a filter centered near 668 nm.

## NGC 404
Sources: https://en.wikipedia.org/wiki/NGC_404, https://en.wikipedia.org/wiki/Mirach

Mirach's Ghost: a galaxy only 7' from Mirach (magnitude 2).

- The star's halo is the whole challenge. Short exposures, clean optics and Mirach away from the center of the frame all help.
- A narrowband filter doesn't help: the galaxy is dimmed as much as the star.

## IC 342
Sources: https://en.wikipedia.org/wiki/IC_342

A large face-on spiral dimmed by dust of the Milky Way. Its surface is much fainter than its size and magnitude suggest.

- Broadband, a dark sky and a long total exposure. H-alpha adds its star-forming regions.

## NGC 6946
Sources: https://en.wikipedia.org/wiki/NGC_6946

A face-on spiral seen through the dust of the Milky Way, and known for its many supernovae (ten since 1917).

- Broadband, with H-alpha for the star-forming regions.
- The open cluster NGC 6939 is 39' away: a good pair for a medium focal length.

## NGC 7331
Sources: https://en.wikipedia.org/wiki/NGC_7331, https://en.wikipedia.org/wiki/Stephan's_Quintet

A bright tilted spiral with a group of small, distant galaxies beside it.

- Stephan's Quintet is about half a degree away and fits in a wider frame.

## M 13
Sources: https://en.wikipedia.org/wiki/Messier_13

- Moderate exposures keep the core from merging into one bright patch, and keep the star colors.
- Broadband. Clusters stand up to moonlight and light pollution better than nebulae do.
- The galaxy NGC 6207 is 28' away.

## M 4
Sources: https://en.wikipedia.org/wiki/Messier_4

A loose globular cluster, easy to resolve, 1.3° from Antares.

- Antares (about magnitude 1) can throw glare into the frame. A wide field makes use of it, and of the colorful dust around it.

## NGC 5139
Sources: https://en.wikipedia.org/wiki/Omega_Centauri

The largest and brightest globular cluster, nearly the size of the full Moon.

- Moderate exposures keep the core resolved.
- At declination -47° it stays low, or below the horizon, for most northern sites.

## NGC 869
Sources: https://en.wikipedia.org/wiki/Double_Cluster

One half of the Double Cluster. NGC 884 is 29' away, so frame the two together.

- Use RGB and short exposures: the color contrast between the blue-white stars and the few red supergiants is easily burned out.

## B 150
Sources: https://en.wikipedia.org/wiki/Dark_nebula

A dark nebula: dust that shows only against the stars and faint glow behind it.

- Broadband under a dark, moonless sky. There is nothing for a narrowband filter to pass.
- Dust like this is close to the background level. Good flat frames and gentle background removal matter more than anything else.

## LDN 1235
Sources: https://en.wikipedia.org/wiki/Dark_nebula, VizieR VII/21 (vdB 149 and vdB 150)

The Shark: a cloud of brown dust, with the blue reflection nebulae vdB 150 (23' away) and vdB 149 (41') in the same field.

- Broadband under a dark, moonless sky, with a long total exposure. Narrowband filters remove it.
- Good flat frames and gentle background removal keep the faint dust.

## LDN 1622
Sources: https://en.wikipedia.org/wiki/Dark_nebula, https://en.wikipedia.org/wiki/Barnard's_Loop

Dark dust in front of the faint hydrogen glow near Barnard's Loop.

- Unlike most dark nebulae it gains from H-alpha, which lights up the background. Use broadband for the dust itself.

## NGC 3372
Sources: https://en.wikipedia.org/wiki/Carina_Nebula

One of the brightest nebulae in the sky, about 2° across, for southern sites.

- Strong in H-alpha and OIII, and bright enough for broadband too.
- The region around Eta Carinae is far brighter than the edges: add short exposures.

## M 16
Sources: https://en.wikipedia.org/wiki/Eagle_Nebula

A cluster inside a glowing cloud, with the dark dust pillars near its center.

- H-alpha is the strong line. OIII and SII add the color contrast around the pillars.
- The pillars are small in the whole nebula: use a long focal length for them, a short one for the full wings.

## M 17
Sources: https://en.wikipedia.org/wiki/Omega_Nebula

One of the brightest nebulae in the sky, and strong in every narrowband filter.

- Keep some short exposures for the bright bar. The faint loops around it need long ones.
- M 18 is 57' away, and M 16 is 2.4° away, for a wide field.

## M 43
Sources: https://en.wikipedia.org/wiki/Messier_43

Part of the Orion Nebula, cut off from M 42 by a dark dust lane.

- H-alpha. Its star is too cool to light up much OIII.
- M 42 is 8' away and far brighter, so every frame includes its glare. Exposures short enough for M 42's core lose M 43's outer part.

## M 24
Sources: https://en.wikipedia.org/wiki/Messier_24

Not a cluster, but a bright cloud of Milky Way stars seen through a gap in the dust.

- Broadband, with a short focal length: it is the star colors that make the picture.
- The small dark nebula B 92 stands out sharply on its edge.

## B 92
Sources: https://en.wikipedia.org/wiki/Messier_24

A sharp dark spot against the bright star cloud M 24.

- Broadband. It shows because of the stars behind it, so it needs less exposure than most dark nebulae.

## NGC 2237
Sources: https://en.wikipedia.org/wiki/Rosette_Nebula

A wreath of gas around the open cluster NGC 2244, whose hot stars light it and have cleared its center.

- Strong in H-alpha, with OIII toward the center. A good target for a dual-band filter or for SII, H-alpha and OIII.
- Short RGB exposures keep the cluster's star colors.

## IC 1805
Sources: https://en.wikipedia.org/wiki/Heart_Nebula

A shell of gas lit by the small cluster Melotte 15 at its center.

- H-alpha outlines the heart. OIII and SII are there too, best around Melotte 15.
- The brightest knot, NGC 896, is on the western edge, 62' from the center: include it in the frame.
- The Soul Nebula, IC 1848, is 2.5° away.

## IC 1795
Sources: https://apod.nasa.gov/apod/ap240501.html, https://en.wikipedia.org/wiki/Heart_Nebula

The bright knot at the edge of the Heart Nebula, with its own dark lanes.

- Holds H-alpha, OIII and SII, so it rewards all three narrowband filters.
- Much brighter than the rest of the Heart: a choice for a longer focal length.

## IC 1848
Sources: https://en.wikipedia.org/wiki/Westerhout_5

The Soul Nebula: a large H-alpha cavity with pillars along its rim.

- H-alpha first. The OIII is weaker and lies inside the cavity.
- The Heart Nebula, IC 1805, is 2.5° away: both fit only in a very wide field.

## IC 2177
Sources: https://en.wikipedia.org/wiki/Seagull_Nebula

The round head of the Seagull: a region of glowing gas around the star HD 53367.

- The whole bird is Sh 2-296, about ten times as wide.

## Sh 2-296
Sources: https://en.wikipedia.org/wiki/Seagull_Nebula

The whole Seagull. Its round head, IC 2177, is a region of glowing gas around the star HD 53367. The wings mix gas and reflecting dust.

- H-alpha shows the wings. Add RGB for the blue dust.

## NGC 3324
Sources: https://en.wikipedia.org/wiki/NGC_3324

A cluster and its nebula, just northwest of the Carina Nebula.

- Narrowband suits it well. The Carina Nebula, NGC 3372, is 1.6° away.

## IC 410
Sources: https://en.wikipedia.org/wiki/IC_410

A nebula around the cluster NGC 1893, with the two "Tadpoles", small streamers of denser gas.

- Narrowband sets off the Tadpoles, which are small: use a longer focal length for them.
- The Flaming Star Nebula, IC 405, is 1.6° away and fits in the same wide field.

## IC 417
Sources: https://en.wikipedia.org/wiki/IC_417

H-alpha shows its web of gas. Broadband alone leaves it faint among the stars.

- NGC 1931 is 43' away: the two are often framed together.

## NGC 1931
Sources: https://en.wikipedia.org/wiki/NGC_1931

A small, bright mix of glowing gas and reflecting dust, like a miniature Orion Nebula.

- RGB shows both kinds. A dual-band filter keeps only the gas.
- Small: suits a long focal length. IC 417 is 43' away for a wide field.

## IC 4628
Sources: https://en.wikipedia.org/wiki/IC_4628


- H-alpha first, then OIII. The nebula is much easier in narrowband than in RGB, where the stars overwhelm it.
- The bright cluster NGC 6231 is 88' away.

## IC 5070
Sources: https://en.wikipedia.org/wiki/Pelican_Nebula

Split from the North America Nebula by the dark cloud LDN 935, and edged by a bright front of gas.

- H-alpha shows the front and its pillars. OIII is weaker and smoother.
- Deneb is nearby: watch for its glare in a wide field.
- NGC 7000 is 89' away, so a wide field takes both.

## NGC 2014
Sources: https://en.wikipedia.org/wiki/NGC_2014, https://esahubble.org/news/heic2007/

In the Large Magellanic Cloud, beside NGC 2020, 5' away. The two make a natural color pair.

- NGC 2014 is mostly red H-alpha, NGC 2020 mostly blue OIII: take both filters.

## NGC 2020
Sources: https://en.wikipedia.org/wiki/NGC_2014, https://esahubble.org/news/heic2007/

A blue OIII bubble around one very hot star in the Large Magellanic Cloud.

- OIII first. In H-alpha it is much weaker than its red neighbor NGC 2014, 5' away.

## NGC 2174
Sources: https://en.wikipedia.org/wiki/NGC_2174

The Monkey Head: a round H-alpha region with dark ridges on its edge, around the star cluster NGC 2175.

- H-alpha first, with OIII and SII for contrast in the middle.

## NGC 281
Sources: https://en.wikipedia.org/wiki/NGC_281

A bright H-alpha region with dark lanes, several small dark globules, and the cluster IC 1590.

- Works well with a dual-band filter, or with SII, H-alpha and OIII.
- The globules stand out against the glow: a longer focal length helps.

## NGC 3199
Sources: https://en.wikipedia.org/wiki/NGC_3199

A crescent of gas near the hot Wolf-Rayet star WR 18.

- Take both H-alpha and OIII: gas this close to such a hot star can shine in both. A dual-band filter does the job too.

## NGC 6188
Sources: https://en.wikipedia.org/wiki/NGC_6188

A dark wall of dust edged with glowing gas, facing the cluster NGC 6193.

- H-alpha, OIII and SII for the ridge. RGB adds the blue reflection part lit by the cluster.
- NGC 6164, a small nebula with a faint halo, is 72' away.

## NGC 6164
Sources: https://en.wikipedia.org/wiki/NGC_6164

Looks like a planetary nebula but isn't one: two bright lobes thrown off by the massive star at the center.

- Short exposures for the lobes. The large, faint halo around them needs very long ones, in OIII and H-alpha.

## NGC 6334
Sources: https://en.wikipedia.org/wiki/NGC_6334

The Cat's Paw lies behind a lot of dust, which dims its blue-green light more than its red.

- H-alpha is by far the strongest. OIII needs much more exposure for a weak result.
- Low from northern sites: image it near the meridian.
- NGC 6357 is 2.1° away, for a very wide field.

## NGC 6357
Sources: https://en.wikipedia.org/wiki/NGC_6357

A region of gas shells and dark dust around the cluster Pismis 24.

- H-alpha first. The brightest part is small, the faint shells around it are wide.
- Low from northern sites: image it near the meridian.
- The Cat's Paw, NGC 6334, is 2.1° away.

## NGC 7822
Sources: https://en.wikipedia.org/wiki/NGC_7822

Very large. Pillars of dust and gas face the hot stars of the cluster Berkeley 59.

- H-alpha for the full extent, SII and OIII for the area around the pillars.
- Far north, so northern sites can work on it for most of the night.

## Sh 2-1
Sources: https://en.wikipedia.org/wiki/Sh_2-1

Glowing gas and reflecting dust together, around the bright star Pi Scorpii.

- RGB records the blue dust. H-alpha records the gas, which is faint.
- Pi Scorpii is inside the nebula: watch for halos.

## Sh 2-101
Sources: https://en.wikipedia.org/wiki/Sh_2-101

The Tulip, in a field full of faint H-alpha.

- H-alpha first. Long exposures bring up the gas around it as well.
- The black hole system Cygnus X-1 is about 25' away. Its star, magnitude 8.9, fits in the same frame.

## Sh 2-106
Sources: https://en.wikipedia.org/wiki/Sh_2-106

Two lobes on either side of a young star, hidden behind dust. Part of the light is reflected.

- Tiny: it needs a long focal length and steady air.
- Broadband works here as well as H-alpha.

## Sh 2-114
Sources: https://en.wikipedia.org/wiki/Sh_2-114

Very faint wisps with no clear source.

- H-alpha, with a long total exposure.

## Sh 2-119
Sources: https://en.wikipedia.org/wiki/Sh_2-119

Large and faint, crossed by dust lanes, around the star 68 Cygni.

- H-alpha shows the shell and lets the dust lanes stand out against it.
- Needs a wide field.

## Sh 2-126
Sources: https://en.wikipedia.org/wiki/Sh_2-126, https://apod.nasa.gov/apod/ap250910.html

Very large and very faint, lit by the star 10 Lacertae.

- H-alpha, a short focal length and a long total exposure.
- The blue dust of the Gecko Nebula, LBN 437, lies near its edge.

## LBN 437
Sources: https://arxiv.org/abs/0811.0443

A dusty cloud with blue reflection at its tip, on the edge of the large, faint H-alpha nebula Sh 2-126.

- Broadband under a dark, moonless sky for the dust.
- Add H-alpha for the red background.

## Sh 2-132
Sources: https://en.wikipedia.org/wiki/Sh_2-132

Lit by hot stars that include two Wolf-Rayet stars, and crossed by several dark clouds.

- H-alpha shows the dark clouds best. Take OIII too, for the gas nearest the hot stars.

## Sh 2-155
Sources: https://en.wikipedia.org/wiki/Sh_2-155

The Cave: glowing gas, reflecting dust and a dark cloud side by side, all of it faint.

- H-alpha for the bright rim. Broadband under a dark sky for the brown dust and blue patches.
- A dual-band filter alone loses the dust, which is half of the picture.

## NGC 7538
Sources: https://en.wikipedia.org/wiki/NGC_7538


- H-alpha first. It is small, so it suits a longer focal length.
- The Bubble Nebula, NGC 7635, is 54' away for a wide field.

## Sh 2-170
Sources: https://en.wikipedia.org/wiki/Sh_2-170

A faint, round H-alpha region, like a small Rosette.

- H-alpha. Expect little in the other lines.

## NGC 1624
Sources: https://en.wikipedia.org/wiki/NGC_1624

The cluster is only part of it: it sits in the small nebula Sh 2-212.

- H-alpha or a dual-band filter for the nebula, short RGB exposures for the stars.

## Sh 2-261
Sources: https://en.wikipedia.org/wiki/Sh_2-261

Lower's Nebula: H-alpha, SII and OIII all present, with the OIII near its star HD 41997.

- H-alpha shows most of it. It is faint, so allow a long total exposure.

## Sh 2-27
Sources: https://en.wikipedia.org/wiki/Sh_2-27

A huge, faint round glow about 10° across, around the star Zeta Ophiuchi.

- H-alpha, with a camera lens.
- Zeta Ophiuchi, magnitude 2.6, is inside it: watch for halos.

## Sh 2-157
Sources: https://astronomy.com/observing/deep-sky-dreams-sharpless-2-157

The Lobster Claw: a large, faint, broken ring that includes the Wolf-Rayet star WR 157.

- H-alpha shows the claw. OIII shows up inside the ring.
- The Bubble Nebula, NGC 7635, is 79' away and can share a wide field.

## Sh 2-235
Sources: https://arxiv.org/abs/1911.04551

The brightest of a close group of four nebulae: Sh 2-231, 2-232, 2-233 and 2-235.

- H-alpha. Sh 2-232, larger and fainter, is 25' away: frame the group.

## Sh 2-232
Sources: https://arxiv.org/abs/1106.0081

The largest and faintest of a group of four. The much brighter Sh 2-235 is 25' away.

- H-alpha, with a long total exposure.

## Sh 2-245
Sources: https://en.wikipedia.org/wiki/Eridanus_Loop

Among the largest nebulae in the sky, and one of the faintest: a long hooked arc.

- H-alpha only, with a camera lens and a very long total exposure.

## LBN 449
Sources: https://arxiv.org/abs/1407.4617, https://apod.nasa.gov/apod/ap221012.html

The Squid: a very faint blue shape found only in 2011, inside the red nebula Sh 2-129.

- OIII, and nearly nothing else shows it. Plan a very long total exposure over several moonless nights.
- H-alpha records Sh 2-129 around it, and needs far less time.

## NGC 2467
Sources: https://en.wikipedia.org/wiki/NGC_2467

Several groups of stars and gas clouds at different distances, in one line of sight.

- H-alpha for the gas. Short RGB exposures keep the colors of the stars in it.

## NGC 6820
Sources: https://en.wikipedia.org/wiki/NGC_6820_and_NGC_6823

A faint cloud with pillars around the cluster NGC 6823. It is much larger than the listed size.

- H-alpha first. OIII and SII add color near the cluster.
- The Dumbbell, M 27, is 4° away.

## NGC 6823
Sources: https://en.wikipedia.org/wiki/NGC_6820_and_NGC_6823

The cluster is easy in RGB. The nebula around it, with its pillars, is much fainter.

- Add H-alpha for the nebula. It spreads far outside the listed size.

## IC 348
Sources: https://en.wikipedia.org/wiki/IC_348

A young cluster still wrapped in blue, reflecting dust.

- Broadband under a dark sky.
- The bright star Omicron Persei is just to the north: watch for halos.
- NGC 1333 is 3.4° away, along the same dusty cloud.

## NGC 2070
Sources: https://en.wikipedia.org/wiki/Tarantula_Nebula

Bright enough to show from a city, though it is in another galaxy.

- Strong in OIII as well as H-alpha.
- Short exposures for the core and its cluster, long ones for the legs, which reach far outside the listed size.

## NGC 7380
Sources: https://en.wikipedia.org/wiki/NGC_7380

The Wizard: a cluster in a nebula that is hard to see by eye and easy with a filter.

- H-alpha shows the outline, OIII the area around the stars. A dual-band filter works well.

## Sh 2-3
Sources: https://en.wikipedia.org/wiki/RCW_120

A small, sharp ring of H-alpha around one hot star.

- H-alpha. Dust hides much of the blue-green light.
- Low from northern sites: image it near the meridian.

## NGC 3576
Sources: https://en.wikipedia.org/wiki/NGC_3576

A bright emission nebula with NGC 3603, a separate one, 27' away.

- H-alpha, or a dual-band filter, with both nebulae in the frame.

## NGC 3603
Sources: https://en.wikipedia.org/wiki/NGC_3603

A very dense, very bright cluster inside a nebula.

- Short exposures for the cluster, long narrowband for the gas.
- NGC 3576 is 27' away, in the same field.

## NGC 346
Sources: https://en.wikipedia.org/wiki/NGC_346

A cluster in the middle of the brightest nebula of the Small Magellanic Cloud.

- H-alpha or a dual-band filter for the nebula, which a plain RGB picture shows weakly.

## NGC 602
Sources: https://en.wikipedia.org/wiki/NGC_602

A young cluster in the wing of the Small Magellanic Cloud, with ridges of gas and dust around it.

- H-alpha for the gas. It is small: use a long focal length.

## IC 2944
Sources: https://en.wikipedia.org/wiki/IC_2944

A large H-alpha field around the star Lambda Centauri, with small dark globules near its middle.

- H-alpha as the background sets off the globules, which need a long focal length.
- Lambda Centauri, magnitude 3.1, is in the field: watch for halos.

## WR 134
Sources: https://en.wikipedia.org/wiki/WR_134

A faint bubble blown by a Wolf-Rayet star.

- Take OIII as well as H-alpha: faint H-alpha fills much of Cygnus, and OIII separates the bubble from it.
- Allow a long total exposure.

## NGC 6193
Sources: https://en.wikipedia.org/wiki/NGC_6193

The cluster that lights the nebula NGC 6188, 14' away.

- Frame the two together: short RGB for the stars, narrowband for the ridge.

## NGC 2023
Sources: https://en.wikipedia.org/wiki/NGC_2023

One of the largest reflection nebulae, around the star HD 37903, with some glowing gas in it too.

- Broadband for the blue dust. H-alpha for the red field behind it.
- The Horsehead, B 33, is 16' away: they belong in one frame.

## NGC 2071
Sources: https://en.wikipedia.org/wiki/NGC_2071

A smaller companion of M 78, 14' away, in the same dusty cloud.

- Broadband under a dark sky, with M 78 in the frame.

## NGC 1788
Sources: https://en.wikipedia.org/wiki/NGC_1788

Reflecting dust, with a sharp edge on its southwest side where the dark cloud LDN 1616 begins.

- Broadband under a dark sky. Leave room for the dark cloud, which is part of the picture.

## NGC 1999
Sources: https://en.wikipedia.org/wiki/NGC_1999

A small bright nebula lit by the star V380 Orionis, with a black patch in the middle.

- Small: use a long focal length, and keep the exposures short enough not to fill in the patch.
- M 42 is 81' away.

## NGC 2170
Sources: https://en.wikipedia.org/wiki/NGC_2170

A small, bright patch in a much wider dusty field.

- Broadband under a dark sky: this is reflected starlight, and a narrowband filter blocks nearly all of it.

## NGC 7129
Sources: https://en.wikipedia.org/wiki/NGC_7129

A young cluster wrapped in the reflecting dust it was born in.

- Broadband under a dark sky.
- The old cluster NGC 7142 is 24' away, in the same field.

## NGC 7142
Sources: https://en.wikipedia.org/wiki/NGC_7142

An old, faint cluster dimmed by dust, 24' from the reflection nebula NGC 7129.

- Broadband, with both in the frame.

## IC 2220
Sources: https://en.wikipedia.org/wiki/IC_2220

Dust thrown off by a red giant star, and lit by it. It looks yellowish where most such nebulae are blue.

- Broadband.
- The star, about magnitude 6.5, sits in the middle: many short exposures keep it under control.

## NGC 1432
Sources: https://en.wikipedia.org/wiki/Maia_Nebula, https://en.wikipedia.org/wiki/Pleiades

The dust around Maia, magnitude 3.9, one of the bright Pleiades.

- Broadband under a dark, moonless sky. A narrowband filter removes it.
- Watch for halos: the bright stars of M 45 fill the field.

## NGC 1435
Sources: https://en.wikipedia.org/wiki/Merope_Nebula

The brightest dust in the Pleiades, streaked and blue, around the star Merope.

- Broadband under a dark, moonless sky. A narrowband filter removes it.
- The tiny, much brighter knot IC 349 is only about 30" from Merope itself.

## IC 349
Sources: https://en.wikipedia.org/wiki/IC_349

A tiny bright knot of dust only about 30" from Merope, and lost in its glare in most pictures.

- Very short exposures, a long focal length and steady air. Placing Merope just off the frame can help.

## IC 2631
Sources: https://en.wikipedia.org/wiki/IC_2631

A bright reflection nebula in the dusty Chamaeleon clouds, lit by one young star.

- Broadband under a dark, moonless sky.

## NGC 6589
Sources: https://en.wikipedia.org/wiki/NGC_6589, VizieR J/A+A/399/141

One of two small blue reflection nebulae, with NGC 6590, beside the red nebula IC 1284.

- RGB records the color contrast. A dual-band filter keeps only the red.
- Some sources list it as an emission nebula as well as a reflection nebula.

## IC 1284
Sources: https://en.wikipedia.org/wiki/IC_1284

Red glowing gas with two blue reflection nebulae, NGC 6589 and NGC 6590, on its edge.

- RGB, with H-alpha added for the red. A dual-band filter alone loses the blue pair.

## IC 4603
Sources: https://apod.nasa.gov/apod/ap240611.html

Blue dust in one of the most colorful fields in the sky, close to Rho Ophiuchi and Antares.

- Broadband under a dark, moonless sky, with a short focal length for the full range of colors.
- Low from northern sites: image it near the meridian.

## IC 4606
Sources: https://apod.nasa.gov/apod/ap240611.html, https://apod.nasa.gov/apod/ap060714.html

Dust lit by the red supergiant Antares, so it is yellow-red where most reflection nebulae are blue.

- Broadband under a dark, moonless sky.
- Antares, magnitude 1, is in the middle: watch for halos and internal reflections, and use short exposures for it.
- The globular cluster M 4 is 79' away.

## IC 4605
Sources: https://apod.nasa.gov/apod/ap240611.html

A blue reflection nebula south of the Rho Ophiuchi clouds, worth including in their wide field.

- Broadband under a dark, moonless sky.

## IC 4601
Sources: https://apod.nasa.gov/apod/ap090521.html

A blue reflection nebula around a pair of stars, near the larger IC 4592.

- Broadband under a dark, moonless sky. IC 4592 is 2° away.

## IC 447
Sources: https://en.wikipedia.org/wiki/IC_447, VizieR J/A+A/399/141

A reflection nebula lit by several hot stars, at one end of a long strand of dust.

- Broadband under a dark sky, with room for the dust.
- Some sources list it as an emission nebula as well as a reflection nebula.

## Sh 2-136
Sources: https://apod.nasa.gov/apod/ap201026.html

The Ghost: in the Sharpless list, but it is starlight on dust and not glowing gas.

- Broadband under a dark, moonless sky. An H-alpha or dual-band filter blocks nearly all of it.
- The Iris Nebula, NGC 7023, is 83' away.

## vdB 152
Sources: https://apod.nasa.gov/apod/ap190907.html, https://apod.nasa.gov/apod/ap221115.html

A faint blue glow at the tip of the long dark nebula B 175.

- Broadband under a dark, moonless sky, framed with the dark cloud.
- A faint red filament of a supernova remnant crosses the field: H-alpha brings it out.

## LDN 1217
Sources: https://apod.nasa.gov/apod/ap190907.html

A long dark nebula with the blue reflection nebula vdB 152 at its tip, 30' from its center.

- Broadband under a dark, moonless sky, with both in the frame.

## LDN 43
Sources: https://apod.nasa.gov/apod/ap260709.html, https://apod.nasa.gov/apod/ap251030.html

A dark cloud shaped like a bat, with young stars lighting it from inside.

- Broadband under a dark, moonless sky. H-alpha adds a faint red glow.

## LDN 1251
Sources: https://apod.nasa.gov/apod/ap250710.html, https://apod.nasa.gov/apod/ap190531.html

Dust away from the Milky Way's rich star fields, so it shows as a faint brown cloud and not as a black shape.

- Broadband under a dark, moonless sky, with a long total exposure.

## B 228
Sources: https://apod.nasa.gov/apod/ap180726.html

A long dark cloud against a rich star background.

- Broadband under a dark, moonless sky, with a short focal length.

## LDN 935
Sources: https://en.wikipedia.org/wiki/North_America_Nebula, https://en.wikipedia.org/wiki/Pelican_Nebula

The dark cloud that shapes the North America and Pelican nebulae: the "Gulf of Mexico".

- Unusually for a dark nebula, H-alpha works well, because glowing gas lies behind it.
- Broadband adds the brown of the dust itself.

## B 59
Sources: https://en.wikipedia.org/wiki/Barnard_59

The mouthpiece end of the Pipe Nebula, with stars forming inside it.

- Broadband under a dark, moonless sky. The rich star field behind it makes the outline.

## B 78
Sources: https://en.wikipedia.org/wiki/Pipe_Nebula

The bowl of the Pipe Nebula, large enough to see with the naked eye.

- Broadband under a dark, moonless sky, with a camera lens to take in the whole Pipe.

## B 68
Sources: https://en.wikipedia.org/wiki/Barnard_68

Small and completely opaque: no star shows through its middle.

- Broadband with a longer focal length than most dark nebulae need.
- The Snake, B 72, is 15' away: take both.

## B 72
Sources: https://en.wikipedia.org/wiki/Barnard_72

The Snake: a thin S-shaped lane against dense star fields.

- Broadband under a dark, moonless sky. B 68 is 15' away.

## B 142
Sources: https://en.wikipedia.org/wiki/Barnard_142, https://en.wikipedia.org/wiki/Barnard_143

Half of the dark "E", with B 143, 13' away, against a rich field of stars.

- Broadband. Frame the pair. Altair is a few degrees away: keep it well off the frame.

## B 86
Sources: https://en.wikipedia.org/wiki/NGC_6520

A small black patch right beside the bright cluster NGC 6520, 6' away.

- Broadband, with both in the frame. The dense star field behind it gives strong contrast.

## NGC 6520
Sources: https://en.wikipedia.org/wiki/NGC_6520

A bright young cluster beside the dark nebula B 86, 6' away.

- Broadband, with both in the frame.

## C 99
Sources: https://en.wikipedia.org/wiki/Coalsack_Nebula

The most prominent dark nebula in the sky, seen by the naked eye next to the Southern Cross.

- Broadband with a camera lens. A telescope sees only a part of it with no edges.

## IC 1396A
Sources: https://en.wikipedia.org/wiki/Elephant%27s_Trunk_Nebula

The dark column with a bright rim inside the large nebula IC 1396.

- H-alpha shows the rim, SII follows it, and OIII lights the background: a classic target for all three.
- RGB adds the brown dust of the trunk.

## M 76
Sources: https://en.wikipedia.org/wiki/Little_Dumbbell_Nebula, VizieR J/MNRAS/431/2 (M 76), VizieR V/84 (M 76)

A bright central bar, which is a ring seen edge-on, with a fainter lobe opening on each side.

- Short exposures show the bar. The lobes need much longer ones.
- Strong in OIII, H-alpha and nitrogen alike, so every narrowband filter gives a result.

## Abell 21
Sources: https://en.wikipedia.org/wiki/Medusa_Nebula, VizieR J/MNRAS/431/2 (Abell 21)

Large, with a very low surface brightness.

- H-alpha first, then OIII. A dual-band filter gives both.
- Its nitrogen light is about twice its H-alpha: a very narrow H-alpha filter can miss it.

## Abell 31
Sources: https://en.wikipedia.org/wiki/Abell_31, VizieR J/MNRAS/431/2 (Abell 31)

Blue OIII in the middle, with a red H-alpha rim on one side: the two colors make the picture.

- Take both filters. In H-alpha it is about ten times fainter than the Medusa, so allow a long total exposure.

## Abell 33
Sources: https://en.wikipedia.org/wiki/Abell_33, VizieR J/MNRAS/431/2 (Abell 33)

A faint, nearly perfect blue disk that glows mostly in OIII.

- OIII first. H-alpha adds little.
- An unrelated bright star, HD 83535, sits on its edge and makes the "diamond ring": watch for halos.

## JnEr 1
Sources: https://en.wikipedia.org/wiki/Jones-Emberson_1, VizieR J/MNRAS/431/2 (JnEr 1)

Large, with a low surface brightness.

- Take H-alpha and OIII, or a dual-band filter, with a long total exposure.

## Jn 1
Sources: VizieR V/84 (Jn 1), VizieR J/MNRAS/431/2 (Jn 1), https://noirlab.edu/public/images/noao-jones1/

Large and very faint, brightest along two opposite sides.

- OIII first: it is nearly four times as strong as H-alpha.

## Sh 2-216
Sources: https://en.wikipedia.org/wiki/Sh_2-216

Among the nearest planetary nebulae, and so the largest in the sky: more than three times the Moon's width.

- H-alpha with a short focal length. It is extremely faint, so plan several nights.

## Sh 2-188
Sources: https://en.wikipedia.org/wiki/Sh_2-188

A broken ring, bright on the southwest side where it plows into the gas ahead of it.

- H-alpha for the bright arc. The faint far side needs a long total exposure.

## Sh 2-68
Sources: https://en.wikipedia.org/wiki/Sh_2-68, https://arxiv.org/abs/0910.2200

Faint, with an OIII core around a blue star that sits off center.

- Take both OIII and H-alpha.
- Some sources classify it as a planetary nebula.

## PuWe 1
Sources: https://en.wikipedia.org/wiki/PuWe_1

Very large for a planetary nebula, and very faint.

- Narrowband only, with a long total exposure and a wide enough field: it is about 20' across.

## MWP 1
Sources: https://en.wikipedia.org/wiki/MWP_1, VizieR J/MNRAS/431/2 (MWP 1)

A faint two-sided shell of arcs and filaments.

- In H-alpha it is over ten times fainter than the Medusa. Allow several nights, with OIII as well.

## LoTr 5
Sources: https://en.wikipedia.org/wiki/LoTr_5

Large, very faint, and almost purely OIII.

- OIII over a long total exposure. H-alpha records very little.
- It shares its part of the sky with the galaxy NGC 4725, 73' away.

## Abell 39
Sources: https://en.wikipedia.org/wiki/Abell_39, VizieR J/MNRAS/431/2 (Abell 39)

A thin, almost perfectly round bubble, a little brighter on its eastern edge.

- OIII first. It is faint, and small enough to suit a long focal length.

## Abell 7
Sources: VizieR J/MNRAS/431/2 (Abell 7)

Large, round and very faint.

- H-alpha and OIII both, with a long total exposure: in H-alpha it is about ten times fainter than the Medusa.

## Abell 74
Sources: VizieR J/MNRAS/431/2 (Abell 74)

Large, and among the faintest planetary nebulae listed: about 25 times fainter than the Medusa in H-alpha.

- Narrowband, a short focal ratio and several nights.

## EGB 6
Sources: VizieR V/84 (EGB 6), VizieR J/MNRAS/431/2 (EGB 6)

Large and extremely faint: about 30 times fainter than the Medusa in H-alpha.

- OIII first, at about twice the strength of its H-alpha. Plan several nights.

## WeDe 1
Sources: VizieR J/MNRAS/431/2 (WeDe 1)

Large and very faint. Its red light is mostly nitrogen, at about four times its H-alpha.

- Use an H-alpha or dual-band filter wide enough to pass the nitrogen beside H-alpha, or an NII filter.

## Sh 2-78
Sources: VizieR J/MNRAS/431/2 (Sh 2-78)

Large and very faint. Its red light is mostly nitrogen, at about four times its H-alpha.

- A very narrow H-alpha filter misses most of it. One that also passes nitrogen is a better choice.

## HDW 3
Sources: VizieR J/MNRAS/431/2 (HDW 3)

One of the faintest planetary nebulae listed: about 100 times fainter than the Medusa in H-alpha.

- A target for a very dark sky, narrowband filters and many nights.

## We 2-34
Sources: VizieR J/MNRAS/431/2 (We 2-34)

Extremely faint, with red light that is mostly nitrogen.

- Pick a filter that passes the nitrogen beside H-alpha, and plan many nights.

## FP J1824-0319
Sources: VizieR J/MNRAS/431/2 (FP J1824-0319)

Half a degree across, and about 50 times fainter than the Medusa in H-alpha.

- A dark sky, narrowband filters and many nights.

## PFP 1
Sources: VizieR J/MNRAS/431/2 (PFP 1)

A large round bubble, about 40 times fainter than the Medusa in H-alpha.

- Narrowband under a dark sky, over many nights.

## KjPn 8
Sources: VizieR V/84 (KjPn 8)


- Its red light is mostly nitrogen, at more than three times its H-alpha: use a filter that passes both. OIII is weaker.

## Abell 24
Sources: VizieR V/84 (Abell 24), VizieR J/MNRAS/431/2 (Abell 24)

A nitrogen nebula: that light is about seven times as strong as its H-alpha.

- A very narrow H-alpha filter loses most of it. Use one wide enough to pass nitrogen, or an NII filter.
- OIII is weak.

## Abell 29
Sources: VizieR V/84 (Abell 29)

A nitrogen nebula: that light is about six times as strong as its H-alpha.

- Use a filter wide enough to pass the nitrogen beside H-alpha, or an NII filter.

## Abell 38
Sources: VizieR J/MNRAS/431/2 (Abell 38)

Nearly all its red light is nitrogen, about eleven times its H-alpha.

- An NII filter, or an H-alpha or dual-band filter wide enough to pass nitrogen. A very narrow H-alpha filter shows almost nothing.

## Abell 45
Sources: VizieR J/MNRAS/431/2 (Abell 45)

Very faint, with red light that is mostly nitrogen, at about five times its H-alpha.

- Use a filter that passes the nitrogen beside H-alpha, and a long total exposure.

## Abell 13
Sources: VizieR J/MNRAS/431/2 (Abell 13)

Faint, with red light that is mostly nitrogen, at over three times its H-alpha.

- Use a filter that passes the nitrogen beside H-alpha.

## Sh 2-71
Sources: VizieR J/MNRAS/431/2 (Sh 2-71)

An irregular shape whose red light is mostly nitrogen, at about five times its H-alpha.

- An H-alpha filter that also passes nitrogen, or a dual-band filter, shows far more than a very narrow one.

## Sh 2-116
Sources: VizieR V/84 (Abell 71)

Its red light is mostly nitrogen, at about three times its H-alpha. OIII is weaker.

- Use a filter that passes the nitrogen beside H-alpha.

## PN M 1-41
Sources: VizieR V/84 (M 1-41), VizieR J/MNRAS/431/2 (M 1-41)

Its red light is mostly nitrogen, at about five times its H-alpha.

- Use a filter that passes both. OIII is about as strong as H-alpha.

## Abell 79
Sources: VizieR V/84 (Abell 79)

Rich in three lines at once: OIII, nitrogen and SII are all stronger than its H-alpha.

- One of the few planetary nebulae where SII is well worth taking. Use an H-alpha filter that also passes nitrogen.

## NGC 2899
Sources: VizieR V/84 (NGC 2899), VizieR J/MNRAS/431/2 (NGC 2899)

OIII is about twice its H-alpha, and nitrogen nearly four times.

- Take OIII, and an H-alpha filter that also passes nitrogen. SII is strong enough to be worth taking.

## NGC 6302
Sources: https://en.wikipedia.org/wiki/NGC_6302, VizieR V/84 (NGC 6302), VizieR J/MNRAS/431/2 (NGC 6302)

Very bright, with two torn lobes.

- Short exposures for the middle, long narrowband ones for the ends of the lobes.
- Its nitrogen light is nearly three times its H-alpha, and OIII is strong too.
- Low from northern sites: image it near the meridian.

## NGC 6445
Sources: https://en.wikipedia.org/wiki/NGC_6445, VizieR V/84 (NGC 6445), VizieR J/MNRAS/431/2 (NGC 6445)

A small bright ring with much fainter lobes, and the outer part shines mostly in nitrogen.

- OIII for the ring, a filter that passes nitrogen for the outside.
- The globular cluster NGC 6440 is 22' away, in the same field.

## NGC 5189
Sources: https://en.wikipedia.org/wiki/NGC_5189, VizieR V/84 (NGC 5189), VizieR J/MNRAS/431/2 (NGC 5189)

An S shape full of knots, like a small barred galaxy.

- OIII first, at about four times its H-alpha. The knots stand out in the red light.

## NGC 2818
Sources: https://en.wikipedia.org/wiki/NGC_2818, VizieR V/84 (NGC 2818), VizieR J/MNRAS/431/2 (NGC 2818)

Two-sided, in line with a loose star cluster.

- OIII is the strongest, and nitrogen is more than twice its H-alpha. RGB adds the cluster.

## NGC 6563
Sources: VizieR V/84 (NGC 6563), VizieR J/MNRAS/431/2 (NGC 6563)


- Both OIII and nitrogen are over three times its H-alpha. Use an H-alpha filter that also passes nitrogen.

## NGC 3132
Sources: https://en.wikipedia.org/wiki/NGC_3132, VizieR V/84 (NGC 3132), VizieR J/MNRAS/431/2 (NGC 3132)

Bright, with OIII and nitrogen each about three times its H-alpha.

- The magnitude 10 star inside is not the one that lights it. The hot star is a faint one right beside it, seen only with short exposures and steady air.

## NGC 3699
Sources: VizieR V/84 (NGC 3699), VizieR J/MNRAS/431/2 (NGC 3699)

OIII and nitrogen are both far stronger than its H-alpha.

- OIII first, then an H-alpha filter that also passes nitrogen.

## NGC 5844
Sources: VizieR V/84 (NGC 5844), VizieR J/MNRAS/431/2 (NGC 5844)

Its red light is mostly nitrogen, at about five times its H-alpha.

- Use a filter that passes both. OIII is strong as well.

## K 4-5
Sources: VizieR V/84 (K 4-5), VizieR J/MNRAS/431/2 (K 4-5)

Nitrogen and OIII are each about three to four times its H-alpha.

- OIII, and an H-alpha filter that also passes nitrogen.

## PN M 1-28
Sources: VizieR V/84 (M 1-28), VizieR J/MNRAS/431/2 (M 1-28)

Its red light is mostly nitrogen, at more than five times its H-alpha.

- Use a filter that passes the nitrogen beside H-alpha.

## NGC 6781
Sources: https://en.wikipedia.org/wiki/NGC_6781, VizieR J/MNRAS/431/2 (NGC 6781)

A barrel seen nearly end-on, so it looks round.

- Its nitrogen light is nearly three times its H-alpha: use a filter that passes both. OIII is worth taking too.

## NGC 7048
Sources: VizieR V/84 (NGC 7048)

OIII is more than twice its H-alpha, and nitrogen about twice.

- OIII first, then an H-alpha filter that also passes nitrogen.

## NGC 6072
Sources: VizieR V/84 (NGC 6072), VizieR J/MNRAS/431/2 (NGC 6072)

OIII and nitrogen are both about twice its H-alpha.

- A dual-band filter records all of it.

## IC 4406
Sources: https://en.wikipedia.org/wiki/IC_4406, VizieR V/84 (IC 4406), VizieR J/MNRAS/431/2 (IC 4406)

A ring seen from the side, so it looks nearly rectangular, with dust clouds across it.

- OIII is about three times its H-alpha. The dust needs a long focal length and steady air.

## NGC 1360
Sources: https://en.wikipedia.org/wiki/NGC_1360, VizieR V/84 (NGC 1360), VizieR J/MNRAS/431/2 (NGC 1360)

A large, smooth oval that shines mostly in OIII, with next to no nitrogen.

- OIII first. H-alpha adds a weak red tint.
- The galaxy NGC 1398 is 81' away, for a wide field.

## NGC 246
Sources: https://en.wikipedia.org/wiki/NGC_246, VizieR V/84 (NGC 246), VizieR J/MNRAS/431/2 (NGC 246)

Large. OIII is more than twice its H-alpha, with no nitrogen.

- OIII first, or a dual-band filter.
- The galaxy NGC 255 is 26' away.

## IC 5148
Sources: https://en.wikipedia.org/wiki/IC_5148, VizieR V/84 (IC 5148), VizieR J/MNRAS/431/2 (IC 5148)

A clear ring, stronger in OIII than in H-alpha.

- OIII first. Lambda Gruis is about 1° away: keep it off the frame.

## IC 1295
Sources: VizieR V/84 (IC 1295), VizieR J/MNRAS/431/2 (IC 1295)

OIII is more than four times its H-alpha, so it looks green-blue.

- OIII first. The globular cluster NGC 6712 is 23' away: frame them together.

## NGC 6712
Sources: https://en.wikipedia.org/wiki/NGC_6712


- Frame it with the planetary nebula IC 1295, 23' away. RGB for the cluster, OIII for the nebula.

## Abell 61
Sources: VizieR V/84 (Abell 61), VizieR J/MNRAS/431/2 (Abell 61)

A faint, round shell, stronger in OIII than in H-alpha.

- OIII first, with a long total exposure.

## Abell 66
Sources: VizieR V/84 (Abell 66), VizieR J/MNRAS/431/2 (Abell 66)

OIII is more than twice its H-alpha.

- OIII first. It is about three times fainter than the Medusa.

## Abell 6
Sources: VizieR V/84 (Abell 6)


- OIII first, at more than twice its H-alpha. An H-alpha filter that also passes nitrogen gets the most red light.

## Abell 65
Sources: VizieR V/84 (Abell 65), VizieR J/MNRAS/431/2 (Abell 65)


- OIII and H-alpha are both worth taking. There is little nitrogen, so any H-alpha filter will do.

## Abell 16
Sources: VizieR V/84 (Abell 16), VizieR J/MNRAS/431/2 (Abell 16)

A faint disk with about equal OIII and H-alpha.

- A dual-band filter suits it, with a long total exposure.

## Abell 22
Sources: VizieR V/84 (Abell 22), VizieR J/MNRAS/431/2 (Abell 22)

OIII is about twice its H-alpha, and its nitrogen nearly as strong.

- OIII, and an H-alpha filter that also passes nitrogen.

## Abell 36
Sources: https://en.wikipedia.org/wiki/Abell_36, VizieR J/MNRAS/431/2 (Abell 36)

Faint streaks around a fairly bright central star, with no nitrogen.

- OIII and H-alpha are about equal: a dual-band filter suits it.

## Abell 43
Sources: VizieR V/84 (Abell 43), VizieR J/MNRAS/431/2 (Abell 43)


- OIII first, at nearly twice its H-alpha. It has no nitrogen, so any H-alpha filter will do.

## Abell 20
Sources: VizieR V/84 (Abell 20), VizieR J/MNRAS/431/2 (Abell 20)


- OIII first. It has no nitrogen, so even the narrowest H-alpha filter loses nothing.

## Abell 62
Sources: VizieR V/84 (Abell 62), VizieR J/MNRAS/431/2 (Abell 62)


- Its nitrogen is about twice its H-alpha, and OIII about equal to it: use a dual-band filter, or an H-alpha filter that also passes nitrogen.

## Abell 82
Sources: VizieR V/84 (Abell 82), VizieR J/MNRAS/431/2 (Abell 82)


- About equal in OIII and H-alpha. A dual-band filter suits it.

## Abell 70
Sources: https://en.wikipedia.org/wiki/Abell_70

A small, faint OIII ring with an unrelated edge-on galaxy showing through its northern rim, like a diamond on a ring.

- OIII for the ring, broadband for the galaxy, and a long focal length for both.

## Abell 78
Sources: https://en.wikipedia.org/wiki/Abell_78

Small, with inner knots around the star that hold almost no hydrogen, and a fainter hydrogen halo.

- OIII for the inside, H-alpha for the halo. A long focal length.

## Abell 30
Sources: https://en.wikipedia.org/wiki/Abell_30

A faint round shell with tiny knots close to the central star.

- OIII shows the knots, and H-alpha doesn't. They need a long focal length and steady air.

## NGC 7094
Sources: VizieR V/84 (NGC 7094), VizieR J/MNRAS/431/2 (NGC 7094)

A faint round shell. The globular cluster M 15 is 1.8° away.

- OIII first. It has no nitrogen, so any H-alpha filter will do.

## NGC 7139
Sources: VizieR V/84 (NGC 7139)


- OIII first, at nearly twice its H-alpha. It is faint: allow a long total exposure.

## HaWe 10
Sources: VizieR V/84 (HaWe 10), VizieR J/MNRAS/431/2 (HaWe 10)


- OIII first, at about three times its H-alpha. It is very faint.

## SaWe 3
Sources: VizieR V/84 (SaWe 3), VizieR J/MNRAS/431/2 (SaWe 3)

Its red light is mostly nitrogen, at about six times its H-alpha.

- Use a filter that passes the nitrogen beside H-alpha.

## NGC 2438
Sources: https://en.wikipedia.org/wiki/NGC_2438, VizieR V/84 (NGC 2438), VizieR J/MNRAS/431/2 (NGC 2438)

A planetary nebula that only happens to lie in line with the cluster M 46, 5' from its center.

- RGB for the cluster, and OIII to lift the nebula out of the stars.
- A fainter halo, 130" across, surrounds the ring: only long OIII exposures show it.

## M 46
Sources: https://en.wikipedia.org/wiki/Messier_46

A rich cluster with the planetary nebula NGC 2438 in front of it, 5' from the center.

- RGB, with some OIII or dual-band exposures added for the nebula.
- The very different, brighter cluster M 47 is 77' away.

## NGC 2371
Sources: https://en.wikipedia.org/wiki/NGC_2371-2

Two facing lobes, which were once listed as two nebulae.

- OIII first. Small: use a long focal length.

## NGC 2392
Sources: https://en.wikipedia.org/wiki/Eskimo_Nebula, VizieR V/84 (NGC 2392)

A bright inner shell inside a wide, streaked outer one.

- Many short exposures keep the inner detail. OIII is more than three times its H-alpha.
- Small: use a long focal length and steady air.

## NGC 7009
Sources: https://en.wikipedia.org/wiki/Saturn_Nebula, VizieR J/MNRAS/431/2 (NGC 7009)

Very bright and small, with two thin "handles" and a faint halo.

- Many short exposures for the body and handles, with a long focal length. Long OIII exposures for the halo.

## NGC 7662
Sources: https://en.wikipedia.org/wiki/NGC_7662

A small bright double shell inside a halo 134" across that is far fainter.

- Take two sets: very short exposures for the shells, long OIII ones for the halo.

## NGC 6826
Sources: https://en.wikipedia.org/wiki/NGC_6826

Small and bright, with two bright spots on opposite sides of its shell.

- Very short exposures: its star and inner shell burn out quickly. A long focal length.

## NGC 40
Sources: https://en.wikipedia.org/wiki/NGC_40, VizieR V/84 (NGC 40)

Barrel-shaped, small and bright.

- H-alpha, with a filter that also passes nitrogen, which is about as strong here.
- Far north: up for most of the night from northern sites.

## NGC 7027
Sources: https://en.wikipedia.org/wiki/NGC_7027

One of the brightest planetary nebulae, and one of the smallest.

- Very short exposures, the longest focal length you have, and steady air. At a short one it is only a star.

## NGC 6572
Sources: https://en.wikipedia.org/wiki/NGC_6572

Very bright and tiny.

- Very short exposures and a long focal length. At a short one it is only a green-blue star.

## IC 418
Sources: https://en.wikipedia.org/wiki/IC_418

Tiny and bright: red nitrogen outside, hydrogen inside it, a trace of blue oxygen.

- Very short exposures and a long focal length. Unusually, H-alpha matters more than OIII here.

## IC 3568
Sources: https://en.wikipedia.org/wiki/IC_3568

Tiny, bright and round, with a faint halo.

- Very short exposures, a long focal length and steady air.

## NGC 6751
Sources: https://en.wikipedia.org/wiki/NGC_6751

A small bright bubble with two halos, the outer one extremely faint and broken.

- Short exposures for the bubble, long H-alpha and OIII ones for the halos.

## NGC 1501
Sources: https://en.wikipedia.org/wiki/NGC_1501, VizieR V/84 (NGC 1501)


- OIII and H-alpha are about equal: a dual-band filter suits it.
- Kemble's Cascade and the cluster NGC 1502 are 85' away, for a wide field.

## NGC 1535
Sources: VizieR V/84 (NGC 1535), VizieR J/MNRAS/431/2 (NGC 1535)


- Small and bright, and OIII is more than four times its H-alpha. Short exposures for the inner ring, longer ones for the fainter outer disk.

## NGC 2346
Sources: https://en.wikipedia.org/wiki/NGC_2346, VizieR V/84 (NGC 2346)

Two lobes, like a butterfly.

- OIII first, at more than four times its H-alpha. An H-alpha filter that also passes nitrogen gets more of its red light.

## NGC 4361
Sources: VizieR J/MNRAS/431/2 (NGC 4361)


- OIII and H-alpha are about equal, and it has no nitrogen: any dual-band filter will do.

## NGC 6337
Sources: https://en.wikipedia.org/wiki/NGC_6337, VizieR V/84 (NGC 6337), VizieR J/MNRAS/431/2 (NGC 6337)

A nearly transparent ring full of field stars.

- H-alpha for the ring, OIII for the glow. Short RGB exposures keep the star colors inside it.
- Low from northern sites: image it near the meridian.

## NGC 6369
Sources: VizieR V/84 (NGC 6369), VizieR J/MNRAS/431/2 (NGC 6369)

Reddened by dust, which weakens its OIII more than its H-alpha.

- H-alpha is worth as much time as OIII here. Small: use a long focal length.
- The dark Snake Nebula, B 72, is 80' away, for a wide field.

## NGC 6818
Sources: VizieR V/84 (NGC 6818), VizieR J/MNRAS/431/2 (NGC 6818)


- Small and bright. OIII is about five times its H-alpha. Short exposures and a long focal length.
- The dwarf galaxy NGC 6822 is 41' away.

## NGC 6905
Sources: VizieR V/84 (NGC 6905)


- OIII first, at about three times its H-alpha. It has almost no nitrogen.

## NGC 6765
Sources: VizieR V/84 (NGC 6765)


- OIII first, at about four times its H-alpha.

## NGC 4071
Sources: VizieR V/84 (NGC 4071), VizieR J/MNRAS/431/2 (NGC 4071)


- OIII first, at nearly three times its H-alpha. Use an H-alpha filter that also passes nitrogen.

## NGC 3195
Sources: VizieR V/84 (NGC 3195), VizieR J/MNRAS/431/2 (NGC 3195)


- OIII is about twice its H-alpha, and nitrogen a little stronger than it. A dual-band filter records all three.

## IC 972
Sources: VizieR V/84 (IC 972), VizieR J/MNRAS/431/2 (IC 972)


- OIII first, at about three times its H-alpha.

## Abell 48
Sources: VizieR V/84 (Abell 48)

Heavily dimmed by dust, which leaves almost no OIII.

- H-alpha only.

## IC 289
Sources: https://en.wikipedia.org/wiki/IC_289, VizieR V/84 (IC 289)


- H-alpha is a little stronger than OIII, unlike most, and there is no nitrogen. A dual-band filter suits it.

## WeBo 1
Sources: https://en.wikipedia.org/wiki/WeBo_1

A thin, faint ring seen at a slant, like a small smoke ring.

- Narrowband and a long focal length. The Heart Nebula is 57' away.

## SNR G065.3+05.7
Sources: VizieR VII/297 (G065.3+05.7), https://en.wikipedia.org/wiki/SNR_G65.3%2B5.7

A huge ring of thin filaments, over 4° across.

- OIII first, then H-alpha. Very faint: a short focal length and a long total exposure, or a mosaic.

## SNR G156.2+05.7
Sources: VizieR VII/297 (G156.2+05.7)

A ring of thin filaments, nearly 2° across.

- H-alpha, with a wide field and a very long total exposure.

## SNR G179.0+02.6
Sources: VizieR VII/297 (G179.0+02.6)

A nearly complete shell, over 1° across and very faint.

- H-alpha with a wide field, over several nights.

## SNR G159.6+07.3
Sources: VizieR VII/297 (G159.6+07.3)

A very faint shell some 4° across.

- H-alpha with a camera lens, over many nights.

## SNR G070.0-21.5
Sources: VizieR VII/297 (G070.0-21.5)

A shell of filaments over 5° across, well away from the Milky Way.

- H-alpha and OIII with a camera lens, over many nights.

## SNR G116.6-26.1
Sources: VizieR VII/297 (G116.6-26.1)

About 4° across. Only faint filaments of it show in visible light.

- H-alpha and OIII with a camera lens, over many nights under a dark sky.

## SNR G107.0+09.0
Sources: VizieR VII/297 (G107.0+09.0)

About 3° across, with very faint filaments.

- H-alpha with a short focal length, over many nights.

## SNR G213.0-00.6
Sources: VizieR VII/297 (G213.0-00.6)

A shell of filaments more than 2° across, in a part of the sky full of other H-alpha.

- H-alpha and OIII with a short focal length: OIII helps tell the filaments from the gas around them.

## SNR G343.0-06.0
Sources: VizieR VII/297 (G343.0-06.0)

A shell of filaments about 4° across.

- H-alpha and OIII with a short focal length, or a mosaic of its brighter parts.

## SNR G082.2+05.3
Sources: VizieR VII/297 (G082.2+05.3)

Fine filaments mixed with ordinary H-alpha gas along the Cygnus Milky Way.

- OIII separates the supernova remnant from the hydrogen around it. Take it as well as H-alpha.

## SNR G089.0+04.7
Sources: VizieR VII/297 (G089.0+04.7)

Filaments and patches spread over 2°.

- H-alpha and SII, with a wide field and a very long total exposure.

## SNR G069.0+02.7
Sources: VizieR VII/297 (G069.0+02.7)

Only parts of it show: a small patch near the center, and filaments to the southwest and far northeast.

- H-alpha and OIII, with a long total exposure.

## SNR G078.2+02.1
Sources: VizieR VII/297 (G078.2+02.1)

Faint filaments behind the bright gas of the Gamma Cygni region, which hides most of them.

- H-alpha shows mainly the foreground gas. OIII and SII are the better chance of telling the remnant apart.
- Gamma Cygni, magnitude 2.2, is in the field: watch for halos.

## SNR G119.5+10.2
Sources: VizieR VII/297 (G119.5+10.2)

A faint, diffuse remnant about 1.5° across, far north.

- OIII and H-alpha, with a wide field and a very long total exposure.
- The planetary nebula NGC 40 is 32' away.

## SNR G132.7+01.3
Sources: VizieR VII/297 (G132.7+01.3)

A complete shell of filaments right beside the Heart Nebula, 2.2° away.

- H-alpha, and OIII or SII to tell the shell from the Heart's own gas.

## SNR G126.2+01.6
Sources: VizieR VII/297 (G126.2+01.6)

Over 1° across, but the filaments are mostly on its western side: frame that part.

- H-alpha and OIII, with a long total exposure.

## SNR G182.4+04.3
Sources: VizieR VII/297 (G182.4+04.3)


- H-alpha, with a very long total exposure. The south and northwest are the brighter parts.

## SNR G109.1-01.0
Sources: VizieR VII/297 (G109.1-01.0)

Only faint filaments show in visible light.

- H-alpha and SII, with a long total exposure.

## SNR G111.7-02.1
Sources: https://en.wikipedia.org/wiki/Cassiopeia_A, VizieR VII/297 (G111.7-02.1)

Very bright in radio, but dust leaves only small knots and thin filaments in visible light.

- OIII and SII bring out the knots. Use a long focal length and a long total exposure.

## SNR G120.1+01.4
Sources: https://en.wikipedia.org/wiki/Tycho%27s_Supernova, VizieR VII/297 (G120.1+01.4)

What is left of the supernova of 1572. Only faint wisps show.

- H-alpha with a long focal length and many hours. Don't expect a shell.

## SNR G004.5+06.8
Sources: https://en.wikipedia.org/wiki/Kepler%27s_Supernova, VizieR VII/297 (G004.5+06.8)

What is left of the supernova of 1604: a few faint filaments, only 3' across.

- H-alpha with a long focal length and many hours.

## SNR G130.7+03.1
Sources: VizieR VII/297 (G130.7+03.1)

Only faint filaments show in visible light.

- H-alpha and OIII with a long focal length and many hours.

## SNR G327.6+14.6
Sources: https://en.wikipedia.org/wiki/SN_1006, VizieR VII/297 (G327.6+14.6)

What is left of the supernova of 1006, half a degree across.

- H-alpha shows a thin, very faint arc on the northwest side, and little else.

## SNR G292.0+01.8
Sources: https://en.wikipedia.org/wiki/SNR_G292.0%2B01.8, VizieR VII/297 (G292.0+01.8)

Its visible light is oxygen and neon from the star itself, with no hydrogen.

- OIII. H-alpha doesn't show the remnant.

## SNR G260.4-03.4
Sources: https://en.wikipedia.org/wiki/Puppis_A, VizieR VII/297 (G260.4-03.4)

Wisps and patches about 1° across, in line with the larger Vela remnant.

- OIII and H-alpha, or a dual-band filter, with a wide field.

## SNR G263.9-03.3
Sources: VizieR VII/297 (G263.9-03.3)

Far larger than most fields of view, and full of fine filaments.

- OIII and H-alpha differ from place to place: take both. Use a camera lens, or a mosaic.
- NGC 2736, the Pencil, is one of its brightest pieces.

## SNR G315.4-02.3
Sources: VizieR VII/297 (G315.4-02.3)

Bright filaments on part of a wide, faint shell.

- H-alpha first. SII also suits gas that a shock has heated.

## SNR G320.4-01.2
Sources: VizieR VII/297 (G320.4-01.2)

What shows in visible light is the nebula RCW 89, on its northwest side.

- H-alpha, with the frame moved northwest of the listed center.

## SNR G205.5+00.5
Sources: VizieR VII/297 (G205.5+00.5)

A ring of filaments nearly 4° across, between the Rosette and the Cone.

- H-alpha with a camera lens. The Rosette, NGC 2237, is 2.5° from its center: include it.

## SNR G296.5+10.0
Sources: VizieR VII/297 (G296.5+10.0)


- Large and very faint in visible light. OIII and H-alpha, with a wide field and many nights.

## RCW 103
Sources: VizieR VII/297 (G332.4-00.4)

Small, and bright for a supernova remnant, with the best filaments on the southeast side.

- H-alpha and SII with a long focal length.

## SNR G039.7-02.0
Sources: https://en.wikipedia.org/wiki/SS_433

Shaped by the jets of the star system SS 433 inside it. Little of it shows in visible light.

- OIII and H-alpha, over many nights, with a wide field.

## Sh 2-221
Sources: VizieR VII/297 (G160.9+02.6)

An incomplete shell about 2° across, and very faint.

- H-alpha, with a wide field and a long total exposure. SII helps, as in most supernova remnants.

## Sh 2-224
Sources: VizieR VII/297 (G166.0+04.3)

A nearly complete ring with an odd, lopsided shape.

- H-alpha, and SII, which is strong in most supernova remnants. Allow several nights.

## NGC 6979
Sources: https://en.wikipedia.org/wiki/Cygnus_Loop

Pickering's Triangle: a fainter fan of filaments between the two bright halves of the Veil.

- OIII and H-alpha each show different strands. It needs more time than the East or West Veil.
- It spreads much farther south than the listed size.

## IC 1340
Sources: https://en.wikipedia.org/wiki/Cygnus_Loop

The southern end of the East Veil, where its filaments fan out.

- OIII and H-alpha each show different strands: a dual-band filter suits it.
- NGC 6995 is 17' away: frame both.

## Sh 2-103
Sources: https://en.wikipedia.org/wiki/Cygnus_Loop

The whole Veil, about 3° across.

- OIII and H-alpha, or a dual-band filter, with a short focal length. With a longer one, make a mosaic.

## NGC 2736
Sources: https://en.wikipedia.org/wiki/Pencil_Nebula

A long, thin, bright piece of the huge Vela supernova remnant.

- Take both OIII and H-alpha, or use a dual-band filter.
- Turn the camera so that its length runs along the frame.

## M 51
Sources: https://en.wikipedia.org/wiki/Whirlpool_Galaxy, VizieR J/ApJS/178/247 (NGC 5194)

Two galaxies in contact, with a wide, faint halo of stars pulled out of them, mostly around the smaller one, NGC 5195.

- Broadband under a dark sky for the halo. It needs far more time than the spiral arms.
- H-alpha adds red knots all along the arms, and is worth a few hours.

## M 101
Sources: https://en.wikipedia.org/wiki/Pinwheel_Galaxy, VizieR J/ApJS/178/247 (NGC 5457)

Large, face-on and low in surface brightness, with several clouds of gas so big that they have NGC numbers of their own.

- Broadband under a dark sky, with a long total exposure.
- H-alpha brings out the gas clouds in the arms and is well worth adding.
- The companion NGC 5474 is 44' away.

## M 83
Sources: https://en.wikipedia.org/wiki/Messier_83, VizieR J/ApJS/178/247 (NGC 5236)


- H-alpha adds strongly: clouds of newborn stars line the arms.
- Low from northern sites: image it near the meridian.

## M 63
Sources: https://en.wikipedia.org/wiki/Messier_63

Many short, patchy arms, with faint loops of stars far outside the bright disk.

- Broadband under a dark sky, with a long total exposure for the loops. H-alpha adds only a little.

## M 64
Sources: https://en.wikipedia.org/wiki/Black_Eye_Galaxy, VizieR J/ApJS/178/247 (NGC 4826)

The dark band of dust near the core is the subject.

- Broadband with a long focal length. Keep some exposures short enough for the bright core beside the dust. H-alpha adds little.

## M 65
Sources: https://en.wikipedia.org/wiki/Messier_65

One of the Leo Triplet, with M 66 19' away and NGC 3628.

- Broadband, with all three in the frame.

## M 66
Sources: https://en.wikipedia.org/wiki/Messier_66, VizieR J/ApJS/178/247 (NGC 3627)

One of the Leo Triplet: M 65 is 19' away, and NGC 3628 36'.

- Broadband, with all three in the frame. H-alpha adds some knots here, but hardly any in the other two.

## NGC 3628
Sources: https://en.wikipedia.org/wiki/NGC_3628, VizieR J/ApJS/178/247 (NGC 3628)

Edge-on, with a wide dust band, and a very faint tail of stars that reaches far to the east.

- Broadband under a dark, moonless sky. The tail needs a very long total exposure, and room on that side.
- M 66 is 36' away. H-alpha adds little.

## M 74
Sources: https://en.wikipedia.org/wiki/Messier_74, VizieR J/ApJS/178/247 (NGC 628)

Face-on, with one of the lowest surface brightnesses in Messier's list.

- Broadband under a dark sky, with a long total exposure.
- H-alpha adds well: gas clouds dot both arms.

## M 77
Sources: https://en.wikipedia.org/wiki/Messier_77

A very bright core in a much fainter disk with an outer ring.

- Two sets of broadband exposures: short for the core, long for the ring.
- NGC 1055, edge-on, is 31' away.

## NGC 1055
Sources: https://en.wikipedia.org/wiki/NGC_1055

Close to edge-on, with a wide, knotty lane of dust across its bulge.

- Broadband. M 77 is 31' away: a natural pair for one frame.

## M 84
Sources: https://en.wikipedia.org/wiki/Messier_84, https://en.wikipedia.org/wiki/Markarian%27s_Chain

The western end of Markarian's Chain, with M 86 17' away.

- Broadband with a wide field: the whole chain of galaxies is the picture.

## M 86
Sources: https://en.wikipedia.org/wiki/Messier_86, https://en.wikipedia.org/wiki/Markarian%27s_Chain

In the thick of Markarian's Chain, with M 84 17' and NGC 4438 23' away.

- Broadband with a wide field for the chain.
- Very faint H-alpha strands join it to NGC 4438: a project for many hours.

## NGC 4438
Sources: https://en.wikipedia.org/wiki/NGC_4438, https://en.wikipedia.org/wiki/Markarian%27s_Chain

With NGC 4435, the pair called the Eyes: 5' apart. This is the bent one.

- Broadband. Very faint H-alpha strands reach toward M 86, 23' away.

## M 85
Sources: https://en.wikipedia.org/wiki/Messier_85

A smooth galaxy with faint shells and ripples around it.

- Broadband under a dark sky, with a long total exposure for the ripples.
- NGC 4394, a barred spiral, is 8' away.

## M 89
Sources: https://en.wikipedia.org/wiki/Messier_89

Almost perfectly round, inside faint shells and a jet of stars.

- Broadband under a dark sky, with a very long total exposure for the shells.
- M 90 is 40' away.

## M 90
Sources: https://en.wikipedia.org/wiki/Messier_90


- Broadband. M 89 is 40' away, in the same field. Its gas has been stripped away, so H-alpha adds little outside the center.

## M 58
Sources: https://en.wikipedia.org/wiki/Messier_58


- Broadband, with a wide enough field for M 59 and M 60 to the east: M 59 is 64' away.

## M 60
Sources: https://en.wikipedia.org/wiki/Messier_60

Overlaps the spiral NGC 4647, 2.5' away.

- Broadband with a long focal length for the pair. M 59 is 24' away for a wider field.

## M 61
Sources: https://en.wikipedia.org/wiki/Messier_61

Face-on, small and full of star formation.

- H-alpha adds red knots along the arms. Use a longer focal length.

## M 94
Sources: https://en.wikipedia.org/wiki/Messier_94, VizieR J/ApJS/178/247 (NGC 4736)

A bright inner ring of new stars, about 70" across, inside a far fainter outer ring about 10' wide.

- Short exposures for the inside, a long total one under a dark sky for the outer ring.
- H-alpha sits almost only in the inner ring.

## M 95
Sources: https://en.wikipedia.org/wiki/Messier_95, VizieR J/ApJS/178/247 (NGC 3351)


- Broadband with a wide field: M 96 is 41' away, and M 105 lies beyond it.

## M 96
Sources: https://en.wikipedia.org/wiki/Messier_96, VizieR J/ApJS/178/247 (NGC 3368)


- Broadband with a wide field: M 95 is 41' away, and M 105 48'. H-alpha adds very little.

## M 105
Sources: https://en.wikipedia.org/wiki/Messier_105

One of a tight trio, with NGC 3384 8' and NGC 3389 10' away.

- Broadband, with all three in the frame.

## M 98
Sources: https://en.wikipedia.org/wiki/Messier_98


- Broadband. M 99 is 79' away. Frame both.

## M 100
Sources: https://en.wikipedia.org/wiki/Messier_100

Face-on with two clear arms, and several small galaxies nearby.

- Broadband under a dark sky, with some H-alpha for the arms.

## M 102
Sources: https://en.wikipedia.org/wiki/NGC_5866

Edge-on, with a razor-thin dust lane.

- Broadband with a long focal length and steady air, or the lane blurs away.
- The much larger edge-on NGC 5907 is 86' away.

## M 104
Sources: https://en.wikipedia.org/wiki/Sombrero_Galaxy, VizieR J/ApJS/178/247 (NGC 4594)

Edge-on, with a dark dust lane across a big, bright bulge.

- Broadband. Keep some exposures short enough for the core. H-alpha adds nothing useful.

## M 108
Sources: https://en.wikipedia.org/wiki/Messier_108

Nearly edge-on and patchy with dust.

- Broadband, with the Owl Nebula, M 97, 48' away. Add OIII for the Owl.

## M 109
Sources: https://en.wikipedia.org/wiki/Messier_109


- Broadband. Gamma Ursae Majoris, magnitude 2.4, is close by to the northwest: watch for halos.

## M 32
Sources: https://en.wikipedia.org/wiki/Messier_32

A small, bright companion right against M 31, 24' from its center.

- Broadband. Its core burns out quickly: keep some short exposures.

## M 110
Sources: https://en.wikipedia.org/wiki/Messier_110

A large, soft companion of M 31, 36' from its center, with small dust patches near its core.

- Broadband under a dark sky: its outer part is faint.

## NGC 206
Sources: https://en.wikipedia.org/wiki/NGC_206

Not a galaxy or a cluster, but a cloud of bright blue stars in an arm of M 31.

- Broadband with a long focal length. H-alpha adds red gas clouds in the arm around it.

## NGC 604
Sources: https://en.wikipedia.org/wiki/NGC_604

A giant gas cloud in the galaxy M 33, 12' from its center.

- H-alpha first, and OIII is worth trying. It is bright enough for a long focal length.

## NGC 253
Sources: https://en.wikipedia.org/wiki/Sculptor_Galaxy, VizieR J/ApJS/178/247 (NGC 253)

Large, bright and dusty, tilted close to edge-on.

- Broadband for the dust. H-alpha adds some knots in the disk.
- The globular cluster NGC 288 is 1.8° away, for a wide field.

## NGC 288
Sources: https://en.wikipedia.org/wiki/NGC_288

A loose globular cluster, 1.8° from the galaxy NGC 253.

- Broadband, with a wide field for the two together.

## NGC 55
Sources: https://en.wikipedia.org/wiki/NGC_55, VizieR J/ApJS/178/247 (NGC 55)

A long, lopsided, nearly edge-on galaxy.

- H-alpha is strong here, nearly twice M 51 relative to its starlight.

## NGC 300
Sources: https://en.wikipedia.org/wiki/NGC_300, VizieR J/ApJS/178/247 (NGC 300)

Face-on, and low in surface brightness for its magnitude.

- Broadband under a dark sky. H-alpha picks out gas clouds all over the disk.

## NGC 247
Sources: https://en.wikipedia.org/wiki/NGC_247


- Low in surface brightness: broadband under a dark sky, with a long total exposure.

## NGC 1569
Sources: https://en.wikipedia.org/wiki/NGC_1569, VizieR J/ApJS/178/247 (NGC 1569)

A tiny galaxy with a burst of star formation that blows out bubbles and strands of hydrogen.

- One of the strongest galaxies in the sky in H-alpha for its size. H-alpha matters more here than RGB.
- Use a long focal length.

## NGC 4449
Sources: https://en.wikipedia.org/wiki/NGC_4449, VizieR J/ApJS/178/247 (NGC 4449)

A small irregular galaxy making stars everywhere at once.

- Very strong in H-alpha, about three times M 51 relative to its starlight. OIII is worth trying too.

## NGC 4214
Sources: https://en.wikipedia.org/wiki/NGC_4214, VizieR J/ApJS/178/247 (NGC 4214)

An irregular galaxy with a burst of star formation.

- Very strong in H-alpha, about three times M 51 relative to its starlight, mostly near the middle.

## NGC 4490
Sources: https://en.wikipedia.org/wiki/NGC_4490, VizieR J/ApJS/178/247 (NGC 4490)

The Cocoon, pulled out of shape by its small companion NGC 4485, 3' away.

- Both are very strong in H-alpha, including the trail of knots between them.

## NGC 4631
Sources: https://en.wikipedia.org/wiki/NGC_4631, VizieR J/ApJS/178/247 (NGC 4631)

The Whale: a long edge-on galaxy, with tiny NGC 4627 just above it.

- H-alpha adds a line of red clouds all along the disk.
- The Hockey Stick, NGC 4656, is 32' away: frame both.

## NGC 4656 NED01
Sources: https://en.wikipedia.org/wiki/NGC_4656_and_NGC_4657, VizieR J/ApJS/178/247 (NGC 4656)

The bent "Hockey Stick", low in surface brightness except at its bright end.

- Very strong in H-alpha, about five times M 51 relative to its starlight.
- The Whale, NGC 4631, is 32' away.

## NGC 2403
Sources: https://en.wikipedia.org/wiki/NGC_2403, VizieR J/ApJS/178/247 (NGC 2403)

Like a smaller, more distant M 33, with many gas clouds in its arms.

- H-alpha adds strongly, and is worth several hours.

## NGC 2366
Sources: https://en.wikipedia.org/wiki/NGC_2366, VizieR J/ApJS/178/247 (NGC 2366)

A dim dwarf with one giant gas cloud, Markarian 71.

- One of the strongest galaxies in H-alpha for its starlight. OIII is worth trying on the big cloud.

## NGC 5253
Sources: https://en.wikipedia.org/wiki/NGC_5253, VizieR J/ApJS/178/247 (NGC 5253)

A small, bright galaxy with a burst of star formation in the middle.

- H-alpha is very strong.

## NGC 4861
Sources: https://en.wikipedia.org/wiki/NGC_4861, VizieR J/A+A/414/23 (NGC 4861)

A faint streak of a galaxy with one brilliant gas cloud at its end.

- H-alpha and OIII, with a long focal length: the cloud outshines the rest.

## NGC 1313
Sources: https://en.wikipedia.org/wiki/NGC_1313, VizieR J/ApJS/178/247 (NGC 1313)

Ragged and full of star formation, with patches far outside the main body.

- H-alpha adds strongly, more so than in M 51.

## NGC 2835
Sources: https://en.wikipedia.org/wiki/NGC_2835, VizieR J/ApJS/178/247 (NGC 2835)


- H-alpha is very strong here, over three times M 51 relative to its starlight, all along the arms.

## NGC 1073
Sources: https://en.wikipedia.org/wiki/NGC_1073, VizieR J/A+A/414/23 (NGC 1073)

A face-on barred spiral with loose arms and a low surface brightness.

- Broadband under a dark sky. H-alpha adds strongly in the arms.

## NGC 3239
Sources: https://en.wikipedia.org/wiki/NGC_3239, VizieR J/ApJS/178/247 (NGC 3239)

An irregular galaxy, thought to be two merged ones.

- Very strong in H-alpha, about three times M 51 relative to its starlight.

## NGC 3432
Sources: https://en.wikipedia.org/wiki/NGC_3432, VizieR J/ApJS/178/247 (NGC 3432)

Edge-on, disturbed by a dwarf companion at its southwest end.

- Very strong in H-alpha, about three times M 51 relative to its starlight.

## NGC 3310
Sources: https://en.wikipedia.org/wiki/NGC_3310, VizieR J/A+A/414/23 (NGC 3310)

Small, with a tight ring of new stars around its core.

- H-alpha is very strong, but small: use a long focal length.

## NGC 1705
Sources: https://en.wikipedia.org/wiki/NGC_1705, VizieR J/ApJS/178/247 (NGC 1705)

A tiny galaxy with one brilliant star cluster.

- H-alpha is very strong and spreads outside the starlight. Use a long focal length.

## IC 10
Sources: https://en.wikipedia.org/wiki/IC_10, VizieR J/ApJS/178/247 (IC 10)

A nearby dwarf making stars fast, seen through the dust of our own Milky Way.

- H-alpha is the way in: it is very strong here, and passes the dust better than blue light.

## IC 2574
Sources: https://en.wikipedia.org/wiki/IC_2574, VizieR J/ApJS/178/247 (IC 2574)

Coddington's Nebula: a ragged dwarf of very low surface brightness.

- Broadband under a dark sky. H-alpha adds well.

## NGC 5204
Sources: VizieR J/ApJS/178/247 (NGC 5204)


- Small and irregular, but very strong in H-alpha: nearly three times M 51 relative to its starlight.

## NGC 7741
Sources: https://en.wikipedia.org/wiki/NGC_7741, VizieR J/A+A/414/23 (NGC 7741)


- H-alpha adds strongly, along the bar as well as the arms.

## NGC 4088
Sources: VizieR J/A+A/414/23 (NGC 4088)


- H-alpha adds strongly in its lopsided arms.

## NGC 3621
Sources: https://en.wikipedia.org/wiki/NGC_3621, VizieR J/ApJS/178/247 (NGC 3621)


- H-alpha adds strongly, about twice M 51 relative to its starlight.

## NGC 7793
Sources: https://en.wikipedia.org/wiki/NGC_7793, VizieR J/ApJS/178/247 (NGC 7793)

Short, broken arms full of small gas clouds.

- H-alpha adds strongly all over the disk.

## NGC 4559
Sources: https://en.wikipedia.org/wiki/NGC_4559

Tilted, with a fairly high rate of star formation.

- RGB, with some H-alpha for the knots in its disk.

## NGC 4244
Sources: https://en.wikipedia.org/wiki/NGC_4244

A long, thin, edge-on galaxy without much of a bulge.

- Broadband under a dark sky. NGC 4214 is 1.5° away, for a wide field.

## NGC 4236
Sources: https://en.wikipedia.org/wiki/NGC_4236, VizieR J/ApJS/178/247 (NGC 4236)

Large, but very low in surface brightness.

- Broadband under a dark sky, with a long total exposure. H-alpha shows its few bright gas clouds.

## NGC 6822
Sources: https://en.wikipedia.org/wiki/NGC_6822

Barnard's Galaxy: a dim nearby dwarf with a row of gas clouds, some of them ring-shaped.

- Take H-alpha and OIII as well as RGB: the gas clouds are the best part.
- The planetary nebula NGC 6818 is 41' away.

## NGC 6503
Sources: https://en.wikipedia.org/wiki/NGC_6503


- Alone in an almost empty field, so it suits a long focal length. Broadband, with some H-alpha.

## NGC 925
Sources: https://en.wikipedia.org/wiki/NGC_925, VizieR J/ApJS/178/247 (NGC 925)


- Low in surface brightness. Broadband under a dark sky, with H-alpha for the gas clouds of its loose arms.

## NGC 1156
Sources: https://en.wikipedia.org/wiki/NGC_1156

A small irregular galaxy making new stars.

- RGB and H-alpha, with a long focal length.

## NGC 4395
Sources: https://en.wikipedia.org/wiki/NGC_4395, VizieR J/ApJS/178/247 (NGC 4395)

Very low in surface brightness: only its brightest knots are easy.

- Broadband under a dark sky, with a long total exposure. The knots are gas clouds, so H-alpha adds well.

## NGC 2976
Sources: https://en.wikipedia.org/wiki/NGC_2976, VizieR J/ApJS/178/247 (NGC 2976)

Two bright gas clouds, one at each end.

- H-alpha shows both ends. M 81 is 83' away.

## NGC 3077
Sources: https://en.wikipedia.org/wiki/NGC_3077, VizieR J/ApJS/178/247 (NGC 3077)

A disturbed companion of M 81, 46' away, with dark wisps of dust.

- Include it in a wide frame of M 81 and M 82. H-alpha shows gas around its center.

## NGC 2146
Sources: https://en.wikipedia.org/wiki/NGC_2146, VizieR J/A+A/414/23 (NGC 2146)

Bent, with a dust arm across its core and a burst of star formation.

- Broadband for the dust, H-alpha for the core. Far north: up most of the night from northern sites.

## NGC 4038
Sources: https://en.wikipedia.org/wiki/Antennae_Galaxies

Two galaxies colliding, with two long, very faint tails that give the Antennae their name.

- H-alpha shows new stars in the bright bodies.
- The tails are far larger than the listed size: broadband under a dark sky, a long total exposure, and room for them.

## NGC 4676A
Sources: https://en.wikipedia.org/wiki/Mice_Galaxies

Two small galaxies in a collision, one with a long straight tail.

- Broadband with a long focal length. The tails need a long total exposure.

## NGC 5907
Sources: https://en.wikipedia.org/wiki/NGC_5907

Very thin and edge-on, with extremely faint loops of stars far around it.

- Broadband. The galaxy is easy. The loops are a project for many hours under a very dark sky.

## NGC 4013
Sources: https://en.wikipedia.org/wiki/NGC_4013

Edge-on, with a faint loop of stars around it.

- Broadband. The loop needs a very long total exposure under a dark sky.

## NGC 4651
Sources: https://en.wikipedia.org/wiki/NGC_4651

The Umbrella: a normal spiral with a faint straight spike of stars that ends in an arc.

- Broadband under a dark sky, with a long total exposure for the umbrella.

## NGC 474
Sources: https://en.wikipedia.org/wiki/NGC_474

A round galaxy wrapped in faint shells and tails that reach far outside its listed size.

- Broadband under a dark, moonless sky, with a very long total exposure.

## NGC 3923
Sources: https://en.wikipedia.org/wiki/NGC_3923

An elliptical galaxy with more shells of stars around it than any other known.

- Broadband under a dark sky, with a very long total exposure for the shells.

## NGC 1316
Sources: https://en.wikipedia.org/wiki/NGC_1316

Fornax A: a big, smooth galaxy with dust in the middle, and faint ripples and loops outside.

- Short broadband exposures for the dust, very long ones for the loops. NGC 1317 is 6' away.

## NGC 1097
Sources: https://en.wikipedia.org/wiki/NGC_1097

A long-armed barred spiral with a bright ring of new stars around its core and a small companion, NGC 1097A.

- Short exposures keep the ring. H-alpha adds knots in it and in the arms.
- Four straight jets of stars around it are extremely faint: only very long exposures show them.

## NGC 1365
Sources: https://en.wikipedia.org/wiki/NGC_1365

A large barred spiral in the Fornax cluster.

- Broadband, with some H-alpha for the arms. NGC 1399 and the middle of the cluster are 72' away.

## NGC 1399
Sources: https://en.wikipedia.org/wiki/NGC_1399

The middle of the Fornax cluster, with NGC 1404 10' away.

- Broadband with a wide field, for as many of the cluster's galaxies as possible.

## NGC 1300
Sources: https://en.wikipedia.org/wiki/NGC_1300


- The classic barred spiral, seen almost face-on. Broadband with a long focal length, plus some H-alpha for the knots in the arms.

## NGC 1232
Sources: https://en.wikipedia.org/wiki/NGC_1232

A face-on spiral with many arms and a small companion at its edge.

- Broadband under a dark sky, with a longer focal length.

## NGC 1291
Sources: https://en.wikipedia.org/wiki/NGC_1291, VizieR J/ApJS/178/247 (NGC 1291)

A bright center inside a wide, very faint ring.

- Short exposures for the center, a long total one under a dark sky for the ring. H-alpha adds little.

## NGC 1532
Sources: https://en.wikipedia.org/wiki/NGC_1532, https://en.wikipedia.org/wiki/NGC_1531

Edge-on and warped by its small neighbor NGC 1531, 1.6' away, with faint plumes of stars.

- Broadband under a dark sky, with a long total exposure for the plumes.

## NGC 1512
Sources: https://en.wikipedia.org/wiki/NGC_1512

A barred spiral with a bright inner ring, and faint outer arms pulled about by its neighbor NGC 1510.

- Broadband under a dark sky. The outer arms are far larger than the bright part.

## NGC 1808
Sources: https://en.wikipedia.org/wiki/NGC_1808, VizieR J/ApJS/178/247 (NGC 1808)

A burst of star formation in the center, with dark strands of dust rising out of it.

- H-alpha for the center, broadband for the dust. NGC 1792 is 40' away.

## NGC 5128
Sources: https://en.wikipedia.org/wiki/Centaurus_A, VizieR J/ApJS/178/247 (NGC 5128)

A big round galaxy cut by a wide, twisted band of dust.

- Broadband. H-alpha shows new stars along the band.
- Faint jets and shells reach far outside it: a project for a very dark sky and many hours.

## NGC 4945
Sources: https://en.wikipedia.org/wiki/NGC_4945


- Edge-on, large and dusty. Broadband under a dark sky, with some H-alpha.

## NGC 6744
Sources: https://en.wikipedia.org/wiki/NGC_6744, VizieR J/ApJS/178/247 (NGC 6744)

Large, like our own galaxy, with a small companion. It is low in surface brightness.

- Broadband under a dark sky. H-alpha adds only a little.

## NGC 7424
Sources: https://en.wikipedia.org/wiki/NGC_7424


- Face-on and low in surface brightness. Broadband under a dark sky, with some H-alpha.

## NGC 2997
Sources: https://en.wikipedia.org/wiki/NGC_2997


- Broadband, with H-alpha for the bright gas clouds along both arms and around the core.

## NGC 6872
Sources: https://en.wikipedia.org/wiki/NGC_6872

One of the largest spirals known, stretched by its small neighbor IC 4970.

- Broadband with a long focal length. The ends of the arms are faint.

## NGC 2207
Sources: https://en.wikipedia.org/wiki/NGC_2207_and_IC_2163

Two spirals overlapping, only 0.9' apart: like a pair of eyes.

- Broadband with a long focal length, plus some H-alpha.

## NGC 7752
Sources: https://en.wikipedia.org/wiki/NGC_7752_and_NGC_7753

A small galaxy at the end of a bigger one's arm, like a distant M 51.

- Broadband with a long focal length. The faint stars pulled out around them need a long total exposure.

## NGC 7714
Sources: https://en.wikipedia.org/wiki/NGC_7714, VizieR J/A+A/414/23 (NGC 7714)

Pulled out of shape by NGC 7715, 1.8' away.

- H-alpha is very strong, about five times M 51 relative to its starlight. Use a long focal length.

## NGC 5216
Sources: https://en.wikipedia.org/wiki/Keenan%27s_System

Joined to NGC 5218, 4' away, by a thin bridge of stars.

- Broadband with a long focal length and a long total exposure for the bridge.

## NGC 5394
Sources: https://en.wikipedia.org/wiki/NGC_5394, https://en.wikipedia.org/wiki/NGC_5395

Two spirals 1.9' apart, pulling at each other. NGC 5395 is the big one.

- Broadband with a long focal length.

## NGC 5426
Sources: https://en.wikipedia.org/wiki/Arp_271

Two similar spirals joined by a faint bridge.

- Broadband with a long focal length, plus some H-alpha for the knots between them.

## NGC 4567
Sources: https://en.wikipedia.org/wiki/NGC_4567_and_NGC_4568

The Siamese Twins: two spirals overlapping, only 1.4' apart.

- Broadband with a long focal length.

## NGC 4298
Sources: https://en.wikipedia.org/wiki/NGC_4298, https://en.wikipedia.org/wiki/NGC_4302

One spiral nearly face-on and one exactly edge-on, NGC 4302, 2.7' away.

- Broadband with a long focal length: the pair is the picture.

## NGC 4725
Sources: https://en.wikipedia.org/wiki/NGC_4725, https://en.wikipedia.org/wiki/NGC_4747

One big arm in a wide faint ring. NGC 4747, 24' away, has faint plumes.

- Broadband under a dark sky, with both in the frame.

## NGC 4762
Sources: https://en.wikipedia.org/wiki/NGC_4762

Edge-on and very thin, with faint warped ends. NGC 4754 is 10' away.

- Broadband under a dark sky, with a long total exposure for the ends.

## NGC 4216
Sources: https://en.wikipedia.org/wiki/NGC_4216

Nearly edge-on, with NGC 4206 12' and NGC 4222 12' away.

- Broadband under a dark sky. Faint streams of stars around it need many hours.

## NGC 4565
Sources: https://en.wikipedia.org/wiki/NGC_4565

The Needle: the classic edge-on spiral.

- Broadband with a long focal length and steady air for its dust.

## NGC 891
Sources: https://en.wikipedia.org/wiki/NGC_891

Exactly edge-on, with dust threads standing up out of its lane.

- Broadband with a long focal length and steady air for the dust.
- The far galaxy cluster Abell 347 is 40' away, for a wide field.

## NGC 5746
Sources: https://en.wikipedia.org/wiki/NGC_5746

Seen nearly edge-on, much like NGC 4565.

- Broadband with a long focal length. NGC 5740 is 18' away.

## NGC 4217
Sources: https://en.wikipedia.org/wiki/NGC_4217


- Edge-on with fine dust threads: a long focal length. M 106 is 34' away for a wider frame.

## NGC 3718
Sources: https://en.wikipedia.org/wiki/NGC_3718

A twisted S with a thread of dust across its core, and very faint arms.

- Broadband under a dark sky, with a long total exposure.
- NGC 3729 is 12' away, and the tiny, far group Hickson 56 is just to the south.

## NGC 3190
Sources: https://en.wikipedia.org/wiki/NGC_3190, https://en.wikipedia.org/wiki/Hickson_44

The middle of Hickson 44, a tight group of four: NGC 3193 is 6' away, NGC 3185 11' and NGC 3187 5'.

- Broadband, with all four in the frame.

## NGC 3166
Sources: https://en.wikipedia.org/wiki/NGC_3166, https://en.wikipedia.org/wiki/NGC_3169

With NGC 3169, 8' away: two galaxies pulling at each other, with a wide, faint halo around NGC 3169.

- Broadband under a dark sky, with a long total exposure.

## NGC 3227
Sources: https://en.wikipedia.org/wiki/NGC_3227

A spiral touching the elliptical NGC 3226, 2.2' away.

- Broadband with a long focal length.

## NGC 4151
Sources: https://en.wikipedia.org/wiki/NGC_4151, https://en.wikipedia.org/wiki/NGC_4145

A brilliant core in a far fainter disk.

- Short exposures for the core, long ones for the outer arms. NGC 4145 is 29' away.

## NGC 5033
Sources: https://en.wikipedia.org/wiki/NGC_5033, https://en.wikipedia.org/wiki/NGC_5005


- Broadband with a wide field: NGC 5005 is 41' away and a good match.

## NGC 5982
Sources: https://en.wikipedia.org/wiki/NGC_5982, https://en.wikipedia.org/wiki/NGC_5985

The Draco Trio: an elliptical, a face-on spiral (NGC 5985, 7' away) and an edge-on one (NGC 5981, 6').

- Broadband, with all three in the frame.

## NGC 5566
Sources: https://en.wikipedia.org/wiki/NGC_5566

The big one of a close trio with NGC 5560 and NGC 5569.

- Broadband under a dark sky, with all three in the frame.

## NGC 672
Sources: https://en.wikipedia.org/wiki/NGC_672, VizieR J/ApJS/178/247 (NGC 672)

A pair with the dimmer IC 1727, 8' away.

- Broadband under a dark sky, with both in the frame. H-alpha adds well.

## NGC 772
Sources: https://en.wikipedia.org/wiki/NGC_772

One huge outer arm, with the small companion NGC 770 4' away.

- Broadband under a dark sky, with a long total exposure for the faint arms.

## NGC 877
Sources: https://en.wikipedia.org/wiki/NGC_877

With NGC 876, 2.2' away, in a small group.

- Broadband with a long focal length, plus H-alpha for the knots in its arms.

## NGC 660
Sources: https://en.wikipedia.org/wiki/NGC_660

Has a second ring of stars and gas crossing its disk, with pink gas clouds in it.

- Broadband under a dark sky, with H-alpha for the ring.

## NGC 2685
Sources: https://en.wikipedia.org/wiki/NGC_2685

The Helix Galaxy: a spindle with threads of dust and stars wound around it, and a faint outer ring.

- Broadband with a long focal length. The outer ring needs a long total exposure.

## NGC 4650A
Sources: https://en.wikipedia.org/wiki/NGC_4650A

A small spindle inside a ring that runs over its poles.

- Broadband with a long focal length. The ring is faint and blue.

## NGC 3079
Sources: https://en.wikipedia.org/wiki/NGC_3079

Edge-on, with a bubble of gas blown out of its core.

- Broadband. H-alpha adds knots along the disk. The bubble is tiny: a long focal length and steady air.

## NGC 2841
Sources: https://en.wikipedia.org/wiki/NGC_2841


- A smooth disk of many short arms, with little gas. Broadband. H-alpha adds only a little.

## NGC 2903
Sources: https://en.wikipedia.org/wiki/NGC_2903, VizieR J/ApJS/178/247 (NGC 2903)


- Broadband, with H-alpha for new stars along its bar and arms.

## NGC 2683
Sources: https://en.wikipedia.org/wiki/NGC_2683, VizieR J/ApJS/178/247 (NGC 2683)


- Close to edge-on, with dust on one side. Broadband. H-alpha adds little.

## NGC 2655
Sources: https://en.wikipedia.org/wiki/NGC_2655

A smooth galaxy with dust near its core and faint arms pulled out by an old merger.

- Broadband under a dark sky, with a long total exposure.

## NGC 7814
Sources: https://en.wikipedia.org/wiki/NGC_7814

A big smooth bulge cut by a thin dust lane.

- Broadband with a long focal length.

## NGC 7479
Sources: https://en.wikipedia.org/wiki/NGC_7479

A barred spiral with one strong arm.

- Broadband with a long focal length, plus some H-alpha.

## HCG 92
Sources: https://en.wikipedia.org/wiki/Stephan%27s_Quintet, https://en.wikipedia.org/wiki/NGC_7320

Stephan's Quintet: four galaxies pulling at each other, and a fifth, NGC 7320, much nearer, in front of them.

- Broadband with a long focal length. The faint tails need a long total exposure.
- H-alpha filters pass NGC 7320's red gas but not that of the other four, which move away too fast.
- NGC 7331 is 31' away, for a wide field.

## NGC 6027
Sources: https://en.wikipedia.org/wiki/Seyfert%27s_Sextet

Six galaxies packed into a tiny patch, one of them far behind the rest.

- Broadband with the longest focal length you have, and steady air.

## NGC 3314
Sources: https://en.wikipedia.org/wiki/NGC_3314

One spiral exactly in front of another, so the near one's dust shows as a silhouette.

- Broadband with a very long focal length and steady air.

## Abell 2151
Sources: https://en.wikipedia.org/wiki/Hercules_Cluster

A rich galaxy cluster with many spirals, some of them in collision.

- Broadband with a long focal length and a long total exposure: the galaxies are small.

## Abell 1656
Sources: https://en.wikipedia.org/wiki/Coma_Cluster

Two giant galaxies, NGC 4889 and NGC 4874, among many hundreds of smaller ones.

- Broadband under a dark sky, with a long total exposure. Each extra hour shows more galaxies.

## NGC 7252
Sources: https://en.wikipedia.org/wiki/NGC_7252

What two merged galaxies left behind, with faint loops of stars around it.

- Broadband under a dark sky, with a long total exposure for the loops.

## NGC 147
Sources: https://en.wikipedia.org/wiki/NGC_147

A faint dwarf companion of M 31, with NGC 185 58' away.

- Low in surface brightness: broadband under a dark sky, with both in the frame.

## NGC 185
Sources: https://en.wikipedia.org/wiki/NGC_185

A dwarf companion of M 31, brighter than its neighbor NGC 147, 58' away.

- Broadband under a dark sky. Its small dust patches need a long focal length.

## IC 1613
Sources: https://en.wikipedia.org/wiki/IC_1613, VizieR J/ApJS/178/247 (IC 1613)

A nearby dwarf with a very low surface brightness.

- Broadband under a dark, moonless sky. H-alpha adds well: about twice M 51 relative to its starlight.

## IC 5152
Sources: https://en.wikipedia.org/wiki/IC_5152, VizieR J/ApJS/178/247 (IC 5152)

A nearby dwarf with a star of magnitude 7.7 right in front of it.

- Many short exposures keep the star under control. H-alpha adds well.

## IC 2233
Sources: https://en.wikipedia.org/wiki/IC_2233, https://en.wikipedia.org/wiki/NGC_2537

A needle-thin edge-on galaxy, with the Bear's Paw, NGC 2537, 17' away.

- Broadband under a dark sky, with both in the frame.

## NGC 292
Sources: https://en.wikipedia.org/wiki/Small_Magellanic_Cloud, VizieR J/ApJS/178/247 (SMC)


- RGB with a camera lens, plus H-alpha for its gas clouds. The bright globular cluster 47 Tucanae, C 106, is 2.3° from its center.

## M 6
Sources: https://en.wikipedia.org/wiki/Messier_6

One orange star, BM Scorpii, among blue ones.

- RGB with short exposures, so the orange star keeps its color. Milky Way stars crowd the field.

## M 7
Sources: https://en.wikipedia.org/wiki/Messier_7

Large and bright, in front of a dense part of the Milky Way.

- RGB with a wide field and short exposures. Longer ones bring up the Milky Way behind it.

## M 11
Sources: https://en.wikipedia.org/wiki/Messier_11

Very rich and tight, at the edge of a bright patch of the Milky Way.

- RGB. A wide field shows the dark dust around that patch.

## M 15
Sources: https://en.wikipedia.org/wiki/Messier_15

One of the densest cores of any globular cluster.

- Two sets of exposures: short for the core, long for the outer stars.
- The planetary nebula Pease 1 lies inside it, but it is tiny: a test for a very long focal length and an OIII filter.

## M 22
Sources: https://en.wikipedia.org/wiki/Messier_22

Large, bright and loose, in front of the crowded middle of the Milky Way.

- RGB with short exposures: its stars separate easily.

## M 9
Sources: https://en.wikipedia.org/wiki/Messier_9

Beside the dark nebula B 64, which dims the stars on one side.

- Broadband, with enough field to show the edge of the dust.

## M 107
Sources: https://en.wikipedia.org/wiki/Messier_107


- A loose globular cluster: its stars separate easily, even near the middle. RGB.

## M 71
Sources: https://en.wikipedia.org/wiki/Messier_71

So loose that it was long taken for an open cluster, in a rich Milky Way field.

- RGB with a longer focal length.

## M 53
Sources: https://en.wikipedia.org/wiki/Messier_53, https://en.wikipedia.org/wiki/NGC_5053

With the very sparse globular NGC 5053 58' away.

- RGB with both in the frame. NGC 5053 needs the longer total exposure.

## M 80
Sources: https://en.wikipedia.org/wiki/Messier_80


- Small and very dense: a long focal length, with short exposures for the core.

## M 72
Sources: https://en.wikipedia.org/wiki/Messier_72, https://en.wikipedia.org/wiki/Messier_73

A small, distant globular cluster. M 73, 80' away, is only four unrelated stars.

- RGB with a longer focal length.

## M 40
Sources: https://en.wikipedia.org/wiki/Winnecke_4


- Just two stars close together, not a cluster or a nebula. A few short exposures are enough.

## M 73
Sources: https://en.wikipedia.org/wiki/Messier_73


- Only four stars that happen to line up. A few short exposures are enough. M 72 is 80' away.

## M 18
Sources: https://en.wikipedia.org/wiki/Messier_18

A small, sparse cluster between M 17 and M 24.

- Frame it with M 17, 57' away, and add H-alpha for the nebula.

## M 21
Sources: https://en.wikipedia.org/wiki/Messier_21


- Frame it with the Trifid Nebula, M 20, 36' away: broadband, with H-alpha for the nebula.

## M 29
Sources: https://en.wikipedia.org/wiki/Messier_29

A small group of hot stars in the middle of the Cygnus gas.

- RGB for the stars. H-alpha with a wide field shows the red gas of the region around it.

## M 35
Sources: https://en.wikipedia.org/wiki/Messier_35, https://en.wikipedia.org/wiki/NGC_2158

With the much older, far more distant and denser cluster NGC 2158 27' away.

- RGB, with both in the frame. NGC 2158's stars are faint and yellowish.

## M 37
Sources: https://en.wikipedia.org/wiki/Messier_37

The richest of the three Messier clusters in Auriga, with orange stars among the white.

- RGB. Short exposures keep the star colors.

## M 36
Sources: https://en.wikipedia.org/wiki/Messier_36


- RGB with short exposures. M 38 is 2.3° away, for a wide field.

## M 38
Sources: https://en.wikipedia.org/wiki/Messier_38

With the small, distant cluster NGC 1907 33' away.

- RGB, with both in the frame.

## M 41
Sources: https://en.wikipedia.org/wiki/Messier_41

About 4° south of Sirius, with several red giants.

- RGB with short exposures, so the red giants keep their color. Keep Sirius well off the frame.

## M 44
Sources: https://en.wikipedia.org/wiki/Beehive_Cluster

Large, bright and close.

- RGB with a wide field and short exposures. Its orange stars stand out.

## M 47
Sources: https://en.wikipedia.org/wiki/Messier_47

Bright and coarse, with rich M 46 77' away.

- RGB, with both in a wide frame.

## M 52
Sources: https://en.wikipedia.org/wiki/Messier_52


- RGB for the stars. The Bubble Nebula, NGC 7635, is 37' away: with a wide field, add H-alpha and frame both.

## M 103
Sources: https://en.wikipedia.org/wiki/Messier_103

A small cluster with one red giant near the middle.

- RGB with short exposures, so the red star keeps its color.

## NGC 188
Sources: https://en.wikipedia.org/wiki/NGC_188

One of the oldest open clusters known, close to the celestial pole.

- RGB: its stars are faint and yellow. It is up all night from northern sites, and polar alignment matters more this close to the pole.

## NGC 457
Sources: https://en.wikipedia.org/wiki/NGC_457

The Owl or ET Cluster, with the bright star Phi Cassiopeiae as an eye.

- RGB with short exposures. Watch for halos around that star.

## NGC 752
Sources: https://en.wikipedia.org/wiki/NGC_752


- Large and loose: RGB with a wide field. It is nearly lost at a long focal length.

## NGC 2419
Sources: https://en.wikipedia.org/wiki/NGC_2419

One of the most distant globular clusters of our galaxy.

- Small and faint: a long focal length and a long total exposure.

## NGC 2362
Sources: https://en.wikipedia.org/wiki/NGC_2362

A tight cluster around the bright star Tau Canis Majoris.

- RGB with short exposures, and watch for halos around that star.
- With a wide field, H-alpha shows the big nebula Sh 2-310 around it.

## NGC 2477
Sources: https://en.wikipedia.org/wiki/NGC_2477


- Very rich in faint stars of about the same brightness, almost like a globular cluster. RGB with a longer total exposure than most open clusters.

## NGC 6231
Sources: https://en.wikipedia.org/wiki/NGC_6231

Bright blue stars just north of Zeta Scorpii.

- RGB with short exposures. With a wide field, add H-alpha: the nebula IC 4628 is 88' away.

## NGC 6397
Sources: https://en.wikipedia.org/wiki/NGC_6397

One of the nearest globular clusters, with a very dense core.

- Two sets of exposures: short for the core, long for the wide spread of outer stars.

## NGC 4755
Sources: https://en.wikipedia.org/wiki/Jewel_Box_(star_cluster)

One red supergiant among blue stars.

- RGB with short exposures, or the red star turns white.

## NGC 104
Sources: https://en.wikipedia.org/wiki/47_Tucanae

Very bright and very dense, in front of the Small Magellanic Cloud's edge.

- Two sets of exposures: very short for the core, long for the outer stars.
- The galaxy's center is 2.3° away: a camera lens takes both.

## NGC 362
Sources: https://en.wikipedia.org/wiki/NGC_362

A globular cluster near the edge of the Small Magellanic Cloud, 2.1° from its center, but far closer to us.

- RGB, with short exposures for the core.

## NGC 4372
Sources: https://en.wikipedia.org/wiki/NGC_4372

A globular cluster beside the Dark Doodad, a long, thin streak of dust.

- Broadband with a wide field under a dark sky: the dust is half the picture.

## NGC 1502
Sources: https://en.wikipedia.org/wiki/NGC_1502, https://en.wikipedia.org/wiki/Kemble%27s_Cascade

A small cluster at one end of Kemble's Cascade, a long chain of stars.

- RGB with a camera lens or a very short focal length, to fit the whole chain.

## NGC 3293
Sources: https://en.wikipedia.org/wiki/NGC_3293

One red giant among hot blue stars, in the faint gas of the Carina region.

- RGB with short exposures for the star colors, H-alpha for the gas around.

## NGC 5466
Sources: https://en.wikipedia.org/wiki/NGC_5466


- A very loose, faint globular cluster: RGB under a dark sky, with a long total exposure.

## NGC 6530
Sources: https://en.wikipedia.org/wiki/NGC_6530


- The young cluster inside the Lagoon Nebula, M 8. Expose for the nebula, with short RGB exposures for the stars.

## NGC 6544
Sources: https://en.wikipedia.org/wiki/NGC_6544


- A globular cluster dimmed by dust, 62' from the Lagoon Nebula, M 8: frame it with the nebula.

## NGC 6723
Sources: https://en.wikipedia.org/wiki/NGC_6723

A globular cluster at the edge of the Corona Australis dust, with the blue nebula NGC 6726 30' away.

- Broadband under a dark sky, with a wide field for the dust and the cluster together. No narrowband needed.

## NGC 6910
Sources: https://en.wikipedia.org/wiki/NGC_6910

A small cluster about half a degree from Gamma Cygni, inside the IC 1318 nebula.

- H-alpha for the nebula, RGB for the stars. Watch for halos from Gamma Cygni, magnitude 2.2.

## NGC 6939
Sources: https://en.wikipedia.org/wiki/NGC_6939

A rich cluster with the galaxy NGC 6946 39' away.

- Broadband under a dark sky, with both in the frame. The galaxy needs the longer total exposure.

## NGC 7789
Sources: https://en.wikipedia.org/wiki/NGC_7789


- Very rich in faint stars, with dark gaps between streams of them. RGB with a longer total exposure than most open clusters.

## NGC 6791
Sources: https://en.wikipedia.org/wiki/NGC_6791

One of the oldest and richest open clusters, but faint.

- RGB with a longer focal length and a long total exposure: its stars are faint and yellow.

## NGC 6755
Sources: https://en.wikipedia.org/wiki/NGC_6755, https://en.wikipedia.org/wiki/NGC_6756


- RGB, with the smaller, more distant cluster NGC 6756 30' away in the frame.

## NGC 6633
Sources: https://en.wikipedia.org/wiki/NGC_6633, https://en.wikipedia.org/wiki/IC_4756


- Large and loose. RGB with a wide field: the cluster IC 4756 is 3.1° away.

## NGC 6522
Sources: https://en.wikipedia.org/wiki/NGC_6522


- A globular cluster seen through Baade's Window, a gap in the dust, with NGC 6528 16' away. RGB, with both in the frame.

## NGC 2169
Sources: https://en.wikipedia.org/wiki/NGC_2169


- Known as the 37 Cluster, for the shape its stars make. RGB with short exposures and a longer focal length: it is small.

## Mercury
Sources: https://en.wikipedia.org/wiki/Mercury_(planet), https://en.wikipedia.org/wiki/Transit_of_Mercury, https://ssd.jpl.nasa.gov/horizons/

The planet nearest the Sun, never more than 28° from it. It shows phases like the Moon's.

- Only 4.5" to 13" across. It is best around its greatest elongations, when it's about half lit.
- At dusk or dawn it's low, in thick air. By day it's higher, and a red or near-infrared filter darkens the sky and steadies the image.
- By day, keep the Sun out of the telescope: block it with a building, and never sweep near it.
- In some Mays and Novembers it crosses the Sun's face. The next transit is on 13 November 2032, and needs a solar filter.

## Venus
Sources: https://en.wikipedia.org/wiki/Venus, https://arxiv.org/abs/1305.3647, https://ssd.jpl.nasa.gov/horizons/

The brightest planet. In ordinary light its clouds look almost blank, but its phases and changing size are easy to record.

- An ultraviolet or violet filter brings out dark markings in the clouds, best with a mono camera. The violet kind needs an IR-blocking filter too. Near-infrared shows fainter markings.
- It grows from 10" across when nearly full to about 60" as a thin crescent. Pictures some weeks apart show the change.
- It is brightest as a crescent, about a month before and after it passes between the Earth and the Sun.
- Bright enough to image by day, when it's higher than at dusk. Keep the Sun out of the telescope.
- The next transits across the Sun are in December 2117 and December 2125.

## Mars
Sources: https://en.wikipedia.org/wiki/Mars, https://arxiv.org/abs/1305.3647, https://ssd.jpl.nasa.gov/horizons/

Small and hard for most of the time, and rewarding for a few weeks around opposition, about every 26 months.

- Coming oppositions, with its size: February 2027 14", March 2029 14", May 2031 17", July 2033 22", September 2035 25". The nearest ones find it in the south: 28° south in July 2033, 8° south in September 2035.
- When it's large it shows dark markings, polar caps and clouds. Red and near-infrared show the surface best, blue the clouds.
- Dust storms can hide the whole surface, most often when Mars is nearest the Sun.
- Its day is 40 minutes longer than ours. At the same time each night you see almost the same face, and it takes over a month to see all of it.

## Jupiter
Sources: https://en.wikipedia.org/wiki/Jupiter, https://arxiv.org/abs/1305.3647, https://ssd.jpl.nasa.gov/horizons/

The easiest planet for detail: 30" to 50" across, with cloud belts, the Great Red Spot and four bright moons.

- It turns in under 10 hours, so detail soon smears. Keep each video short, or derotate them when you combine several.
- The Great Red Spot faces us for only part of each turn. Look up when it crosses the middle of the disk.
- The moons and their shadows often cross the disk.
- A methane filter (890 nm) shows how high the clouds are. It is very dim, and needs a large telescope.
- Opposition comes about every 13 months. The best of the next ten years are in October 2034 and November 2035.

## Saturn
Sources: https://en.wikipedia.org/wiki/Saturn, https://ssd.jpl.nasa.gov/horizons/

The globe is 15" to 20" across, and the main rings span a little over twice that. Angular Size leaves the rings out.

- The rings were edge-on in 2025 and are opening: tilted 14° in mid-2027, 19° in mid-2028, 23° in mid-2029, and at their widest, 27°, around 2032. They close to edge-on again in 2038-39.
- Around opposition, about every 54 weeks, the planet is largest and its shadow on the rings is hidden. The shadow shows best some months either side.
- Longer exposures show its moons, Titan the brightest. They leave the planet itself burnt out, so take two sets.

## Uranus
Sources: https://en.wikipedia.org/wiki/Uranus, https://arxiv.org/abs/1305.3647, https://www.skyatnightmagazine.com/astrophotography/astrophoto-tips/how-take-photo-uranus-neptune, https://ssd.jpl.nasa.gov/horizons/

A tiny blue-green disk, under 4" across, just visible to the naked eye in a dark sky.

- It lies on its side. Its north pole now points almost at us, and will most directly around 2030.
- Near-infrared shows the region around the pole brighter than the rest. It takes a large telescope and steady air.
- Longer exposures show Titania and Oberon, its brightest moons, close to the planet.

## Neptune
Sources: https://en.wikipedia.org/wiki/Neptune, https://arxiv.org/abs/1305.3647, https://www.skyatnightmagazine.com/astrophotography/astrophoto-tips/how-take-photo-uranus-neptune, https://ssd.jpl.nasa.gov/horizons/

The farthest planet: a blue disk just over 2" across, at magnitude 7.8.

- At short focal lengths it's a star. Two frames some nights apart tell it from the real ones.
- A longer exposure shows Triton, its one large moon, close beside it.
- Bright clouds sometimes show in near-infrared, with a large telescope and steady air.

## MP 1
Sources: https://en.wikipedia.org/wiki/Ceres_(dwarf_planet), https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=1, https://ssd.jpl.nasa.gov/horizons/

The largest object in the asteroid belt, with about 40% of its mass, the first asteroid found (1801), and a dwarf planet.

- Good oppositions: January 2027 (magnitude 6.8, 29° north in Gemini), February 2032 (6.9) and December 2035 (6.7).
- It stays starlike: under 1" across even then.
- The Dawn spacecraft orbited it from 2015.

## MP 2
Sources: https://en.wikipedia.org/wiki/2_Pallas, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=2, https://ssd.jpl.nasa.gov/horizons/

The second asteroid found (1802). Its orbit is tilted 35°, so it goes far north and south of the other asteroids, through constellations they never reach.

- Good oppositions: March 2028 (magnitude 6.6, 3° north in Virgo) and February 2037 (7.1).
- At an average opposition it reaches magnitude 8.

## MP 3
Sources: https://en.wikipedia.org/wiki/3_Juno, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=3, https://ssd.jpl.nasa.gov/horizons/

The third asteroid found (1804), a stony one and much smaller than Ceres, Pallas and Vesta.

- Good oppositions come about every 13 years. The next is in October 2031 (magnitude 7.3, 4° south in Cetus); January 2028 is fair (7.8).
- At most others it reaches only about magnitude 8.7.

## MP 4
Sources: https://en.wikipedia.org/wiki/4_Vesta, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=4, https://ssd.jpl.nasa.gov/horizons/

The brightest asteroid, and the only one regularly within reach of the naked eye, in a dark sky.

- Good oppositions: July 2029 (magnitude 5.3, 23° south in Sagittarius) and May 2036 (5.5).
- A wide field shows it well: it's one of the brighter stars in the frame, and moves from night to night.
- Many meteorites, the HED group, are pieces of it. The Dawn spacecraft orbited it in 2011 and 2012.

## MP 6
Sources: https://en.wikipedia.org/wiki/6_Hebe, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=6, https://ssd.jpl.nasa.gov/horizons/

One of the brighter asteroids, found in 1847. It may be where the H chondrites come from, about 40% of the meteorites that fall.

- Good oppositions: October 2029 (magnitude 7.7, 15° south in Cetus) and August 2040 (7.7).
- It turns once in 7.3 hours.

## MP 7
Sources: https://en.wikipedia.org/wiki/7_Iris, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=7, https://ssd.jpl.nasa.gov/horizons/

The fourth-brightest object in the asteroid belt, bright for its size because its surface is.

- Good oppositions: October 2028 (magnitude 7.2, 17° north in Pisces) and January 2033 (7.5).
- At most oppositions binoculars show it.

## MP 8
Sources: https://en.wikipedia.org/wiki/8_Flora, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=8, https://ssd.jpl.nasa.gov/horizons/

The innermost large asteroid, and the largest of the Flora family: pieces of one body broken up by an impact.

- Good oppositions: December 2030 (magnitude 8.2) and October 2033 (8.1).
- It turns once in 12.9 hours.

## MP 15
Sources: https://en.wikipedia.org/wiki/15_Eunomia, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=15, https://ssd.jpl.nasa.gov/horizons/

Among the largest stony asteroids, and the largest of the Eunomia family.

- Good oppositions: October 2028 (magnitude 8.0, 31° north in Pisces) and August 2032 (8.3).
- It is long and irregular and turns once in 6.1 hours, so its brightness changes: one night can record a full light curve.

## MP 16
Sources: https://en.wikipedia.org/wiki/16_Psyche, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=16, https://ssd.jpl.nasa.gov/horizons/

Thought to be rich in metal. NASA's Psyche spacecraft, launched in October 2023, is due there in August 2029.

- It is also at opposition that August, at magnitude 9.6, 15° south in Capricornus. December 2030 is as good (9.7).
- It turns once in 4.2 hours, short enough to follow its changing brightness in one night.

## MP 433
Sources: https://en.wikipedia.org/wiki/433_Eros, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=433, https://ssd.jpl.nasa.gov/horizons/

The first near-Earth asteroid found (1898), and the first a spacecraft orbited and landed on: NEAR Shoemaker, in 2000 and 2001.

- It is 34 km long and 11 km wide and turns once in 5.3 hours, so its brightness can change a lot within a night.
- Coming oppositions are poor: magnitude 11.0 in May 2028 and 10.5 in October 2032. The next great one is in January 2056, near magnitude 7.
- Measured from many places in 1900-01 and 1930-31, it gave the distance to the Sun.

## MP 1036
Sources: https://en.wikipedia.org/wiki/1036_Ganymed, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=1036, https://ssd.jpl.nasa.gov/horizons/

The largest near-Earth asteroid, about 38 km across, though it never crosses the Earth's orbit. It isn't Jupiter's moon Ganymede.

- It is usually magnitude 12 or fainter at its best. In October 2037 it comes within 0.47 AU and reaches 9.5, 19° north in Pegasus.
- It turns once in 10.3 hours.

## MP 1566
Sources: https://en.wikipedia.org/wiki/1566_Icarus, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=1566, https://ssd.jpl.nasa.gov/horizons/

It goes from beyond the orbit of Mars to well inside Mercury's. In 1968 it was the first asteroid seen by radar.

- Faint for years at a time. It passes the Earth in some Junes, 9, 19 or 28 years apart: next on 13 June 2043, at 0.059 AU.
- It turns once in 2.3 hours, close to as fast as a loose pile of rubble can without flying apart.

## MP 1620
Sources: https://en.wikipedia.org/wiki/1620_Geographos, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=1620, https://ssd.jpl.nasa.gov/horizons/

A very long near-Earth asteroid, 5 km by 2 km. Its brightness changes by one to two magnitudes as it turns, every 5.2 hours: a fine light curve.

- Usually faint: magnitude 14.0 in February 2033, and 12.8 in March 2040, far south.
- Its next close pass is on 23 August 2051, at 0.048 AU.

## MP 3122
Sources: https://en.wikipedia.org/wiki/3122_Florence, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=3122, https://ssd.jpl.nasa.gov/horizons/

One of the largest near-Earth asteroids, nearly 5 km across, with two small moons that radar found in 2017.

- In September 2017 it reached magnitude 8.5. It doesn't come as close again until 2 September 2057, at 0.050 AU. Until then it's magnitude 14.5 at best, in August 2050, and usually far fainter.
- It turns once in 2.4 hours.

## MP 3200
Sources: https://en.wikipedia.org/wiki/3200_Phaethon, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=3200, https://ssd.jpl.nasa.gov/horizons/

The asteroid the Geminid meteors of December come from. It passes inside Mercury's orbit, and grows a faint tail there.

- In December 2027 it comes within 0.30 AU and reaches magnitude 13.4, 33° north in Perseus. December 2050 brings it to 0.083 AU.
- It turns once in 3.6 hours.

## MP 4179
Sources: https://en.wikipedia.org/wiki/4179_Toutatis, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=4179, https://ssd.jpl.nasa.gov/horizons/

Two lobes joined together, tumbling with no fixed pole. China's Chang'e 2 passed 3 km from it in December 2012.

- It used to pass close every four years. The next close pass is on 5 November 2069, at 0.020 AU; until then it's magnitude 16 at best.
- It changes brightness slowly, over days, as it tumbles.

## MP 4953
Sources: https://en.wikipedia.org/wiki/(4953)_1990_MU, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=4953, https://ssd.jpl.nasa.gov/horizons/

A near-Earth asteroid about 3 km across, with a close pass on 6 June 2027, at 0.031 AU.

- It is brightest just after, magnitude 9.5 on 8 June 2027, moving south from Ursa Major on the 6th through Boötes to Libra on the 9th.
- It moves up to 1° an hour then: keep the exposures short, or let it draw a trail.
- It fades past magnitude 11 by 13 June. Its next close pass is on 5 June 2058.

## MP 35396
Sources: https://en.wikipedia.org/wiki/(35396)_1997_XF11, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=35396, https://ssd.jpl.nasa.gov/horizons/

In March 1998 it was announced that it might hit the Earth in 2028. Older images, soon found, showed it would miss.

- It passes on 26 October 2028 at 929,000 km, 2.4 times the Moon's distance, and reaches about magnitude 8.5 that night and the next, in Gemini and Taurus.
- At its closest it moves 3° an hour, and trails in seconds. By 29 October it's near magnitude 10 and much slower.
- Before the pass it's near the Sun and faint.

## MP 99942
Sources: https://en.wikipedia.org/wiki/99942_Apophis, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=99942, https://ssd.jpl.nasa.gov/horizons/

A 340 m asteroid that passes 31,600 km above the Earth on 13 April 2029, nearer than the geostationary satellites. An impact has been ruled out for at least 100 years.

- It reaches magnitude 3.1, visible to the naked eye from parts of Europe, Africa and western Asia, around 21:46 UT.
- At its closest it crosses over 30° an hour: use a wide lens and a tripod. Its path depends on where you are.
- The night before, it's magnitude 8 to 9 in Hydra, for a telescope. Afterwards it's too near the Sun.
- It is fainter than magnitude 13 until April 2029.

## MP 134340
Sources: https://en.wikipedia.org/wiki/Pluto, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=134340, https://ssd.jpl.nasa.gov/horizons/

The best known dwarf planet, a star of magnitude 14.5 in Capricornus, 23° south, at opposition in late July.

- It never shows a disk: it's 0.1" across.
- Take the same field two nights apart, at the same scale. The star that moved is Pluto.
- Its largest moon, Charon, is over half its size and too close to split.

## MP 136108
Sources: https://en.wikipedia.org/wiki/Haumea, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=136108, https://ssd.jpl.nasa.gov/horizons/

A dwarf planet of magnitude 17.3, stretched to twice as long as it is wide by its spin: once in 3.9 hours.

- Its brightness changes strongly as it turns, so one long night can show a full light curve.
- It has a ring and two moons, too faint or too close in for most telescopes.
- It moves slowly. Leave several nights between frames to pick it out.

## MP 136199
Sources: https://en.wikipedia.org/wiki/Eris_(dwarf_planet), https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=136199, https://ssd.jpl.nasa.gov/horizons/

The dwarf planet whose discovery in 2005 cost Pluto its place as a planet. It is slightly smaller than Pluto, and heavier.

- Magnitude 18.7: a 200 mm telescope can record it in a good sky, with many frames stacked.
- It is so slow that the first search for it missed it. Leave several nights between frames.

## MP 136472
Sources: https://en.wikipedia.org/wiki/Makemake, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=136472, https://ssd.jpl.nasa.gov/horizons/

The second-brightest object beyond Neptune, after Pluto, at magnitude 17.0. Found in 2005, and a dwarf planet.

- It moves slowly. Leave several nights between frames to pick it out.
- Its brightness hardly changes as it turns, by 0.03 magnitude.

## MP 137108
Sources: https://en.wikipedia.org/wiki/(137108)_1999_AN10, https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=137108, https://ssd.jpl.nasa.gov/horizons/

A near-Earth asteroid that passes on 7 August 2027 at 390,000 km, about as far as the Moon.

- It reaches about magnitude 7.5 for a few hours, and stays brighter than magnitude 11 for only about a day and a half.
- On 7 August it goes from Orion at 0h UT to Pegasus at 9h, when it's brightest, and Vulpecula at 18h.
- At its closest it moves 13° an hour. Use a wide field and short exposures, or let it trail.
- Its size isn't measured: estimates run from 0.8 to 1.8 km.

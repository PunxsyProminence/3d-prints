# Research and checks (2026-12-08)

## Link, measured from source 3mf (OBSERVED)
- One watertight body, 33.93 x 59.31 x 8.53 mm, 7004 mm3. Same mesh used for the plate.
- The mark is a REAL CUT through the wire, on ONE long side only (+x). The other long side is solid.
- Cut shape: 0.2 mm wide at mid-height, widening at 45 degrees to 8.5 mm at top and bottom faces (X seen from the side). Picture: design/link-cut.png.
- A neighbour's wire is about 8.5 mm, so it cannot pass the cut unless the ends are spread (INFERRED; whether PLA survives that is UNVERIFIED, test it).
- 28 linked links: about 1.2 m long (INFERRED: 27 x 42.25 + 59.31).

## Slicer estimates (OBSERVED, Flash Studio CLI, file's own regular-Creator-5 settings, only layer_height changed)
| Layer | Per 36-link plate | g per plate | 1,400 links |
|---|---|---|---|
| 0.08 | 6.72 h | 70.4 | about 262 h, 2.74 kg |
| 0.12 | 4.70 h | 71.9 | about 183 h, 2.80 kg |
| 0.16 | 3.83 h | 73.7 | about 149 h, 2.86 kg |
All three warned "bed_temperature_too_high_than_filament". Not yet investigated. Creator 5 Pro profile not yet sliced.
Raw: print/estimates/*/result_summary.json

## Sources
- Creator 5 Pro specs (official HK site): https://www.flashforge.com.hk/creator-5-pro.html  256^3 mm, 4 toolheads, 320 C nozzle, 120 C bed, 65 C chamber, 300 mm/s print, 30,000 mm/s2; page says PLA can be printed fully enclosed. flashforge.com global page returned 429.
- Flash Studio on this PC has C5 and C5P filament profiles (PLA Basic, Silk, Metal, HS PLA) and C5 process presets 0.08-0.24 mm (OBSERVED).
- Print-in-place clearance, about 0.3-0.4 mm for chain links (REPORTED, vendor guides): https://jlc3dp.com/blog/print-in-place-hinge  https://www.sovol3d.com/blogs/news/print-in-place-3d-printing-how-to-design-hinges-joints-and-moving-parts-that-actually-work
- Separation down to about 0.25 mm (REPORTED, forum): https://forum.prusa3d.com/forum/prusa-core-one-hardware-firmware-and-software-help/what-are-the-minimum-reliable-printing-distances
- Stacking with a different material as the interface (REPORTED, one MakerWorld profile, PETG parts with PLA interface): https://www.makerworld.com/en/models/1335610  Touching parts merge: https://forum.bambulab.com/t/print-multi-parts-with-1-layer-support-in-between/119816  PLA parts with PETG interface is INFERRED. No official Flashforge or Orca stacking guide found.
- PLA strength: more walls and infill raise strength; layer-height results mixed (REPORTED): https://pmc.ncbi.nlm.nih.gov/articles/PMC10535293/  https://mdpi.com/1996-1944/16/2/695 (search summaries only, papers not read)
- Silk PLA layer strength: no direct study found (UNVERIFIED).

## Print-in-place redesign, prototype (2026-12-08, OBSERVED from my models and Flash Studio CLI)
- Link kept at her exact size, cut filled in (mirror of the uncut side). Links tilted 45 deg, alternating, each resting on a chamfer face.
- Link spacing 31 mm. Gaps: 4.2 mm between linked neighbours, 2.7 mm between every-other links (straight).
- One link can turn about 20 deg from its neighbour and keep 1.6 mm gap. So U-turn rows don't fit; a spiral does.
- One 28-link chain fits as a spiral on the 256 mm plate, min gap 1.15 mm, 25.9 mm tall. Two chains per plate do NOT fit (tried; ~21 links each max).
- Overhangs: each link's upper long side has a flat underside about 25 mm long (a bridge). About 10% of the surface is steeper than 45 deg.
- Slices, Creator 5 Pro 0.4, Generic PLA Silk @FF C5P (230 C), 0.12 mm, 2 walls, 15% infill:
  - no supports: 8.04 h, 134 g per 28-link plate
  - tree supports: 15.63 h, 180 g per plate
  - Tilted links take ~4.8 g each vs ~2 g flat (more of the thin wire becomes solid shell).
- 50 chains = 50 plates: about 400 h and 6.7 kg (no supports) or 780 h and 9 kg (tree supports). INFERRED by multiplying.
- Files: design/prototype-spiral28/ (spiral28.stl, link-solid-no-cut.stl, picture, scripts). Profile tool copy: ..\tools\fs_profile.py.

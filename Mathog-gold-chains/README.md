# Mathog gold chains: 50 chains x 28 links

Status (2026-12-08): redesign under way. Print-in-place prototype (1 chain of 28 per plate, spiral) modelled and sliced, nothing printed. Waiting on Jason: OK to make a 5-link unsupported test strip in ELEGOO Silk Gold. Details: research-notes.md. Desktop app: Code tab, sidebar section "3D Prints", session "3D Prints: Mathog gold chains".

## Goal
Redesign the "gold champion chain link" print (trophy chains for the nonprofit boxing and wrestling clubs) so Jason can make 50 chains of 28 links each (1,400 links) on the Creator 5 Pro.

## Source
- Original, read-only: `gold champion chain link.3mf` in the 2026-12-07 folder in `C:\Users\jason\Downloads\` (exact path in `LOCAL.md`, off GitHub) (plus `preview - plate 1.png`).
- Copy: `source\gold champion chain link.3mf`, with the same sha256 as the original, 56b1eb7007b94bd5... (OBSERVED 2026-12-08).
- Measured from the file on 2026-12-07 (re-check):
  - 36 identical oval links laid flat on one plate, each placed separately (not joined).
  - Each link measures 33.9 x 59.3 x 8.5 mm outside. The oval's wire is about 7.8 mm thick.
  - Made in OrcaSlicer 2.4.2 with the "Flashforge Creator 5 0.4 nozzle" profile.
  - Settings: 0.08 mm layers (0.2 mm first layer), 2 walls, 15% infill, no supports, Flashforge PLA Basic in gold #ECAB13, Textured PEI plate.
  - Each link has a small mark in the middle of each long side. An earlier session reported that it is a real cut through the wire (REPORTED, deleted session, 2026-12-08, not re-checked). Confirm it before deciding how the links connect.
- Laid flat at 36 per plate, 1,400 links would take about 39 plates.

## Jason's requirements
- Keep the same link dimensions. Any change needed to make the links interlock or print is a question for Jason.
- Stacking is allowed (several layers of links per plate) to cut the plate count.
- Use outside sources and current best practices:
  - Creator 5 / 5 Pro specs and profiles
  - print-in-place chain clearances
  - stacked printing in OrcaSlicer and Flash Studio
  - PLA settings for strength and finish
- Printer: the Creator 5 Pro here. The regular Creator 5 at the other location is not set up yet (Jason 2026-12-08).

## Questions for Jason (ask before building)
1. How should the links connect? Options: printed already linked (print-in-place), printed split and then snapped or glued shut, or printed whole and joined by hand.
2. Is each chain open (two ends) or a closed loop? Does it need a clasp or end piece?
3. Which filament? Gold PLA Basic as in the file, silk or metallic PLA, or the starter HS PLA for the test? (Only the starter coils are on hand. Buying filament is Jason's call.)
4. Layer height: keep 0.08 mm (fine and slow), or use 0.12 to 0.16 mm (faster)? Give slicer time estimates for each.
5. When are they due? Recommended: one short test chain before the full run.

## Done when
1. Jason approves one test-print file.
2. After he prints it, he approves a full production set of Creator 5 Pro plate files that makes 50 chains of 28 links.
3. `plan.md` covers: links per plate, plates needed, slicer time and filament per plate, the settings used, and the sources.

## Decisions (Jason's words)
- 2026-12-07: "i need 50 28 link chains for the creator 5, have it ask questions, use the same dimensions on the links we can stack, tell it to use and outside sours and use best practices"
- 2026-12-08: "i have the creator 5 pro, here at this house and acess to the regular creator 5 at another location that can potentially be set up to run, we are not going to set that up just yet"
- 2026-12-08 (filament: photo of ELEGOO PLA Silk, Silk Gold, 1.75 mm 1 kg, 190-230 C): "That was already printed once"; "This is the filament I want to redesign the project to print as many links as possible in one sitting, they can be already linked together"

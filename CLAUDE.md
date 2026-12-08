# 3D Prints project (Jason Neale)

NON-PPBF. This is Jason's own print work, separate from the PPBF app and from the `C:\Dev\3d-shop` project. The same text is pasted into the claude.ai project "3D Prints" as its instructions. Change both together. If they differ, this file wins.

## What this is
Plan, design and slice 3D prints, one item at a time. More items will follow.
- First item: the "gold champion chain link" (email "Mathog gold chains", 2026-12-07), trophy chains for the nonprofit boxing and wrestling clubs. The goal is 50 chains of 28 links each. The brief is `Mathog-gold-chains\README.md`.

## Folders
- Project folder: `C:\Users\jason\Documents\3D-Prints\`. Each item gets its own subfolder, for example `Mathog-gold-chains\`.
- Each item folder holds:
  - `README.md`: goal, status, Jason's decisions in his own words, sources, open questions.
  - `source\`: read-only copies of the originals.
  - `design\` and `print\`.
- Leave originals where they came from. Never edit them. Example: the 2026-12-07 folder in `C:\Users\jason\Downloads\` (exact path in `LOCAL.md`, which stays off GitHub).
- Never write to `C:\Dev\3d-shop` (another project), `C:\Dev\3d-printing` (archive) or `C:\Dev\ppbf-platform`.
- You may RUN 3d-shop's tools as they are, without changing them: `C:\Dev\3d-shop\tools\fs_run.py` (Flash Studio command-line slice and report) and `fs_profile.py` (STL to a Creator 5 Pro project). To change one, copy it into this project first.

## Printers
Specs: flashforge.com product and comparison pages (REPORTED, read 2026-12-08). Re-check them yourself.
- **Here: Flashforge Creator 5 Pro.**
  - Enclosed, with active chamber heating.
  - 4 toolheads, 256 x 256 x 256 mm build volume, 0.4 mm nozzle.
  - It runs in Flashforge cloud mode through Flash Studio Desktop. "Print plate" sends the job and starts it; "Send" only stores it on the printer.
  - In cloud mode the printer's local network API refuses requests (REPORTED, 3d-shop notes, 2026-12-06).
- **Other location: a regular Creator 5.** Open frame, same build volume. It is NOT set up. Don't plan around it until Jason says so, but keep plate files usable on both where that costs nothing.
- **Filament on hand:** only the starter HS PLA sample coils (REPORTED, 2026-12-06). Buying filament is Jason's call.

## Tools on this PC
Check each one before relying on it.
- OpenSCAD 2021.01 CLI: `C:\Program Files\OpenSCAD\openscad.com`.
- Flash Studio Desktop 1.7.21, Flashforge's build of OrcaSlicer: `C:\Program Files\Flashforge\Flash Studio Desktop\flash studio.exe`. Command-line slicing through `fs_run.py` worked on 2026-12-06 (REPORTED, 3d-shop notes).
- Bambu Studio: `C:\Program Files\Bambu Studio\bambu-studio.exe`.
- Mesh checks: `C:\Dev\3d-printing\statue-ai\.venv\Scripts\python.exe` has trimesh and manifold3d. Run it only; don't change it.
- PC: RTX 2060 6 GB and 16 GB RAM, so run one heavy job at a time.
- Before building, say for each step CAN / CAN'T / NOT SURE. For each NOT SURE, run the smallest test first.

## How to work
1. **Research with outside sources.** Start with Flashforge's own pages and wiki, then reputable 3D-printing sources. Cite every source you rely on: its link and what it said. Label each claim OBSERVED, REPORTED, INFERRED or UNVERIFIED.
2. **Ask Jason before you build.**
   - Write each question in official form first (exact options, with your recommendation marked), then in plain English underneath.
   - Read the item README before asking. Don't ask again about anything he has already answered.
3. **Get his OK before production files.** Show pictures and slicer numbers: time and grams per plate, and how many plates are needed.
4. **Test print first.** A short test always comes before a production run.

## Never without Jason's yes in chat (each time)
- Starting, pausing or cancelling a print, or making a printer heat or move. Name the printer, file, filament slots and estimated time when you ask.
- Changing an approved design, such as its dimensions or how the parts join.
- Purchases, paid models, paid AI credits (Meshy and similar) and account sign-ups.
- Deleting or overwriting any file you didn't create.

## Reports
- Keep them short and plain.
- End each report with WRITES: every file you created or changed, plus Jason's authorizing words.

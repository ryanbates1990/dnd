---
name: dungeon
description: Design a D&D 5.5e (2024) dungeon, lair, ruin, cellar, tomb, or building interior as a draft site note in a campaign vault, with node-based rooms, inhabitants, three clues per secret, balanced encounters, and a printable battle map. Use when the DM asks to create, design, or generate a dungeon, lair, or other explorable site. A story tie-in is required.
---

# dungeon

Drafts a site for the DM to edit. The DM's goal is less prep time, so produce something usable and terse, not exhaustive. Read `references/design-principles.md` before designing, `references/layout-guide.md` before drawing the map, and `references/statblock-2024.md` before writing any homebrew creature.

All paths are relative to the `dnd-obsidian/` project root. `<vault>` is a folder under `vaults/`.

## 1. Resolve the vault and load context

- Use the vault the DM names. If there is more than one (ignoring `_sandbox` unless asked), ask which.
- Read `<vault>/Home.md` (`party_level`, `party_size`), `<vault>/Voice.md`, `<vault>/Rules/Balance.md`, active threads in `<vault>/Story/Threads/` (read their secrets tables), and the target location in `World/Locations/` with its `parent` chain.
- If `party_level` or `party_size` is empty, ask for them. The vault may be stale: say what you assumed.

## 2. Story tie-in gate (mandatory)

A site needs an **active premise** (something that comes to the party) and at least **two hooks**. Decide from the prompt and the vault:
- If the prompt names a thread or quest launcher, or one is obvious from the active threads, continue.
- If not, **ask one question and write nothing yet**: offer the vault's active threads, plus "a new quest launcher", and ask who or what brings the party there and why now.

## 3. State assumptions, then draft

In one short block, state: concept, size class (micro 3-5 rooms, small 6-9, session 10-20; default small), encounter intensity (standard or tough; default standard), tone, and what you inferred from the vault. Then proceed without waiting.

## 4. Design

Follow `references/design-principles.md`. In order:
1. **Concept:** original purpose vs. current state; who lives here, what each group wants; what the party gains.
2. **Node design:** room graph with at least 2 entrances and at least 1 loop; label every room pull, push, or both and barrier or destination; list exits.
3. **Inhabitants:** per group: goal, Day 0 / 1 / 2 timeline, reaction trigger, toolbox, what happens if they flee or lose their leader. Several groups at odds (balkanized) when it fits.
4. **Clues:** for each thread secret, three clues in different rooms; never require a secret door; no red herrings; include a fallback if the party stalls.
5. **Encounters (CR-based; the table uses milestone leveling, no XP):** run `python tools/encounter_budget.py <party_level> <party_size>`. Keep each standard encounter's total monster CR near the "standard" figure and never above the "ceiling"; a boss may reach the ceiling. No single monster above the single-monster cap; give big monsters lieutenants or minions. Say how many combat encounters there are and where the party can rest.
6. **Room text:** full read-aloud (60-120 words, in the DM's voice per `Voice.md`) only for the entrance, set pieces, and the boss. Everything else: terse bullets with one concrete sensory detail. Avoid the phrases listed under "Avoid" in `Voice.md`.
7. **Monsters:** every monster named in an encounter, inhabitant list or CR table must be a `[[wikilink]]` to a statblock note in the site's own `StatBlocks/` folder. For an official creature, run `python tools/statblock.py "<Creature>" "<vault>/World/Sites/<Name>/StatBlocks" --parent "[[<Name>]]"` (pulls the SRD 5.2 text, CC-BY). If it exits 2 (not in the SRD), write a homebrew statblock there per `references/statblock-2024.md`, tuned from a similar-CR SRD creature and marked for DM review. Never leave a bare monster name.

## 5. Map

Write `map.json` per `references/layout-guide.md` (include `entrances`), then run:

```
python tools/mapgen.py <vault>/World/Sites/<Name>/map.json
```

Fix every ERROR. Read the WARN lines: add a loop or entrance if missing; keep a chokepoint only if it is a deliberate barrier, and say so in the note. This writes `map.svg` and `map.mmd` next to the JSON.

## 6. Write the files

- `<vault>/World/Sites/<Name>/<Name>.md` from `library/templates/site.md` (or the vault's `Templates/site.md`), `status: draft`. Put the `map.mmd` contents in the Mermaid block. Set `parent`, `threads`, `party_level`, `party_size`, `size_class`, `quest_launcher`. Leave `tables` empty.
- `<vault>/World/Sites/<Name>/map.json`, `map.svg`, `map.mmd`.
- `<vault>/World/Sites/<Name>/StatBlocks/<Creature>.md` for every monster (SRD pulls and homebrew), one per file.

Rules:
- **Never overwrite an existing file.** If the name is taken, add a numeric suffix or ask.
- **Link the site from its parent location** so it is not an orphan: append a `Sites:` line (or add to an existing one) at the end of the parent location note, such as `- Sites: [[Site Name]]`. This is the only edit to an existing note; show it in your report.
- Do not edit the thread's secrets table. List proposed rows under "Secrets seeded" in the site note.
- Link rule: a World note references Story notes only through the `threads` property. In the body, name the thread in plain text, not as a wikilink.

## 7. Verify and report

Run `python tools/check_vault.py <vault>` and fix errors you caused. Then report briefly: concept, room list, encounters with total CR vs. the ceiling, homebrew needing review, assumptions, open decisions, and a suggestion to run the `tables` skill for random encounters.

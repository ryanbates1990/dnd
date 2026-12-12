---
name: dungeon
description: Design a D&D 5.5e (2024) dungeon, lair, ruin, cellar, tomb, or building interior as a draft site note in a campaign vault, with node-based rooms, inhabitants, three clues per secret, balanced encounters, and a printable battle map. Use when the DM asks to create, design, or generate a dungeon, lair, or other explorable site. A story tie-in is required.
---

# dungeon

Drafts a site for the DM to edit. The DM's goal is less prep time, so produce something usable and terse, not exhaustive. Read `references/design-principles.md` before designing, `../npc/references/npc-format.md` before writing any NPC, `references/layout-guide.md` before drawing the map, and `references/statblock-2024.md` before writing any homebrew creature. Read `library/Clues.md` before placing clues and `library/Description.md` before writing read-aloud text.

All paths are relative to the repo root. `<vault>` is a folder under `vaults/`.

## 1. Resolve the vault and load context

- Use the vault the DM names. If there is more than one, ask which.
- Read `<vault>/Home.md` (`party_level`, `party_size`), `<vault>/Voice.md` and `<vault>/Rules/Balance.md` if the vault has them (otherwise the shared `library/Voice.md` and `library/balance/Balance.md`), active threads in `<vault>/Story/Threads/` (read their secrets tables), and the target location in `World/Locations/` with its `parent` chain.
- If `party_level` or `party_size` is empty, ask for them. The vault may be stale: say what you assumed.

## 2. Story tie-in gate (mandatory)

A site needs an **active premise** (something that comes to the party) and at least **two hooks**. Decide from the prompt and the vault:
- **Continue without asking only if the prompt names** an existing thread, a quest-giver NPC, or a concrete hook. A single active thread in the vault does not count as naming one.
- Otherwise **the tie-in question must be asked** (write nothing yet): offer the vault's active threads, plus "a new quest launcher", and ask who or what brings the party there and why now. Put it in the step 3 interview batch if one is being asked; if the DM said "go for it" but gave no tie-in, still ask only this one question.
- **If the DM answers with a new quest launcher** (no existing thread fits), create the missing story pieces as `status: draft` notes from the vault's templates: a thread in `Story/Threads/` (stakes, "Plan if the party does nothing" table, 3 secrets with empty "Found at", resolution options), a quest-giver NPC in `World/NPCs/` if the launcher is a character, and a parent location in `World/Locations/` if none exists. Never edit existing threads or NPCs. List every new note in your report as a proposal for the DM to keep or discard.
- Once you have a thread, read its "Plan if the party does nothing" table and its secrets. The active premise and hooks must be consistent with that table (who acts when, where people are going). If the site pulls in a different direction, say so and ask instead of inventing a contradiction.

## 3. Interview (skippable), then assumptions

Skip the interview if the DM says "go for it", "just draft", or "no questions", or the prompt already answers the topics. Otherwise ask **one batch of at most 4 questions** with `AskUserQuestion` (recommended answer first) and **write nothing until it is answered**:
1. **Tone and twists:** the feel (dread, whimsy, weird) and anything to include or avoid.
2. **Who is in charge:** the boss or leading faction, what they want, and whether they can be talked to or are fight-only.
3. **Size and difficulty:** size class, number of fights, standard or tough.
4. **Rewards and setup:** what the party should gain and what the site should set up for later (a future villain, a counter to a known threat).

Include the tie-in question from step 2 in the batch when it applies (merge topics to stay at four).

Then, in one short block, state: concept, size class (micro 3-5 rooms, small 6-9, session 10-20; default small), encounter intensity (standard or tough; default standard), tone, talkable boss or not, and what you inferred from the vault. Proceed without waiting.

## 4. Design

Follow `references/design-principles.md`. In order:
1. **Concept:** original purpose vs. current state; who lives here, what each group wants; what the party gains.
2. **Node design:** room graph with at least 2 entrances and at least 1 loop; label every room pull, push, or both and barrier or destination; list exits.
3. **Inhabitants:** per group: goal, Day 0 / 1 / 2 timeline, reaction trigger, toolbox, what happens if they flee or lose their leader. Several groups at odds (balkanized) when it fits.
4. **Clues** (per `library/Clues.md`): for each thread secret, three clues in different rooms, each written `Room N, type: fact → lead` with a type (static, flexible, proactive, reactive) and a lead. At least one is not static. Never require a secret door or a single check; no red herrings; include a stall event that carries a new clue. Do not add clues for facts the party has no way to learn. You fill clue slots; the thread's conclusions are the DM's (or story prep's) to design.
5. **Encounters (CR-based; the table uses milestone leveling, no XP):** run `python tools/encounter_budget.py <party_level> <party_size>`. Keep each standard encounter's total monster CR near the "standard" figure and never above the "ceiling"; a boss may reach the ceiling. No single monster above the single-monster cap; give big monsters lieutenants or minions. Each encounter is judged on its own against these figures (the party rests between fights). Default pacing for a small site: 3 to 4 combat encounters, at most one near the ceiling, the rest standard or easier, and at least one that can be avoided or talked through. State the count and where the party can rest. This pacing is a default for the DM to tune. **Frame every encounter** in the `## Encounter framing` table: *why here* (one line tied to a faction, ecology or timeline: what is it doing here), *starts* (`sign` = the party sees evidence first, `ambient` = noise or traffic, `sudden` = no warning), *notices first* (`party`, `them`, or `both`), and *reaction* on the ladder Friendly, Neutral, Cautious, Threatening, Hostile, Attacks (what they do on first sight, not what happens if combat starts). Not every encounter should default to Attacks; the avoidable one should not.
6. **Room text:** full read-aloud (60-120 words, in the DM's voice per `Voice.md`, shaped per `library/Description.md`) only for the entrance, set pieces, and the boss. Everything else: terse bullets with one concrete sensory detail. Avoid the phrases listed under "Avoid" in `Voice.md`. Order each room entry by what the DM needs first (the most visible or likely thing leads), keep DM-only notes out of the read-aloud, and delete any heading line (Hazards, Contents) that has nothing real to say.
7. **NPCs:** every named inhabitant or leader the party can talk to or that leads a group gets an NPC note in the site's `NPCs/` folder (mooks, fauna, and packs stay statblocks only). Tier by role: boss and faction leaders **major**, lieutenants and talkers **standard**, minor named folk **card**. Follow `../npc/references/npc-format.md` for fields, and write talk options consistent with the interview answer on whether the boss can be talked to (a fight-only boss still gets reactions and an arrival line, and its talk options say what fails and why). A creature that has an NPC note links its statblock in the `statblock` property; a unique homebrew creature's statblock is named `<Name> (npc).md`.
8. **Monsters:** every monster named in an encounter, inhabitant list or CR table must be a `[[wikilink]]` to a statblock note. **Official creatures are shared:** run `python tools/statblock.py "<Creature>" "<vault>/World/StatBlocks"` (pulls the SRD 5.2 text, CC-BY; does nothing if the vault already has it) and link `[[Creature]]`. **Site-specific creatures live in the site's own `StatBlocks/` folder:** homebrew (exit 2, not in the SRD; write per `references/statblock-2024.md`, tuned from a similar-CR SRD creature and marked for DM review), reskins (a small note named for the reskin that embeds the official one with `![[Creature]]` and lists the changes), and NPC statblocks named `<Name> (npc).md`. Link the local note in the encounter table and rooms. Never leave a bare monster name.

## 5. Map

Write `map.json` per `references/layout-guide.md` (include `entrances`), then run:

```
python tools/mapgen.py <vault>/World/Sites/<Name>/map.json
```

Pass only the JSON path; do not give an output argument (a second argument must be a `.svg` path, and `/dev/null` or other non-SVG paths are ignored). Set the map's `title` to exactly the site's folder name. Fix every ERROR. Read the WARN lines: add a loop or entrance if missing; keep a chokepoint only if it is a deliberate barrier, and say so in the note. This writes `map.svg` and `map.mmd` next to the JSON.

## 6. Write the files

- `<vault>/World/Sites/<Name>/<Name>.md` from `library/templates/site.md`, `status: draft`. Put the `map.mmd` contents in the Mermaid block. Set `parent`, `threads`, `party_level`, `party_size`, `size_class`, `quest_launcher`. Leave `tables` empty.
- `<vault>/World/Sites/<Name>/map.json`, `map.svg`, `map.mmd`.
- `<vault>/World/StatBlocks/<Creature>.md` for each official creature not already there (shared by every site).
- `<vault>/World/Sites/<Name>/StatBlocks/<Name>.md` for homebrew, reskins, and NPC statblocks, one per file.
- A `## Statblocks` section in the site note that embeds every creature used with `![[Creature]]`, so the site reads on one page.
- `<vault>/World/Sites/<Name>/NPCs/<Name>.md` for each named inhabitant or leader, from `library/templates/npc.md`, `status: draft`, `parent` set to the site. Link each from the site note's Inhabitants section and the room where they are found.

Rules:
- **Never overwrite an existing file.** If the site folder already exists, **ask** whether to make a variant. If the DM says yes, give the variant a distinct name and concept (not a copy): rename the folder, note title, `# heading`, and map `title` together, and write a fresh Summary. Do not create near-duplicate sites silently.
- **Link the site from its parent location** so it is not an orphan: add a bullet to the parent note's existing `## Sites` list if it has one; otherwise append a `## Sites` section with `- [[Site Name]]`. This is the only edit to an existing note; show it in your report. (Notes you newly create in step 2 are not edits and may link the site directly.)
- Do not edit the thread's secrets table. List proposed rows under "Secrets seeded" in the site note.
- Link rule: a World note references Story notes only through the `threads` property. In the body, name the thread in plain text, not as a wikilink.

## 7. Verify and report

Run both checks and fix every error you caused:

```
python tools/check_site.py "<vault>/World/Sites/<Name>"
python tools/check_vault.py <vault>
```

`check_site.py` also runs `tools/check_npc.py` on the site's `NPCs/` folder. It verifies three clues per secret in different rooms (and warns when a clue lacks a type or a `→` lead), an `Encounter framing` row for every encounter, read-aloud length and Avoid-list phrases, encounter CR against the ceiling, linked statblocks, the map, no body links to Story notes, and the parent link. Then report briefly: concept, room list, NPCs with tier and one-line voice, encounters with total CR vs. the ceiling, homebrew needing review, assumptions, open decisions, and a suggestion to run the `tables` skill for random encounters.

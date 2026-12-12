# Roadmap

Goal: significantly cut D&D prep time by having skills assist session planning, while keeping notes linked, navigable, and fast to reference mid-session.

The value comes from (1) the AI having reliable, current campaign state to prep from, and (2) finding things fast at the table. The graph is a side benefit, not the goal.

Status key: `[ ]` not started, `[~]` in progress, `[x]` done.

## Design principles

- Three layers in one vault: **World**, **Story**, **Sessions**. Link direction is one way: Sessions to Story to World. Exception: World notes may reference Story threads through the `threads` property (not in body text).
- **Coarse notes.** One note per site (a heading per room), one secrets table per thread. Split out a room or entity only when it gets complex.
- **Few required properties.** Roughly `type`, `status`, `parent`, `threads`. Everything else is optional. Skills do the bookkeeping.
- Every note opens with a 2-3 line summary for fast scanning and cheap skill context.
- Places reference random-encounter tables through a `tables` property; tables live in `World/Tables/`.
- **Scripts for deterministic work** (validation, link checks, encounter CR guide, DC lookups), **skills for judgment and creativity**.
- A shared `library/` at project level (generic statblocks, tables, templates). Skills copy from it into a campaign vault, since wikilinks can't cross vaults.

## Phase 1: Core skills (target: about five)

- [ ] **recap**: rough notes in, narrative summary out, plus state updates (thread status, secrets revealed, NPC status) and stubs for new entities
- [ ] **prep**: session plan, scenes with tiered checks scaled to level, NPCs; reads party, threads, and voice
- [x] **dungeon** (built; tested as a registered `/dungeon` skill in a separate session: tie-in question, normal run, and no-overwrite all passed; fixes from that test applied, including `tools/check_site.py`, an ask-before-variant rule, a thread-consistency check, and a stricter tie-in gate; monsters now link to SRD statblock notes pulled by `tools/statblock.py`): `.claude/skills/dungeon/` with references for node-based design principles (from The Alexandrian), 2024 statblocks, and map layout. Produces a site note (story tie-in, inhabitants with timelines and toolboxes, pull/push rooms, three clues per secret, CR check), `map.json`, `map.svg`, and a Mermaid node diagram. Not yet tested: a second, genuinely different design on the same prompt (variant path). The sandbox vault used for testing has been removed.
- [x] **npc** (built, not yet tested in a fresh session): `.claude/skills/npc/` with `references/npc-format.md`, tiers (card, standard, major), a short interview skippable with "go for it", `tools/check_npc.py`, and a rewritten `library/templates/npc.md` plus `villain.md` for Story-layer companions. The dungeon skill now interviews first (skippable) and writes site NPCs to `World/Sites/<Site>/NPCs/`.
- [x] **district** (built 2026-12-11; run end to end on Slygarten via seven parallel subagents: 97 notes in `vaults/slygarten_test` pass `check_settlement.py` and `check_vault.py` with 0 errors; not yet tested as a registered skill in a fresh session): `.claude/skills/district/`, templates `place.md` and `district.md`, `tools/check_district.py` (`check_settlement.py` also warns when NPCs in different districts share a first name or surname). Run by the settlement skill per district, or alone to add or deepen one.
- [x] **settlement** (built 2026-12-11; first trial run on the Slygarten legacy notes into `vaults/slygarten_test` (a scratch vault: 7 districts, 10 NPCs, 2 factions, a thread; passes `check_settlement.py` and `check_vault.py`); not yet tested in a fresh session as a registered skill): `.claude/skills/settlement/` with `references/settlement-design.md`, templates `settlement.md`, `district.md` and `faction.md`, a Prices section in `library/balance/Balance.md`, `tools/check_settlement.py`, and `World/Settlements/` added to `tools/new_vault.py`. One skill for hamlet, village, town and city; requirements in "Settlement skill requirements" below. Not yet done: shops' "tier spread" and district-to-district route checks are only warnings, and the hamlet and village tiers are our own design.
- [ ] **tables**: combat and non-combat random encounters by terrain/region, tied to factions and active threads
- [ ] **audit**: orphans, missing properties, unrevealed secrets, stale threads

Setup work (world seeding, villain design, hook web) starts as conversation. Turn it into a skill only if it gets repeated.

## Phase 2: Validate

- [ ] Replay old Nightmare and the Nexus session notes through `recap` and compare with the summaries already written
- [ ] Run `prep` and `dungeon` on a mock or real campaign start
- [ ] Time a prep session before and after; adjust

## Phase 3: Mid-session reference

- [ ] Home / cheat-sheet note: active threads, party passive scores, NPCs at the current location, unrevealed secrets
- [ ] Dataview queries for the above (needs the Dataview plugin)
- [ ] Evaluate plugins: Dataview, Templater, Dice Roller, Excalidraw, Fantasy Statblocks, Leaflet

## Later: revisit

- [ ] **Combat balancing:** check the CR benchmark against real play (does "standard" at about half the ceiling feel right?), add damage-by-level for hazards and traps, and tune the tiers
- [ ] **Advanced maps:** go beyond rectangular rooms in `tools/mapgen.py` (stairs, water, pits, irregular caves, multiple levels, door swing arcs and secret-door symbols, locked/stuck/trapped door keys, fog/reveal versions) and reconsider richer art or other output formats

- [ ] **Story prep skill:** BBEG monologues and major plot points (final arc scenes). Monologues were deliberately left out of the `npc` skill; they belong here, written to the villain's `Story/Villains/` note.
  - **Also owns clue design** (decided 2026-12-11). Story prep decides what the party must learn: each thread's conclusions, how many clues each needs, clue types, and the lead each clue points to. It writes the thread's secrets as clue slots (for example "secret 2: needs 3 clues, at least one proactive").
  - **Revelation list** per thread: each conclusion, every clue pointing to it, where each is hosted (site, rumor, NPC), and whether the party has reached it. The `recap` skill ticks off what was found.
  - **Exculpatory clue** for secrets that can be mistaken for a different culprit or cause (rules out the likeliest wrong answer).
  - **Work-backwards check:** confirm the party can reach each clue from an entrance, a rumor or an event.
  - **Stall event** per thread that carries new clues, not just a fight.
  - Source articles: Three Clue Rule, Making Clues, Using Revelation Lists (The Alexandrian).
- [x] **Creature personhood** (addressed by the `npc` skill: arrival line, talk options with DCs, fight reactions; revisit after real play): give dungeon inhabitants more personality, especially bosses and the final encounter. Explore short dialogue options (what they want, what they say when the party arrives, bargains, threats, how they react when losing or at half HP, last words), voiced to `Voice.md`, so a fight can become a conversation. Decide whether this lives in the site template's Inhabitants section, in the statblock notes, or in a new `npc-voice` step of the dungeon skill.

## Skill improvements (decided 2026-12-11, from The Alexandrian's Gamemastery 101)

- [x] **Shared clue reference** (done 2026-12-11; dungeon, npc and settlement skills use it) `library/Clues.md`: clue types (static, flexible, proactive, reactive) and the lead rule (each clue says where to go next). The dungeon, settlement and npc skills tag each clue with a type and a lead and extend "Secrets seeded" to match. Keep the existing three-clues-in-different-rooms rule and `check_site.py` room check. Host skills fill clue slots; story prep (above) owns clue design.
- [x] **Shared description guide** (done 2026-12-11; dungeon, npc and settlement read it) `library/Description.md` (separate from `Voice.md`, which stays untouched): three senses, two cool details, NPC as action plus clothing plus one trait, monster described last. Skills read it alongside `Voice.md`.
- [x] **dungeon encounters** (done 2026-12-11: new `## Encounter framing` table in the site template, enforced by `check_site.py`): each encounter entry adds how it starts (sign, ambient or sudden), who notices first, and a reaction on the Friendly to Hostile ladder. Random-table entries get a hook, origin, activity and default reaction. (Considered and not chosen: bangs and endings, faction clash check.)
- [x] **npc format** (done 2026-12-11; `check_npc.py` requires Key Info for standard and major): add **Key Info** (what the party should get from this NPC, separate from Knows), **Actions** (unprompted moves) and **Resources** (what they can give or spend) for standard and major tiers, and writing limits (Look at one to two sentences; roleplay bullets each in a different category, no repeats). Not chosen: promotion path and "Seen in play" line.
- [~] **Defaults to adopt unless objected to** (dungeon half done: "why here" is in Encounter framing, rooms are ordered most-useful-first with empty lines deleted; settlement half waits for that skill): a one-line "why it's here" per dungeon encounter, keying settlement places like rooms (DM-only line plus read-aloud line, most useful thing first), and a "status quo" line for places and factions.
- [ ] **Reuse before inventing** is added to the `npc` skill (done). Consider the same check in the `dungeon` skill's NPC step.

## Settlement skill requirements (2026-12-11)

- **One skill, three tiers.** Hamlet or village: a single note with a heading per place. Town: hub note plus place sections. City: a hub skeleton (shown to the DM for approval), then a folder per district filled by the `district` skill in parallel subagents.
- **Default size.** Hamlet 3-4 places, village 5-7, town 8-12. City 6-8 districts, each with 3 or more landmarks, a short character blurb, its shops, and a scenic-encounter list.
- **Story tie-in required, with a skip option** for a plain sandbox settlement. Thread secrets are seeded as rumors and NPC knowledge using the shared clue reference. World notes link threads only through the `threads` property.
- **Placement.** `World/Settlements/<Name>/`: hub note, district notes for a city, and an `NPCs/` folder. The settlement is a `location` whose `parent` is a region, and sites point at it as their parent.
- **Contents.** Power and factions, places of interest, a cast of NPCs, rumors, and an encounter table in `World/Tables/` (a non-combat table is fine).
- **Shops** have items and inventory: core stock with prices plus a few notable items. Services (inns, shops) come in high, middle and low tiers, each cross-referenced to its district or landmark. Avoid exhaustive catalogues.
- **Factions.** Reuse existing ones from `World/Factions/`; write at most 1-2 short local faction notes. Each has a want, a resource, and 2-3 ordered offstage moves that double as headlines and rumor seeds. No clocks. Needs a new faction template.
- **Rumors.** 3-4 per district plus a city-wide table. Each rumor is a hook plus a detail (revealed on investigation or a second roll), tagged true, false or half-true, and points to a real place or NPC with a lead.
- **NPCs.** Only people important enough to be named get notes. Unnamed folk stay as a line in the settlement note. Card and standard NPCs are written by the settlement skill in the `npc` skill's format with no per-NPC interview. Major NPCs are listed as recommendations and run through `/npc`. The reuse-before-inventing check applies.
- **Diagram.** A Mermaid routes diagram with labeled edges (route or transit type) plus a geography paragraph, and a second Mermaid graph of NPC and faction relationships. No `mapgen` work.
- **Persistence.** A short "appeared in play" section so improvised places become notes. A "status quo" line per place and faction.
- **Supporting pieces:** settlement and faction templates, `tools/check_settlement.py`, and a references file of settlement design principles.
- **Open:** hamlet and village structure is our own design; the source articles only say small places need their own treatment. Not yet read: urbancrawl series parts 2-12 and Making Clues part 2.

## Open questions

- What specifically did not work in the earlier `dnd2` attempt?
- Are SVG grid layouts good enough for battle maps, or is richer art wanted later?
- Is there a campaign or session to pilot on? (None yet; use a mock until there is.)

## Decisions log

| Date | Decision |
|------|----------|
| 2026-12-09 | Project lives at the repo root (formerly `dnd-obsidian/`); each folder under `vaults/` is an independent Obsidian vault. |
| 2026-12-09 | `vaults/raxivort` was an exploration prototype only. It will not be used for play. Lessons carry into the real campaign vault. |
| 2026-12-09 | One vault per campaign with World / Story / Sessions layers, viewed as separate graphs via folder filters saved as bookmarks. One-way link rule: Sessions to Story to World. |
| 2026-12-09 | Places reference random-encounter tables through a `tables` property. Tables live in `World/Tables/`. |
| 2026-12-09 | Ruleset is 5.5e (2024). Table is in person with paper maps and minis, so maps print as SVG at 1 inch per square. |
| 2026-12-09 | Battle maps: generate SVG/grid layouts with `tools/mapgen.py`. Dungeon Scrawl file generation is out of scope. |
| 2026-12-09 | Milestone leveling, balance by CR, not XP. Encounter guide uses the lazy encounter benchmark (ceiling, standard at about half, single-monster cap). |
| 2026-12-09 | Dungeon design follows The Alexandrian's node-based rules: 2+ entrances, a loop, pull/push rooms, three clues per secret, inhabitant timelines and toolboxes, an active premise with 2+ hooks. |
| 2026-12-09 | Link rule refined: World notes may point at Story threads via the `threads` property only; body links from World to Story stay forbidden. Sites are linked from their parent location. |
| 2026-12-11 | Clue design belongs to story prep (conclusions, clue count and types, leads, revelation list, exculpatory clues). Dungeon, settlement and npc skills host clues in slots and share `library/Clues.md`. |
| 2026-12-11 | Districts are too thin as one note, so there is a `district` skill (also standalone): every place keyed in full as its own note (numbered areas, staff and patrons by time, local secret or hook, priced stock), proprietor cards plus 1-2 standard NPCs, relationships graph, 2-3 situations. The settlement skill makes a skeleton, pauses for approval, then fans out one subagent per district with a context packet. `tools/check_district.py` and `tools/settlement_lib.py` added. |
| 2026-12-11 | Settlements live in `World/Settlements/<Name>/`; one skill with size tiers; shops carry inventory; cities get 6-8 districts. See "Settlement skill requirements". |
| 2026-12-11 | Description rules go in a separate `library/Description.md`, not in `Voice.md`. |
| 2026-12-09 | Simplify: coarser notes, minimal required properties, about five core skills, scripts for deterministic work, spike battle maps early. Nightmare and the Nexus is test data, not a migration target. |

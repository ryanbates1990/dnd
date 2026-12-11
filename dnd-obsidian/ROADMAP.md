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

## Phase 0: Spikes and foundations

- [x] **Battle map spike:** `tools/mapgen.py` renders a JSON room layout to a printable SVG (1 square = 1 inch by default; walls, doors, corridors, feature markers, legend). Rendered and checked with `tools/examples/maggot-lair.json`. Dungeon Scrawl dropped. Next: have the `dungeon` skill emit these layouts, and try richer features (stairs, water, pits).
- [x] Vault checker `tools/check_vault.py`: frontmatter parses, `type`/`status` present, wikilinks resolve, duplicate names, one-way layer rule, orphans
- [x] Note templates in `library/templates/` (location, site, npc, thread, table, prep, recap) with the minimal property set and a summary line
- [x] Graph bookmarks in `library/obsidian/bookmarks.json` (World, World + tables, Story, Session); copied into `vaults/raxivort/.obsidian/` for testing. Needs a check in Obsidian (reload, open the Bookmarks panel).
- [x] Voice seed `library/Voice.md` (shared by every vault; a vault can override it): traits, anti-patterns (generic AI prose in some old district notes), and verbatim samples from the DM's own writing
- [x] Balance: the table uses milestone leveling and balances by CR, so `tools/encounter_budget.py` implements the CR-based "lazy encounter benchmark" (ceiling, standard, single-monster cap) and `library/balance/Balance.md` documents it. The XP table was dropped. Damage-by-level for hazards is still TODO (see Later).
- [x] Decide edition: 5.5e (2024 rules)

## Phase 1: Core skills (target: about five)

- [ ] **recap**: rough notes in, narrative summary out, plus state updates (thread status, secrets revealed, NPC status) and stubs for new entities
- [ ] **prep**: session plan, scenes with tiered checks scaled to level, NPCs; reads party, threads, and voice
- [x] **dungeon** (built; tested as a registered `/dungeon` skill in a separate session: tie-in question, normal run, and no-overwrite all passed; fixes from that test applied, including `tools/check_site.py`, an ask-before-variant rule, a thread-consistency check, and a stricter tie-in gate; monsters now link to SRD statblock notes pulled by `tools/statblock.py`): `.claude/skills/dungeon/` with references for node-based design principles (from The Alexandrian), 2024 statblocks, and map layout. Produces a site note (story tie-in, inhabitants with timelines and toolboxes, pull/push rooms, three clues per secret, CR check), `map.json`, `map.svg`, and a Mermaid node diagram. Tested against `vaults/_sandbox` (The Hollow Mill Cellars). Not yet tested: a second, genuinely different design on the same prompt (variant path), and the Hollow Mill Cellars sandbox site predates the statblock-link rule and fails `check_site.py` until its monsters are linked.
- [x] **npc** (built, not yet tested in a fresh session): `.claude/skills/npc/` with `references/npc-format.md`, tiers (card, standard, major), a short interview skippable with "go for it", `tools/check_npc.py`, and a rewritten `library/templates/npc.md` plus `villain.md` for Story-layer companions. The dungeon skill now interviews first (skippable) and writes site NPCs to `World/Sites/<Site>/NPCs/`. Sandbox retrofit: Mother Loam (standard), Aulune (major), Maren Voss (standard).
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
- [x] **Creature personhood** (addressed by the `npc` skill: arrival line, talk options with DCs, fight reactions; revisit after real play): give dungeon inhabitants more personality, especially bosses and the final encounter. Explore short dialogue options (what they want, what they say when the party arrives, bargains, threats, how they react when losing or at half HP, last words), voiced to `Voice.md`, so a fight can become a conversation. Decide whether this lives in the site template's Inhabitants section, in the statblock notes, or in a new `npc-voice` step of the dungeon skill.

## Open questions

- What specifically did not work in the earlier `dnd2` attempt?
- Are SVG grid layouts good enough for battle maps, or is richer art wanted later?
- Is there a campaign or session to pilot on? (None yet; use a mock until there is.)

## Decisions log

| Date | Decision |
|------|----------|
| 2026-12-09 | Project lives in `dnd-obsidian/`; each folder under `vaults/` is an independent Obsidian vault. |
| 2026-12-09 | `vaults/raxivort` was an exploration prototype only. It will not be used for play. Lessons carry into the real campaign vault. |
| 2026-12-09 | One vault per campaign with World / Story / Sessions layers, viewed as separate graphs via folder filters saved as bookmarks. One-way link rule: Sessions to Story to World. |
| 2026-12-09 | Places reference random-encounter tables through a `tables` property. Tables live in `World/Tables/`. |
| 2026-12-09 | Ruleset is 5.5e (2024). Table is in person with paper maps and minis, so maps print as SVG at 1 inch per square. |
| 2026-12-09 | Battle maps: generate SVG/grid layouts with `tools/mapgen.py`. Dungeon Scrawl file generation is out of scope. |
| 2026-12-09 | Milestone leveling, balance by CR, not XP. Encounter guide uses the lazy encounter benchmark (ceiling, standard at about half, single-monster cap). |
| 2026-12-09 | Dungeon design follows The Alexandrian's node-based rules: 2+ entrances, a loop, pull/push rooms, three clues per secret, inhabitant timelines and toolboxes, an active premise with 2+ hooks. |
| 2026-12-09 | Link rule refined: World notes may point at Story threads via the `threads` property only; body links from World to Story stay forbidden. Sites are linked from their parent location. |
| 2026-12-09 | Simplify: coarser notes, minimal required properties, about five core skills, scripts for deterministic work, spike battle maps early. Nightmare and the Nexus is test data, not a migration target. |

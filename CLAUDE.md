# dnd-obsidian

Tooling and notes for cutting D&D prep time. Each folder under `vaults/` is a standalone Obsidian vault (one per campaign or one-shot). Claude skills in this project assist session planning by reading and writing vault notes.

See [ROADMAP.md](ROADMAP.md) for planned work and open questions.

## Principles

- **Plan-assist, not improv.** Skills help the DM prep sessions. Notes must be navigable and quick to reference mid-session.
- **Notes are ground truth.** Read the vault for party, story, and world state. Never rely on memory of earlier conversations.
- **Drafts vs. canon.** Anything generated gets `status: draft` in frontmatter. Only the DM promotes it to `status: canon`. Never overwrite canon notes without asking.
- **Match the DM's voice.** Read the shared `library/Voice.md` (or the vault's own `Voice.md` if it has one) before writing read-aloud text.
- **Shape descriptions and clues by the shared guides.** `library/Description.md` (how read-aloud is structured) and `library/Clues.md` (clue types, leads, three independent routes). Voice sets tone; Description sets shape.
- **Balance is looked up, not improvised.** Use `library/balance/Balance.md` (or the vault's `Rules/Balance.md` if it overrides it) for DC tiers, damage by level, and encounter budgets.

## Layout

```
  CLAUDE.md
  ROADMAP.md
  vaults/
    <campaign>/        <- open this folder in Obsidian as a vault
```

you can ignore legacy_notes unless pointed there directly

Planned structure inside each vault. Three layers, each viewable as its own graph by filtering on folder:

```
World/      Regions, Locations, Settlements (hamlet to city), Sites (dungeons + rooms), NPCs, Factions, Items, Tables, StatBlocks   <- what exists in the world
Story/      Arcs, Threads, Secrets/Clues, Villains (story role), Party/ (PC hooks and arcs)                    <- what the campaign is about
Sessions/   Session_NN/ prep.md + recap.md                                                             <- what happens at the table
Home.md
```

Note templates live once in `library/templates/` and are read by the skills; vaults do not carry copies. Voice (`library/Voice.md`) and balance (`library/balance/Balance.md`) are shared the same way; a vault overrides either by adding its own `Voice.md` or `Rules/Balance.md`. Only `Home.md` (party, system, leveling) is always per vault.

**Link direction rule:** Sessions link to Story and World. Story links to World. World never links to Story or Sessions in body text; the one exception is the `threads` frontmatter property on World notes (sites, NPCs, locations). This keeps the World graph a clean, timeless map; secrets and agendas about world entities live in Story notes that point at them.

**Tables:** random-encounter tables (combat and non-combat) are notes in `World/Tables/` with `type: table`, `kind`, `terrain`, and `dice`. Regions, locations, and sites reference them through a `tables: ["[[...]]"]` property. Table rows link to statblocks and NPCs.

## Note conventions

- Every entity note has frontmatter with a minimal set: `type`, `status`, `parent`, `threads`. Other properties are optional. Quote wikilinks in frontmatter (`"[[Name]]"`). Never use a bare `?`; leave the value empty instead.
- Start each note with a 2-3 line summary so it can be scanned quickly and loaded cheaply.
- Prefer coarse notes: one note per site with a heading per room, one secrets table per thread. Split out a room or entity only when it gets complex. Link to sections with `[[Site#Room 4]]`.
- Deterministic work (frontmatter validation, link checks, encounter CR guides, DC lookups) belongs in scripts under `tools/`, not in skills.
- Link entities with `[[Wikilinks]]`. Wikilinks only resolve inside one vault, so never link across vaults.
- Read-aloud text goes in `>` blockquotes.
- DM-only asides use inline code: `` `GM Note:` ``.
- Checks are tiered: list the skill and DC, then what each tier reveals.
- Statblocks are 5e Markdown, one creature per file. Official (SRD) creatures live once in the vault-wide `World/StatBlocks/`; homebrew, reskins, and NPC statblocks live in the site's own `StatBlocks/`. A site note embeds what it uses with `![[Creature]]` under `## Statblocks`. A unique homebrew NPC's statblock is named `<Name> (npc).md` so note names stay unique.
- NPC notes have a tier (card, standard, major) and a scannable top: Look, Ideal / Bond / Flaw (one line each), Wants / Fear / Secret, Voice and mannerism. A dungeon puts its named NPCs in `World/Sites/<Site>/NPCs/` next to `StatBlocks/`; standalone NPCs go in `World/NPCs/`. A villain's story role lives in `Story/Villains/<Name>.md`, never in the World note. See `.claude/skills/npc/references/npc-format.md`.
- Generation skills (`dungeon`, `npc`) ask one batch of interview questions first unless the DM says "go for it".
- Session folders hold `prep.md` (scenes and plot points) and `recap.md` (narrative summary, written after play).

## Source material

The legacy notes live in `legacy_notes/Nightmare and the Nexus/` and `legacy_notes/One_Shots/`. `Raxivort` is the best example of the DM's current prep style. Migrate from these rather than editing them in place.

## Git

Obsidian's per-user state (`.obsidian/workspace*.json`) is ignored. The repo sits in OneDrive, so watch for sync conflict duplicates.

## Other

- Be sure to interview me to iron out details/decision while in planning mode. You are uncovering/building the requirements, not me
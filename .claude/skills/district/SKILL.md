---
name: district
description: Design one district of a D&D city as draft notes in a campaign vault: a district index (character, customs, relationships, situations, rumors, scenic encounters), every place keyed in full as its own note (numbered areas, staff and patrons by time of day, a local secret or hook, priced stock for inns and shops), and a cast of NPCs. Used by the settlement skill to fill each district of a city, and on its own to add a new district or deepen an existing one.
---

# district

Fills one district of a settlement. The goal is less prep time, but a district must be rich enough to run from: every place is keyed in full, with its own cast, a secret or hook, and a way for the party to get involved. Read `references/district-design.md` before designing, `../npc/references/npc-format.md` before writing any NPC, `library/Clues.md` before placing clues or rumors, and `library/Description.md` before writing read-aloud text.

All paths are relative to the repo root. `<vault>` is a folder under `vaults/`. A district lives at `<vault>/World/Settlements/<Settlement>/Districts/<District>/`.

## Modes

- **Orchestrated.** The settlement skill hands you a **context packet** (below). Do not interview. Write the district, verify, and return a report.
- **Standalone, new.** The DM asks to add a district to an existing settlement. Read the hub, then ask one interview batch.
- **Standalone, expand.** The district exists. Ask before touching a `status: draft` note; never touch `status: canon`. New places and NPCs are new files; never overwrite.

### Context packet (orchestrated)
The packet carries: the settlement hub path and a short summary; the district's name, tags, and role in the city; what the DM wants in it; the faction presence and next moves that touch it; the **clue slots** assigned to it (source, type, and lead for each); **reserved names** (every NPC and place already used in the settlement, which you must not reuse); one-line summaries of the neighboring districts (so yours does not repeat them); and the output folder. If a packet field is missing, read the hub and infer; say what you inferred.

## 1. Load context

- Read the settlement hub, the thread's secrets and "Plan if the party does nothing" (if the hub has `threads`), the factions in the hub's `factions` property, `<vault>/Voice.md` if present else `library/Voice.md`, `<vault>/Rules/Balance.md` if present else `library/balance/Balance.md` (prices and DCs), and `<vault>/Home.md`.
- List the vault's NPCs and places so you do not collide with them and can reuse a fitting NPC (reuse before inventing, per the npc skill).
- A flat district note (`Districts/<District>.md` rather than a folder) is the old layout: tell the DM and ask whether to rebuild it as a folder. Do not edit it in place.

## 2. Interview (standalone only, skippable)

Skip if the DM says "go for it", "just draft", or "no questions". Otherwise ask **one batch of at most 4 questions** with `AskUserQuestion`, recommended first, and write nothing until it is answered:
1. **Role in the city:** what this district is, who lives here, and why the party comes.
2. **Tone and tags:** the feel, plus class, culture, trade, and religion.
3. **Must-haves:** places, NPCs, or situations to include or avoid, and any thread secret or faction move to seed.
4. **Size:** four to six places (default five).

## 3. Design

Follow `references/district-design.md`. In order:
1. **Character and texture:** blurb, tags (class, culture, trade, religion), status quo, why come here, 2-3 customs, history in a line.
2. **Places:** four to six, each a place note keyed in full. Mix types and tiers. At least one landmark. Inns, taverns, and shops get priced stock from `Balance.md` (4-6 core items, 1-3 notable; invented prices marked "DM call").
3. **Keying each place:** 3-8 numbered areas (most useful line first; read-aloud for key areas only; delete empty lines); staff and patrons by time of day; a proprietor card; a **local secret or hook** (a clue slot, a faction presence, or a small situation); a Mermaid layout when there are four or more areas.
4. **Cast:** a card for every proprietor; one or two standard NPCs who connect places and factions (reuse an existing NPC if one fits); a **relationships** Mermaid graph in the district note. Write the notes yourself, following `../npc/references/npc-format.md`, without a per-NPC interview. A major NPC is a recommendation for `/npc`, not written here.
5. **Situations:** two or three live situations (what's happening, who, a three-step escalation, how the party can get involved, what faction move or thread secret it ties to).
6. **Rumors and scenic encounters:** 3-4 rumors (hook / detail, tagged true, false, or half-true, each pointing to a real note) and 3-4 scenic encounters marked conflict or color.
7. **Clue slots:** realize every slot the packet assigns you exactly: create the named NPC, rumor, or notice, in the stated type, with the stated lead. Do not add or drop slots; report any you cannot place.

## 4. Write the files

- `Districts/<District>/<District>.md` from `library/templates/district.md`, `status: draft`. Set `parent` to the hub, tags, and `threads`.
- `Districts/<District>/Places/<Place>.md` from `library/templates/place.md`, one per place, `parent` the district note.
- `Districts/<District>/NPCs/<Name>.md` from `library/templates/npc.md`: proprietors' `parent` is their place note; key NPCs' `parent` is the district note. Each parent must link its NPCs.
- The district note links every place; the place note links its proprietor and staff.
- Standalone, new: add `- [[<District>]]: <tags, one line>` to the hub's `## Districts` list. This is the only edit to an existing note; show it.

Rules:
- **Never overwrite an existing file.** Note names must be unique in the vault, so check before naming.
- Link rule: a World note references Story notes only through the `threads` property. Name the thread in plain text in the body.
- Read-aloud follows `Voice.md` and `library/Description.md`. Avoid the phrases under "Avoid" in `Voice.md`.

## 5. Verify and report

```
python tools/check_district.py "<vault>/World/Settlements/<Settlement>/Districts/<District>"
python tools/check_vault.py <vault>
```

Fix every error you caused. Then report briefly, in this shape so the settlement skill can merge it: district name and one-line character; places (name, type, tier); NPCs (name, tier, role); each clue slot realized (source, where it is, its lead); anything you could not place; names you used; invented prices to review; and open decisions.

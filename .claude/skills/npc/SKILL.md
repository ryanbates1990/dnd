---
name: npc
description: Draft a D&D NPC note for a campaign vault (quest-giver, villain, boss, shopkeeper, lieutenant) with look, ideal/bond/flaw, wants/fear/secret, voice and mannerism, taglines, and for major NPCs an arrival line, talk options with DCs, and fight reactions. Use when the DM asks to create, flesh out, or voice an NPC or villain. Asks a short interview unless the DM says "go for it".
---

# npc

Drafts an NPC note the DM can run from at the table. The goal is less prep time, so the top of the note must scan in seconds. Read `references/npc-format.md` before writing. All paths are relative to the repo root; `<vault>` is a folder under `vaults/`.

## 1. Resolve the vault and load context

- Use the vault the DM names. If there is more than one, ask which.
- Read `<vault>/Voice.md` if the vault has one, otherwise `library/Voice.md`, and `<vault>/Home.md` if the NPC may fight (`party_level`, `party_size`). If the prompt names a location, site, or thread, read it (and the thread's secrets table). Read `<vault>/Rules/Balance.md` if present, otherwise `library/balance/Balance.md`, for DCs. Read `library/Description.md` for Look and the arrival line, and `library/Clues.md` if the NPC holds any thread secret.
- **Reuse before inventing.** List the NPCs already in the vault (`World/NPCs/` and every `World/Sites/*/NPCs/`; read each one's top lines). A recurring cast gives players shared history and makes a person feel real, so if an existing NPC could plausibly fill the role (same faction, location, or thread; or a minor face who could be promoted), offer them first, and say what would change (new agenda, new scene, higher tier). Only draft a new NPC if none fits or the DM prefers it, and say in the report which existing NPCs you considered. With "go for it", pick the best fit if there is a strong one, otherwise draft new and note why.
- If the note already exists, do not overwrite it. If it is a `status: draft` note, ask before expanding it in place; never touch `status: canon`.

## 2. Interview (skippable)

Skip this step if the DM says "go for it", "just draft", or "no questions", or if the prompt already answers it. Otherwise ask **one batch of at most 4 questions** with `AskUserQuestion`, recommended answer first, and write nothing until it is answered:
1. **Role and relationship:** their role in the scene (quest-giver, obstacle, informant, rival, boss) and any tie to the party or a PC.
2. **Want and hide:** what they want, and what they would never admit.
3. **Voice:** how they sound, or "someone from my table".
4. **Combat (ask only if they could fight):** how capable they are and how they fight.

If the reuse check in step 1 found a plausible existing NPC, make question 1 "reuse [[Name]] or create someone new?" (recommend reuse). Merge or drop questions to stay at four.

## 3. Decide tier, state assumptions, draft

Pick the tier by role (boss, faction leader, key NPC or villain: **major**; lieutenant, talker, quest-giver, recurring face: **standard**; minor named person: **card**). State in one short block: tier, role, location and parent, what you inferred. Then draft without waiting.

## 4. Write the note

- Start from `library/templates/npc.md`, keeping only the sections the tier uses. `status: draft`.
- Fill the quick view first: Look, Ideal, Bond, Flaw, Wants, Fear, Secret, Voice, Mannerism. One line each, specific to this person.
- Standard and major: fill **Key Info** first (what the party should get from this NPC; clues as `type: fact → lead` per `library/Clues.md`, never a single-route chokepoint), then Knows. Add **Actions** and **Resources** only when they apply; omit the section otherwise. Roleplay tips are two or three bullets, each a different category, with no repeats of Voice, Mannerism, or I/B/F. Look is one or two sentences (action, clothing, one trait).
- Taglines and arrival line in the DM's voice. Avoid the phrases under "Avoid" in `Voice.md`.
- Major tier: Talk options (at least a Bargain row, each with an offer, fear, lever, skill and DC) and Fight reactions. Ask the dungeon or the DM whether the NPC is talkable; if not, the options are what the party could try and why it fails.
- If the NPC can fight: link a statblock in the `statblock` property. Pull an official creature once with `python tools/statblock.py "<Creature>" "<vault>/World/StatBlocks"`, then write a small local note `<Name> (npc).md` (in the site's `StatBlocks/`, or `World/StatBlocks/` for a standalone NPC) that embeds it with `![[Creature]]` and lists any reskin changes; the `statblock` property links that note. If the creature is not in the SRD (exit 2), write a full homebrew statblock per `.claude/skills/dungeon/references/statblock-2024.md`, also named `<Name> (npc).md` so note names stay unique. Numbers never go inline in the NPC note.
- Location: `World/NPCs/<Name>.md`, or `World/Sites/<Site>/NPCs/<Name>.md` for a site's inhabitants.
- Link the NPC from its parent location or site note (append to its `## NPCs` or Inhabitants list). This is the only edit to an existing note; show it.
- Link rule: never wikilink a Story note in the body. Name the thread in plain text; the `threads` property carries the link.
- Story role is not written here. If the DM asks, offer a Story-layer note from `library/templates/villain.md` in `Story/Villains/`. Do not write monologues.

## 5. Verify and report

```
python tools/check_npc.py "<path to the note or folder>"
python tools/check_vault.py <vault>
```

Fix every error you caused. Then report briefly: tier and why, the quick view in one line, anything assumed, homebrew statblocks needing review, and open decisions.

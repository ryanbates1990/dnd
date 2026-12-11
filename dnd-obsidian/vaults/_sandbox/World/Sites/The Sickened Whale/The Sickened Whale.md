---
type: site
status: draft
parent: "[[The Astral Drift]]"
threads: ["[[The Whale's Plea]]"]
tables: []
size_class: session
party_level: 6
party_size: 4
quest_launcher: "[[Aulune]]"
---
> **Summary:** The inside of [[Aulune]], an astral whale dying of a cold that started in her heart. Myconids moved in to eat the frost, and their spores are turning her gut into a garden. A shard of demon-ice in the heart is the real cause, and it ties her to the ice demon the party will face later.

# The Sickened Whale

## Story tie-in
Thread: The Whale's Plea (see the `threads` property).
- **Active premise:** the party hears a slow, frightened song in their heads and sees a whale the size of a village drifting toward them, trailing frost and listing. She opens her maw and asks them in. If they refuse, she keeps drifting closer.
- **Hook 1:** [[Aulune]] asks for help in her own voice. She cannot reach the cold in her heart, and she offers warmth and a debt.
- **Hook 2:** frost-rimed spores drift out of the blowhole and settle on the party's ship, and the crew start to cough and go grey. The spores burn off in firelight.
- **If a hook is rejected:** re-offer it unchanged. By the timeline in the thread, the whale sinks lower each day.
- **What the party gains:** cold resistance and a one-time ally against the ice demon, an item, consumable fire-weapons, a hoard, and the demon's mark to follow.

## Overview
- **Original purpose:** a living vessel and migrating home; passengers have ridden whales through the Astral Drift for ages.
- **Current state:** a shard of demon-ice in the heart is freezing her from within. A myconid Circle moved into the throat and gut to feed on the frost; their spores spread past them, and fungus now grows on her ribs.
- **Size class:** session (10 rooms).
- **Resupply and retreat:** the Myconid Grove (3) is safe if Mother Loam is friendly. Leaving through the maw (1) or blowhole (10) costs half a day's drift, and by the thread's timeline the cold deepens a little.

![[map.svg]]

## Node diagram
```mermaid
flowchart LR
  R1["1. Maw Landing"]
  R2["2. Throat Garden"]
  R3["3. Myconid Grove"]
  R4["4. Ribcage Vault"]
  R5["5. Gut Sump"]
  R6["6. Heartfire Chamber"]
  R7["7. Tail Breach"]
  R8["8. The Frozen Heart"]
  R9["9. Swallowed Hoard"]
  R10["10. Blowhole Chimney"]
  E1(["The maw"])
  E2(["The blowhole"])
  E3(["Tail breach (frost rift)"])
  R3 --- R4
  R1 --- R2
  R6 --- R8
  R4 --- R5
  R5 --- R7
  R10 --- R4
  R1 --- R3
  R4 --- R9
  R7 --- R8
  R2 --- R3
  R5 --- R6
  R4 --- R6
  R3 --- R9
  R2 --- R4
  E1 --> R1
  E2 --> R10
  E3 --> R7
```

## Entrances
1. **The maw** (main): the whale opens her jaws; the party floats into Room 1.
2. **The blowhole** (unusual): a warm updraft above the whale's back; a climb or fly-in to Room 10.
3. **Tail breach** (unusual): a frost rift near the tail where winter wolves came through; reaches Room 7.

## Inhabitants
### Myconid Circle
- **Goal:** keep eating the frost and keep their home alive. They fear the demon-ice more than the party.
- **Day 0 / Day 1 / Day 2:** Day 0 they feed at the heart, Day 1 they seal the grove, Day 2 their spores overgrow the gut and the whale loses balance.
- **Reaction trigger:** loud violence or fire in the grove; they flood it with Pacifying Spores.
- **Toolbox:** [[Mother Loam]] (elder, see her NPC note), two [[Myconid Sprout]]s, rapport spores for talking, knowledge of the heart, a safe place to rest.
- **If beaten or fleeing:** the sprouts scatter and Mother Loam sues for peace; they will take the party to the heart if it spares the whale.

### Spore servants
- **Goal:** none; the fungus spreads them toward warmth.
- **Day 0 / Day 1 / Day 2:** Day 0 they stay in the throat, Day 1 they reach the ribcage, Day 2 they are thick in the gut.
- **Reaction trigger:** warm bodies and noise.
- **Toolbox:** numbers, slow slams, and bursting into spores.
- **If beaten or fleeing:** they do not flee; fire is the party's best tool.

### The Rimebloom
- **Goal:** protect the shard; it was a patch of heart-moss turned to rime by the demon-ice.
- **Day 0 / Day 1 / Day 2:** Day 0 it freezes the heart, Day 1 it breeds [[Ice Mephit]]s, Day 2 it opens the tail rift to let the wolves in.
- **Reaction trigger:** anyone touching the shard or entering Room 8.
- **Toolbox:** a [[Shambling Mound]] body reskinned as rime-moss, four [[Ice Mephit]]s, frost that heals it.
- **If beaten or fleeing:** the mephits flee through the rift; the rimebloom regrows in a day unless the shard is removed.

### The Heartfire (whale's immune response)
- **Goal:** burn everything foreign. It doesn't know the party from the frost.
- **Day 0 / Day 1 / Day 2:** Day 0 it flares, Day 1 it burns the nearest myconids, Day 2 it hunts through the gut.
- **Reaction trigger:** anything cold or anyone attacking it.
- **Toolbox:** a [[Fire Elemental]] with the whale's heat; calms if shown the shard or sung to.
- **If beaten or fleeing:** it retreats to the heart chamber and smolders.

### Gut dwellers
- **Goal:** eat; the gut is swollen and the food has changed.
- **Toolbox:** an [[Otyugh]] and two [[Spore Servant]]s.
- **Reaction trigger:** the smell of meat. It can be bargained with using rations.

### Osric Teague
- **Goal:** get out alive and carry the shard to the ice demon to clear his debt.
- **Toolbox:** [[Osric Teague]] (a navigator, see his NPC note), a map of the passages, and a demon-token that lets the shard be seen from outside.
- **Reaction trigger:** the party moves toward the heart without him, or someone else touches the shard.
- **If beaten or fleeing:** he runs for Room 8 and tries to grab the shard in the chaos.

### Winter wolf pack
- **Goal:** come through the frost rift, kill the heat, and report to the demon.
- **Toolbox:** two [[Winter Wolf]]s with a frost breath and a rime-scarred leader.
- **If beaten or fleeing:** one wolf bolts back through the rift to the demon.

## Rooms
Entrance area and key rooms in full; everything else terse.

### 1. Maw Landing
**Role:** pull. **Type:** barrier. **Exits:** 2 (Throat Garden), 3 (Myconid Grove), the maw.

> You drift past rows of baleen as long as barn doors, each one furred with grey mold. Her jaw closes behind you with a sound like a cathedral door. The floor is a ridge of wet pink muscle, and every step squelches. Somewhere ahead a single note repeats, low and frightened, and the note carries on your breath. A fungus the size of a dog sits in the corner and screams when you get near. The air is warm, and in the spaces between the baleen, frost grows in clean straight lines.

- **Skill (DC):** Nature DC 13 spots the shriekers before they scream.
- **Contents:** [[Shrieker Fungus]] x2, [[Violet Fungus]] x1 (alarm and a nuisance).
- **Clues:** Aulune's song repeats "stay, small lights" (secret 3).
- `GM Note:` the shriekers alert Room 2 if they scream.

### 2. Throat Garden
**Role:** push. **Type:** barrier. **Exits:** 1, 3, 4.

- Fungal shelves grow over the ribs; the ground is soft and the air sweet and wet.
- **Contents:** 6 [[Spore Servant]]s, 2 [[Violet Fungus]]s (a fight, but they are slow).
- **Clues:** spore growth is thickest where the ribs are rimed with frost; frost shows under the moss (secret 1).
- `GM Note:` fire clears them fast. They drift toward noise.

### 3. Myconid Grove
**Role:** pull. **Type:** destination. **Exits:** 1, 2, 4, 9.

- A calm side-pocket; the myconids tend a pool of warm sap and a ring of glowing caps.
- **Contents:** [[Mother Loam]] and two [[Myconid Sprout]]s. Optional social scene; a fight only if provoked.
- **Skill (DC):** Insight DC 12 reads that she is afraid for the whale; Persuasion DC 13 earns her aid.
- **Clues:** "We came for the frost" (secret 1); she says the heart is where it starts.
- **Rest:** a safe long rest here if Mother Loam is friendly.

### 4. Ribcage Vault
**Role:** both. **Type:** destination. **Exits:** 2, 3, 5, 6, 9, 10.

> The ribs rise like the nave of a drowned church, and a ladder of bone runs up to a dark gap overhead. Old passengers carved names into the bone, and fresh lichen has grown over most of them. A cold draft runs along the floor and your breath fogs, but a few ribs still glow faintly warm. Between them a bowl of tide-pools holds drifting motes of starlight, and when you step toward one, it brightens like it is looking back. The whale's heartbeat is slow, and in the pause between beats nothing moves.

- **Skill (DC):** Perception DC 13 finds the whale's memory-light in the tide-pools, which shows her healthy years (secret 3).
- **Contents:** none. The hub of the site.
- `GM Note:` the ladder leads to the blowhole (10).

### 5. Gut Sump
**Role:** push. **Type:** barrier. **Exits:** 4, 6, 7.

- A cavern of swollen tissue; the floor is thick, sour, and warm. An [[Otyugh]] is wallowing in it.
- **Contents:** [[Otyugh]] and 2 [[Spore Servant]]s. The Otyugh can be fed instead of fought (Animal Handling DC 14 with rations).
- **Clues:** a rime-crusted corpse of a passenger wears a demon-mark and clutches a journal (secret 2).

### 6. Heartfire Chamber
**Role:** push. **Type:** barrier. **Exits:** 4, 5, 8.

> A wall of warm light hangs in the air, and it takes a moment to see it is a person-shaped flame. It hums the whale's note, but louder, and the walls shed steam. Frost cracks off the floor where it walks. When it turns toward you its face is a ring of white fire with no eyes. The air shimmers and the floor under your feet is hot enough to be uncomfortable. Beyond it the passage narrows toward the heart, and the cold on the far side reaches your skin like a hand.

- **Skill (DC):** Arcana DC 14 or a sung answer to the whale's note calms it; it then guides the party. Insight DC 13 reads that it fights cold, not warm bodies.
- **Contents:** [[Fire Elemental]] (the whale's immune response). Avoidable.
- **Clues:** it flares at the sight of rime, which shows the cold is the sickness (secret 1).
- **Reward:** if calmed, it gives a Heartfire Seed (see rewards below).

### 7. Tail Breach
**Role:** both. **Type:** destination. **Exits:** 5, 8, tail rift.

- A ragged hole in the whale's flank opens on white nothing. The frost rift is a seam of blue light, and the cold breath of it is bitter.
- **Contents:** 2 [[Winter Wolf]]s.
- **Clues:** the rift is edged with the same rune as the corpse in Room 5 (secret 2).
- `GM Note:` if the party entered from here, the wolves are waiting; otherwise they come looking.

### 8. The Frozen Heart
**Role:** pull. **Type:** destination. **Exits:** 6, 7.

> The heart is the size of a house and it beats once for every twenty of your own. Rime has crusted over it in plates, and in the middle, driven deep like a thorn, is a shard of blue-black ice with a rune cut into its face. Wherever the rune glows, a mat of pale moss grows. The moss shudders when you enter. Something in the ice is looking, and the cold on your teeth tastes like iron. Four small shapes with wings of frost unfold from the plates and hiss.

- **Contents:** the Rimebloom ([[Shambling Mound]], reskinned as rime-moss) and 4 [[Ice Mephit]]s.
- **Clues:** the shard itself is the demon's mark (secret 2).
- **Hazards:** the shard deals 5 (2d4) cold damage to any who touch it unprotected. Removing it takes a DC 14 Athletics or Arcana check and a turn.
- `GM Note:` removing the shard stops the cold and wakes the whale's healing; it also gives the party the demon's mark.

### 9. Swallowed Hoard
**Role:** pull. **Type:** destination. **Exits:** 3, 4.

- A drift of trinkets, bones, and wreckage from ages of passengers.
- **Contents:** treasure (see rewards). [[Osric Teague]] has camped here for three weeks.
- **Skill (DC):** Investigation DC 13 finds the good pieces.

### 10. Blowhole Chimney
**Role:** pull. **Type:** destination. **Exits:** 4, the blowhole.

- A warm updraft; spores drift upward in a column. The whale's breath is a long slow sigh.
- **Clues:** the warm light here is Aulune's breath, strong where the frost has not reached (secret 3).
- `GM Note:` a way in or out, and a way to meet the whale from the top.

## Rewards
Large and aimed at the ice demon. All are DM-tuned drafts; check against the 2024 DMG.
- **Starwarm Mantle** (rare, attunement): wearer has resistance to cold damage. Found in the Swallowed Hoard (9).
- **Heartfire Seeds** x4 (consumable): a seed coats a weapon for 1 minute; hits deal an extra 2d6 fire damage. Given by the calmed Heartfire (6) or found in the hoard.
- **Aulune's Warmth** (boon): if the shard is removed, each party member gains resistance to cold damage until their next long rest, once.
- **Aulune's Call** (boon): once, Aulune can arrive to aid the party in a fight against the ice demon. DM decides the effect.
- **Demon's mark and rune** (information): the shard and the journal in Room 5 give the demon's mark. Carrying it lets the party find the demon's lair, and if the demon holds the shard, it can be bargained with or tracked.
- **Hoard** (9): about 1,200 gp in goods and 2 potions of resistance (cold). Placeholder.

## Secrets seeded
Three clues per secret, in different rooms. Never depend on a secret door.

| Secret | Clue 1 (room) | Clue 2 (room) | Clue 3 (room) |
|--------|---------------|---------------|---------------|
| 1. The cold is the sickness; the myconids came to eat the frost | Room 2 (frost under the moss) | Room 3 (Mother Loam: "we came for the frost") | Room 6 (the Heartfire flares at rime) |
| 2. A shard of demon-ice in the heart ties Aulune to an ice demon | Room 5 (rime-crusted corpse with the demon-mark) | Room 7 (the same rune at the rift) | Room 8 (the shard itself) |
| 3. Aulune can be healed and will repay; the myconids can be moved without a fight | Room 1 (her song: "stay, small lights") | Room 4 (memory-light of healthy years) | Room 10 (her warm breath at the blowhole) |

Fallback if the party stalls: Mother Loam offers to guide them to the heart, and Aulune sings the way.

## Encounters and CR
Party: level 6 x 4 (total levels 24). Ceiling (total CR): 12. Standard (about half): 6. Single monster cap: 9.
Combat count: 4 (Rooms 2, 5, 7, 8), plus 2 avoidable (Rooms 3, 6). Rest: Room 3.

| Room | Monsters | Total CR | Within ceiling |
|------|----------|----------|----------------|
| 1 | 2 [[Shrieker Fungus]], 1 [[Violet Fungus]] (hazard) | 0.25 | yes (easy) |
| 2 | 6 [[Spore Servant]]s, 2 [[Violet Fungus]]s | 2 | yes (easy) |
| 3 | [[Mother Loam (npc)]] and 2 [[Myconid Sprout]]s (social) | 2 | yes (easy) |
| 5 | [[Otyugh]] and 2 [[Spore Servant]]s | 5.5 | yes (standard; avoidable) |
| 6 | [[Heartfire]] | 5 | yes (standard; avoidable) |
| 7 | 2 [[Winter Wolf]]s | 6 | yes (standard) |
| 8 | [[Rimebloom]] and 4 [[Ice Mephit]]s | 7 | yes (boss) |

## Statblocks
Official creatures live in `World/StatBlocks/`; homebrew, reskins, and NPCs live in this site's `StatBlocks/`. Embedded here so the site reads on one page.

### Entrance and garden
![[Shrieker Fungus]]

![[Violet Fungus]]

![[Spore Servant]]

### Myconid Circle and Osric
![[Myconid Sprout]]

![[Mother Loam (npc)]]

![[Osric Teague (npc)]]

### Gut, heart, and tail
![[Otyugh]]

![[Heartfire]]

![[Winter Wolf]]

![[Rimebloom]]

![[Ice Mephit]]

## Review before play
- Homebrew statblocks to review: [[Spore Servant]], [[Myconid Sprout]], [[Mother Loam (npc)]].
- Reskin: the Rimebloom is a [[Shambling Mound]] and the Heartfire is a [[Fire Elemental]]. Official CR values are unverified against the 2024 Monster Manual.
- Reward items are placeholders; tune against the DMG.
- Assumptions made: party level 6 x 4 (Home.md says 3, so it is stale); the ice demon is unnamed; whale is named Aulune.

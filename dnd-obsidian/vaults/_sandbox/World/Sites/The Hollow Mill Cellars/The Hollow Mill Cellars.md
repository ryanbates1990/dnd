---
type: site
status: draft
parent: "[[Millbrook]]"
threads: ["[[The Sleepwalkers of Millbrook]]"]
tables: []
size_class: small
party_level: 3
party_size: 4
quest_launcher: "[[Maren Voss]]"
---
> **Summary:** The cellars under the abandoned Hollow Mill, a mile upstream of [[Millbrook]]. A smuggling crew still uses the upper cellars while a hag in the flooded cistern below rings an old mill bell to call sleepers to her.

# The Hollow Mill Cellars

## Story tie-in
Thread: The Sleepwalkers of Millbrook (see the `threads` property).
- **Active premise:** the sleepwalkers come to the party. That night another sleeper (the innkeeper's daughter) walks past the inn door, humming one low note, bare feet pointed upstream.
- **Hook 1:** [[Maren Voss]] asks the party to find her son Tam. She pays 150 gp and her husband's mill-stone ring.
- **Hook 2:** crates stamped with tallow seals are floating down the river past town; someone is moving goods out of the old mill in a hurry.
- **If a hook is rejected:** re-offer it unchanged. The sleepers walk again each night, and the timeline below keeps moving.
- **What the party gains:** Tam and the other sleepers, 150 gp and the ring, the smugglers' stash (about 300 gp in goods), and a clear spring for [[Millbrook]].

## Overview
- **Original purpose:** cold storage and a spring-fed cistern for a working grain mill, dug into a limestone shelf. A flood bell hung over the cistern to warn the millhands when the spring rose.
- **Current state:** the Tallow Hands smuggling crew use the upper cellars and an outfall to the river. A collapse flooded the lower cistern, where a green hag now lives and rings the bell.
- **Size class:** small (7 rooms).
- **Resupply and retreat:** the hatch cellar (room 1) is quiet if the smugglers do not know the party is here. Retreating to [[Millbrook]] costs a night, and by the timeline below three more people walk out.

![[map.svg]]

## Node diagram
```mermaid
flowchart LR
  R1["1. Hatch cellar"]
  R2["2. Cold store"]
  R3["3. Tallow Hands stash"]
  R4["4. Sleepers' gallery"]
  R5["5. Drowned stair"]
  R6["6. Bell cistern"]
  R7["7. Outfall culvert"]
  E1(["Cellar hatch"])
  E2(["River outfall"])
  R5 --- R6
  R2 --- R4
  R6 --- R7
  R4 --- R5
  R3 --- R5
  R2 --- R3
  R1 --- R2
  E1 --> R1
  E2 --> R7
```
Two entrances, one loop (rooms 2, 3, 4, 5). The only dead ends are the two entrance rooms. The bell cistern (6) can be reached from the drowned stair (5) or the outfall culvert (7).

## Entrances
1. **Cellar hatch** (main): behind the Hollow Mill, under a rotted trapdoor with fresh scuff marks. Leads to room 1.
2. **River outfall** (unusual): a culvert at the waterline downstream. The smugglers' skiff is tied here. Leads to room 7.

## Inhabitants
### The Tallow Hands (smugglers)
- **Goal:** finish moving the stash out through the outfall and get clear before the town notices. They want nothing to do with the hag.
- **Day 0 / 1 / 2:** loading the skiff and burning old ledgers / abandoning the upper cellar and leaving a lookout / Dessa bargains with the hag for safe passage, or runs.
- **Reaction trigger:** noise in the cold store, or an unfamiliar light in the hatch cellar. They gather in room 3 and set an ambush at the cold store door.
- **Toolbox:** 5 Bandits, Dessa Rook (Bandit Captain), crossbows, a skiff in room 7, a ledger naming the town buyers (information), the stash in room 3.
- **If beaten or fleeing:** Dessa flees by skiff and returns later to bargain, with information about the hag as her price.

### The Drowned Lady (green hag)
- **Goal:** company. She rings the bell to call sleepers and keeps them in the gallery, trance-still, until she tires of them. She trades.
- **Day 0 / 1 / 2:** holds Tam and four others in room 4 / calls three more / asks for a bargain with anyone who comes: a name for a sleeper.
- **Reaction trigger:** the bell goes silent, or anyone enters the cistern. She mimics a loved one's voice.
- **Toolbox:** the bell (calls sleepers within a mile), mimicry, 3 giant crabs, the flooded stair, the cistern water.
- **If beaten:** the bell falls silent, the sleepers wake, and the spring clears over a week. If bargained with: she releases the sleepers for a price the DM sets.

The two groups are at odds, so the party can ally with either, trade between them, or play one against the other.

## Rooms
Full detail for the entrance, the set piece, and the boss; terse elsewhere.

### 1. Hatch cellar
**Role:** pull (the boots and the bowl). **Type:** destination. **Exits:** door east to room 2; hatch above.

> The hatch opens onto a short stair and a low stone room that smells of wet flour and old lamp oil. Water beads on the ceiling and drips into a bowl on the bottom step, full to the lip. Beside it sit a pair of small boots, laced and placed side by side, the way a kid leaves them when sent to bed. Somewhere past the far door, a long way down, you hear one low note. It holds for a few seconds, then stops. The drip into the bowl keeps time without it.

- **Survival 10:** two sets of bare footprints and several booted ones, all heading east. The booted ones are newer.
- **Clue (secret 3):** the bowls of water for "the river" are not just a town custom; someone down here has been collecting them.

### 2. Cold store
**Role:** push (patrol), pull (crates). **Type:** barrier that doubles as a hub. **Exits:** west (room 1), east (room 3), south (room 4).
- Racks of rotted barrels and newer crates stamped with tallow seals. The floor near the racks is slick with spilled tallow (DC 12 Dexterity save or fall prone when running).
- **Encounter:** 4 Bandits on patrol (total CR 0.5). They ambush if alerted, otherwise they are loading crates.
- **Investigation 10:** the crates are newer than the barrels; the seals match the ones floating in the river. (Clue, secret 2.)

### 3. Tallow Hands stash
**Role:** pull (treasure, ledger). **Type:** destination. **Exits:** west (room 2), south corridor to room 5.
- Dessa Rook and 3 Bandits (total CR 2.375, a tough fight; parley is possible). Packed bags and a half-burned ledger.
- **Investigation 12:** the ledger shows the crew has been leaving in stages, and one entry reads "bell again at midnight, nobody sleeps near the cistern". (Clues, secrets 1 and 2.)
- **Insight / Persuasion 13 with Dessa:** she knows the hag trades, and that she "took our lookout and gave back our last shipment." (Clue, secret 3.)

### 4. Sleepers' gallery (set piece)
**Role:** pull (Tam). **Type:** destination. **Exits:** north (room 2), east to room 5.

> A long cellar gallery, wider than it should be, with barrel racks gone black along both walls. Down the middle stand five people in their nightclothes, shoulder to shoulder, facing the far wall. Nobody is bound. Nobody is moving. They are humming, all of them, one low note, and their feet stand in an inch of water that has no business being this cold. The nearest is a lanky kid with flour still under his fingernails, humming with his eyes closed. The note fades, and every head tilts toward the east door.

- The sleepers are in a trance. Waking them takes a touch and their name (Persuasion 12), or silencing the bell. They are not hostile.
- **Perception 12:** all five face the same direction and hum the same note. (Clue, secret 1.)
- **Medicine 12:** cold skin, slow pulse, no injury: charmed or entranced, not sick.

### 5. Drowned stair
**Role:** push (crabs), pull (offerings). **Type:** barrier with a payoff. **Exits:** north corridor to room 3, west to room 4, east to room 6.
- A flooded stair, knee-deep. Current is strong near the east end (DC 12 Athletics or be carried to the cistern).
- **Encounter:** 3 Giant Crabs in the water (total CR 0.375).
- **Offerings:** small bowls of water, coins, and a child's mitten left on the dry steps. (Clue, secret 3.)

### 6. Bell cistern (boss)
**Role:** pull (the bell), push (the hag speaks first). **Type:** destination. **Exits:** west to room 5, north corridor to room 7.

> The spring has eaten a hall out of the limestone and filled it to the shoulders. A narrow ledge circles the water. From the ceiling, on a corroded chain, hangs a mill bell the size of a washtub, green with verdigris, its rope trailing into the dark. Bowls of water float on the surface, hundreds of them, turning slowly. Then the voice you trust most in the world speaks gently from somewhere under the surface: "Did you bring someone? It's so quiet down here."

- **Encounter:** the Green Hag (CR 3, equal to the ceiling). She prefers to talk first. Fight her at the water's edge, where she has the advantage; the terrain (water, ledge, bell) is the backup.
- Silencing the bell (cutting the rope) wakes the sleepers within the hour. (Clue, secret 1.)
- The hag's mimicry is the clue to secret 3: she answers in Tam's voice.

### 7. Outfall culvert
**Role:** pull (the skiff and a way out). **Type:** destination. **Exits:** south corridor to room 6; outfall to the river.
- The smugglers' skiff is moored here with a lookout (1 Bandit, CR 0.125) who flees if outnumbered. (Clue, secret 2.)
- A back way into the cistern for a party that avoids the stair.

## Secrets seeded
Three clues each, in different rooms. None depends on a secret door.

| Secret | Clue 1 | Clue 2 | Clue 3 |
|--------|--------|--------|--------|
| 1. Every sleepwalker heard a single low bell tone | Room 4 (all hum one note) | Room 3 (ledger: "bell again at midnight") | Room 6 (the bell, rope worn smooth) |
| 2. A smuggling crew is being driven out | Room 2 (tallow-sealed crates) | Room 3 (half-burned ledger, packed bags) | Room 7 (skiff and lookout) |
| 3. The bell is rung by a drowned thing that wants company and can be bargained with | Room 1 (collected water bowls) | Room 5 (offerings on the stair) | Room 3 (Dessa) and Room 6 (the hag answers in Tam's voice) |

If the party stalls: the sleepers walk again that night, and the innkeeper's daughter is among them.

## Encounters and CR
Party: level 3 x 4 (total levels 12). Ceiling (total CR): 3. Standard (about half): 1.5. Single monster cap: 3.

| Room | Monsters | Total CR | Within ceiling |
|------|----------|----------|----------------|
| 2 | 4 Bandits | 0.5 | yes (easy) |
| 3 | Bandit Captain + 3 Bandits | 2.375 | yes (tough) |
| 5 | 3 Giant Crabs | 0.375 | yes (easy; the current is the danger) |
| 6 | Green Hag | 3 | at the ceiling (boss; terrain is the backup) |
| 7 | 1 Bandit | 0.125 | yes |

Three combat encounters if the party fights everything; two are avoidable. The party can rest in room 1.

## Review before play
- No homebrew statblocks were needed; all creatures are official. Verify the CRs against the 2024 Monster Manual.
- Assumptions: small size, standard intensity with a tough fight and a boss at the ceiling; the sleepers are Millbrook townsfolk; "about 300 gp" in the stash is a placeholder.
- Proposed rows for the thread's secrets table are in "Secrets seeded" (not applied).

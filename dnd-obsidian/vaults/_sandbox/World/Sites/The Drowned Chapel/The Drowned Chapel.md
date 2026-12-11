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
> **Summary:** The old chapel of Saint Orrel, drowned when the spring rose and now sealed under Market Green in [[Millbrook]]. A smuggling crew's runners hide in the dry sacristy while a drowned sexton and his congregation answer the bell tone that calls the sleepers.

# The Drowned Chapel

## Story tie-in
Thread: The Sleepwalkers of Millbrook (see the `threads` property).
- **Active premise:** that night a sleeper (the baker's apprentice) walks past the party's door, bare feet wet to the ankle, humming one low note. He turns toward Market Green, not upstream, and lowers himself down the well-house shaft hand over hand, asleep.
- **Hook 1:** [[Maren Voss]] begs the party to follow. Tam walked out three nights ago and a neighbor swears she saw him at the well-house. She pays 150 gp and her husband's mill-stone ring.
- **Hook 2:** the well-house keeper says the water level has dropped a foot a night, and every dawn the doorstep bowls on Market Green are found empty.
- **If a hook is rejected:** re-offer it unchanged. The sleepers keep walking and the timeline below keeps moving.
- **What the party gains:** a way to the Hollow Mill cellars by the submerged culvert, the smugglers' cache (about 150 gp in goods, placeholder), the sexton's strongbox, and a bargaining partner against the thing below.

## Overview
- **Original purpose:** Saint Orrel's chapel, the first stone building in Millbrook, with a belfry and a crypt cut into the spring's limestone shelf.
- **Current state:** the spring flooded the nave a generation ago and the town built Market Green over the roof. Only a well shaft and an old barge drain still reach it. The drowned congregation stands in the pews and the sexton's ghost keeps the hours.
- **Size class:** small (6 rooms).
- **Resupply and retreat:** the sacristy (3) is dry and defensible once the runners are dealt with. Retreating up the well shaft costs a night, and by the timeline below three more people walk out.

![[map.svg]]

## Node diagram
```mermaid
flowchart LR
  R1["1. Well landing"]
  R2["2. Flooded nave"]
  R3["3. Sacristy"]
  R4["4. Belfry base"]
  R5["5. Ossuary"]
  R6["6. Sexton's crypt"]
  E1(["Market Green well shaft"])
  E2(["Barge drain"])
  E3(["Submerged culvert to the Hollow Mill"])
  R3 --- R4
  R1 --- R2
  R2 --- R5
  R5 --- R6
  R2 --- R4
  R4 --- R6
  R2 --- R3
  E1 --> R1
  E2 --> R3
  E3 --> R6
```
Three entrances, two loops (nave, sacristy, belfry base; belfry base, crypt, ossuary, nave). The only dead end is the well landing. No deliberate chokepoints.

## Entrances
1. **Market Green well shaft** (main): a 30 ft climb under the old well-house, rope and iron rungs. Leads to room 1.
2. **Barge drain** (unusual): a grated outflow at the river bank, forced open by the smugglers. Leads to room 3.
3. **Submerged culvert to the Hollow Mill** (unusual): a 60 ft swim (DC 12 Athletics, or hold breath) from [[The Hollow Mill Cellars]]. Leads to room 6.

## Inhabitants
### The Drowned Congregation (the sexton and his flock)
- **Goal:** keep the service going and fill the pews. The sexton (a specter of the chapel's last sexton) answers the Drowned Lady's bell with the chapel bell and sets a seat for each sleeper.
- **Day 0 / 1 / 2:** zombies sit in the nave humming the one note / the sexton rings the chapel bell and a sleeper is brought down and seated / the sexton asks any visitor for a name to fill the empty seat.
- **Reaction trigger:** splashing in the nave, or anyone climbing to the bell. The zombies stand and turn together.
- **Toolbox:** 4 [[Zombie|Zombies]], the [[Specter]] (incorporeal), a [[Ghoul]] that serves as his gravedigger, the flooded nave, the bell, the empty seat.
- **If beaten or fleeing:** the sexton fades into the water and returns at the next toll. If bargained with, he lets the party take sleepers and leave, for a name or a promise to ring the bell for him.

### The Tallow Hands runners (smugglers)
- **Goal:** retrieve the last of the cache and be gone before the town finds the drain. They want nothing to do with the congregation.
- **Day 0 / 1 / 2:** pack the cache and watch the nave door / leave one lookout and slip out by the drain / abandon the cache.
- **Reaction trigger:** noise at the nave door, or any light in the sacristy window slit. They bar the door.
- **Toolbox:** a [[Scout]], 3 [[Bandit|Bandits]], crossbows, the barge drain, a ledger naming buyers (information), the cache.
- **If beaten or fleeing:** the Scout bolts through the drain, and returns later with a rival crew or bargains for a safe route.

The two groups are at odds, so the party can ally with either, trade between them, or play one against the other.

## Rooms
Full detail for the entrance, the set piece, and the boss; terse elsewhere.

### 1. Well landing
**Role:** pull (the footprints). **Type:** destination. **Exits:** east corridor and door to room 2; shaft up.

> The rope ends at a stone ledge slick with moss and cold as a cellar. Water drips from the roof into a bowl set neatly on the ledge, brimming to the lip. Bare footprints lead away from the rope, east, and none lead back. Below the drip there is a sound, long and low, that you feel in your back teeth before you hear it. It holds for three or four breaths and stops. Tallow has been rubbed into the rope where someone braced a boot, and a row of chalk strokes runs up the wall.

- **Perception 10:** the low note is real, and comes from the east.
- **Survival 10:** the footprints are bare and recent, one set small and one larger, none returning. (Clue, secret 1.)
- **Investigation 10:** the chalk is a tally of nights and the tallow rope is the smugglers' kind; the last mark reads "Day 3: out". (Clue, secret 2.)

### 2. Flooded nave (set piece)
**Role:** push (the congregation). **Type:** destination and hub. **Exits:** west (room 1), east (room 3), east loop to room 4, south to room 5.

> Waist-deep water fills the nave, black and still, with pew backs breaking the surface like a row of ribs. Four people sit in the front pews with their backs to you, shoulders just clear of the water, humming one low note together. Hundreds of little bowls float among them, drifting slowly toward the chancel. At the end of every row, one wide chair stands empty, its seat dry. As the humming stops, you hear something ring, once, far above you. Every head turns.

- **Encounter:** 4 [[Zombie|Zombies]] (total CR 1.0) stand and attack when the party wades past the third pew. Difficult terrain; pews are cover.
- **Perception 10:** they hum the same pitch as the sleepers. (Clue, secret 1.)
- **Insight / History 10:** the empty chair, dry bowls and the seating plan: someone is saving a place for a new member. (Clue, secret 3.)
- **Hazards:** sunken pews (Dex 12 or fall prone when running).

### 3. Sacristy
**Role:** push (runners), pull (cache). **Type:** destination. **Exits:** west (room 2), south to room 4; barge drain east.
- Dry, with a stone cot, a vestment press and a cupboard of crates stamped with tallow seals.
- **Encounter:** [[Scout]] and 3 [[Bandit|Bandits]] (total CR 0.875). They bar the door and shoot through the slit if alerted.
- **Investigation 10:** the crates match the seals of the stuff floating past the town. A ledger records a crew leaving by stages. (Clue, secret 2.)
- **Persuasion 13 with the Scout:** she knows the sexton "keeps a seat for whoever he can talk to", and that the thing in the mill's cistern rings the bell and answers him. (Clue, secret 3, as a lead.)

### 4. Belfry base
**Role:** push (the bell). **Type:** barrier that doubles as a hub. **Exits:** west (room 2), north (room 3), south to room 6; ladder up.
- The tower footing, open to the nave on one side. A bell rope hangs from a hole in the ceiling, tied with a ribbon of wet hair.
- **Athletics 10:** climb the ladder to the cracked chapel bell. The clapper is missing, yet the bell hums when the note sounds below. (Clue, secret 1.)
- A fallback: if the party stalls, the sexton rings the bell at midnight and the party hears it echo from the belfry. Follow the sound.

### 5. Ossuary
**Role:** pull (names). **Type:** destination. **Exits:** north (room 2), east corridor to room 6.
- Bone-pits fill the floor, flooded to the shin, with a wall of niches. A pit holds several tallow-sealed crates abandoned in a hurry and one drowned bandit still tied to his load. (Clue, secret 2.)
- **Encounter:** 4 [[Giant Crab|Giant Crabs]] in the pits (total CR 0.5).
- **Investigation 10:** the wall is scratched with names, hundreds, and next to each, "stayed." The names are of the dead and of the missing. (Clue, secret 3.)

### 6. Sexton's crypt (boss)
**Role:** pull (the strongbox). **Type:** destination. **Exits:** west corridor to room 5, north to room 4; submerged culvert south.

> The crypt is dry except for a ring of seeping stones around a stone chair. In the chair sits a thin man in a drowned cassock, his hands folded on his knees. Beside him a heavy, stooped figure leans on a shovel, grinning with too many teeth. The sexton does not look up. "Sit anywhere. We have so many seats these days." His voice is calm and his lips do not move. "Forgive the damp. She keeps the spring high. You'll want to talk about the bell."

- **Encounter:** the Sexton ([[Specter]]) and a [[Ghoul]] (total CR 2.0, within the ceiling). The sexton prefers to talk first. Fighting is possible; he fades if beaten.
- **Insight 12:** he is not hostile and wants company, not blood. Persuasion 12 buys passage and a sleeper released. (Clue, secret 3.)
- The strongbox holds about 100 gp and the chapel's tarnished silver censer.
- The culvert south is a swim to the Hollow Mill.

## Secrets seeded
Three clues per secret, in different rooms. None depends on a secret door.

| Secret | Clue 1 (room) | Clue 2 (room) | Clue 3 (room) |
|--------|---------------|---------------|---------------|
| 1. Every sleepwalker heard a single low bell tone | Room 1 (one-note hum, bare prints) | Room 2 (zombies hum the same note) | Room 4 (clapperless bell hums) |
| 2. A smuggling crew is being driven out | Room 1 (tallow rope, "Day 3: out") | Room 3 (ledger, sealed crates) | Room 5 (abandoned crates, drowned bandit) |
| 3. The bell is rung by a drowned thing that wants company and can be bargained with | Room 2 (empty chairs, bowls) | Room 5 (wall of "stayed" names) | Room 6 (the sexton parleys) |

If the party stalls: at midnight the sexton rings the bell and a new sleeper is seated in the nave.

## Encounters and CR
Party: level 3 x 4 (total levels 12). Ceiling (total CR): 3. Standard (about half): 1.5. Single monster cap: 3.

| Room | Monsters | Total CR | Within ceiling |
|------|----------|----------|----------------|
| 2 | 4 [[Zombie]]s | 1.0 | yes (standard) |
| 3 | [[Scout]] + 3 [[Bandit]]s | 0.875 | yes (standard) |
| 5 | 4 [[Giant Crab]]s | 0.5 | yes (easy) |
| 6 | [[Specter]] + [[Ghoul]] | 2.0 | yes (boss; talk first) |

Four combat encounters if the party fights everything; two are avoidable. The party can rest in room 3.

## Statblocks
Official creatures live in `World/StatBlocks/`; embedded here so the site reads on one page.

![[Zombie]]

![[Scout]]

![[Bandit]]

![[Giant Crab]]

![[Specter]]

![[Ghoul]]

## Review before play
- No homebrew statblocks. Statblocks for all six creatures are in this site's `StatBlocks/` folder, pulled from the SRD 5.2 (CC-BY 4.0).
- Assumptions: small size, standard intensity; the sleepers here are a few Millbrook townsfolk (not Tam); gp amounts are placeholders.
- Proposed rows for the thread's secrets table are in "Secrets seeded" (not applied).
- Suggest running the `tables` skill for random encounters.

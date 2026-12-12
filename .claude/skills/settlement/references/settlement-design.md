# Settlement design principles

Sources: [Running the City](https://thealexandrian.net/wordpress/48182/roleplaying-games/running-the-city) and [Life in the City](https://thealexandrian.net/?p=48186), [Thinking About Urbancrawls](https://thealexandrian.net/wordpress/36473/roleplaying-games/thinking-about-urbancrawls), [Running the Hexcrawl](https://thealexandrian.net/wordpress/48073/roleplaying-games/hexcrawl-addendum-running-the-hexcrawl), [Prospero's Dream master rumor table](https://thealexandrian.net/wordpress/53940/roleplaying-games/prosperos-dream-master-rumor-table), [Keep on the Borderlands: Factions](https://thealexandrian.net/wordpress/1686/roleplaying-games/keep-on-the-borderlands-factions-in-the-dungeon), [Breathing Life Into the Wandering Monster](https://thealexandrian.net/wordpress/7897/roleplaying-games/breathing-life-into-the-wandering-monster).

## 1. Size tiers
| Size | Shape | Places |
|------|-------|--------|
| hamlet | one note, a heading per place | 3-4 |
| village | one note | 5-7 |
| town | one note, plus a routes diagram | 8-12 |
| city | hub skeleton plus a folder per district in `Districts/<District>/`, each written by the `district` skill | 6-8 districts, 4-6 places each, every place its own note |

Pick the tier from the DM's size and how long the party will stay. A brief visit gets the low end of the range. The hamlet and village tiers are this project's own design: the source articles only say small places need their own treatment, so keep them lean.

## 2. Status quo
Every place, district, and faction has a **status quo**: what it does when the party is absent (a steady flow of goods, a patrol route, a market day). It is not "idle". Write it as one line.

## 3. Places
- **Services come in tiers.** For inns, taverns, and shops offer a low, middle, and high option (see Prices in `Balance.md`) and put each in a different district or part of town, so where to go is itself a choice. Do not list every kind of shop. Pick the services the party will actually use (visitors need an inn; residents may not) and give a meaningful choice.
- **Shops carry inventory, kept short.** Core stock (4-6 priced items) plus 1-3 notable items. Use book prices; mark invented prices for review. No catalogues.
- **Key a place like a room.** Most useful line first (the notable item or hook), a DM-only line, and read-aloud only for landmarks (2-4 sentences, `library/Description.md`). Delete any field with nothing real to say.
- **Cross-reference.** Each service appears once as a place; name its district.

## 4. Districts (city)
A district is designed by the `district` skill (see `../district/references/district-design.md`): character blurb, **neighborhood tags** (class, culture, trade, religion; "a bad neighborhood" is not a tag), customs, 4-6 places keyed in full as their own notes, a cast with a relationships graph, 2-3 situations, 3-4 rumors, and 3-4 scenic encounters. Let history and geography shape the districts: the old core, the walls, the docks, the immigrant quarter.

## 5. Routes and relationships
A city's character comes from how people move through it. The Mermaid routes diagram has districts or places as nodes and every edge labeled with the route or transit (canal, tram, back alley, stair). A one-paragraph geography note replaces the lost map. A second Mermaid graph shows NPC, faction, and place ties; in a city the real links are often relationships, not streets.

## 6. Travel and scenic encounters
Move through a settlement with the intention-obstacle-skip loop: name the district, mention one landmark, optionally roll a scenic encounter, then arrive. Do not narrate every street. Separate **conflict** encounters (a cutpurse, a guard wanting a bribe) from **color** encounters (performers, vendors, a lost child). A d8 works: 1 conflict, 2-4 color, 5-8 nothing; a district entry in the table sends the roll to that district's own list. Each scenic entry names what is happening and one detail the party can act on.

## 7. Factions: want and next moves
One to two local factions (reuse existing ones first). Each has a **want**, **resources**, relations, and **two or three ordered offstage moves** written as headlines. The moves are what happens whether or not the party is here; they double as gossip and rumor seeds. Add "if the party interferes" in one line. No clocks. Keep faction territory loose; over-detail wastes prep.

## 8. Rumors
- Three to four per district (or six to eight for a hamlet to town), plus a city-wide table for a city.
- Each rumor is **a hook, then a detail** (`hook / detail`). The detail is revealed on investigation or a second roll.
- Tag each **true**, **false**, or **half-true**. Include at least one that is not true.
- Each points to a real place or NPC (a lead), so no rumor dead-ends.
- A rumor that carries a thread secret is a clue: follow `library/Clues.md` (three different sources per conclusion, type, lead).
- Slant the accounts: witnesses are partial and disagree.

## 9. NPC cast
Only people important enough to be named get notes. Unnamed folk stay as a line in the place's entry (a barman, a crowd). Per settlement: a few card NPCs (proprietors, clerks), one or two standard NPCs (faction heads, talkers), and a recommended list of major NPCs for `/npc`. Check the vault for reusable NPCs first (the same face with new facets beats a new face). Named NPCs follow `../npc/references/npc-format.md`.

## 10. Persistence
A short **Appeared in play** list in each note records improvised places and NPCs so they can be promoted to notes, because players recognize the same streets and faces and that persistence is what makes a settlement feel real.

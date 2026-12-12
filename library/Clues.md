---
type: reference
status: draft
---
> **Summary:** Shared rules for placing clues. Story prep decides what the party must learn; the dungeon, settlement, and npc skills host clues in slots. Read before writing any clue, rumor, or NPC Key Info that carries a thread secret.

# Clues

Clues are fragile. Players miss one, ignore one, and misread one, so every conclusion they need has several independent routes. Sources: [Three Clue Rule](https://thealexandrian.net/wordpress/1118/roleplaying-games/three-clue-rule), [Making Clues](https://thealexandrian.net/wordpress/46338/roleplaying-games/random-gm-tips-making-clues), [Using Revelation Lists](https://thealexandrian.net/wordpress/40978/roleplaying-games/random-gm-tip-using-revelation-lists).

## Who does what
- **Story prep** (future skill) owns the design: each thread's conclusions, how many clues each needs, which types, and where each points next.
- **Host skills** (dungeon, settlement, npc) fill a slot with one concrete clue and report what they filled. Until story prep exists, the host skill works from the thread's Secrets table and proposes rows under "Secrets seeded" without editing the thread.

## Clue types
Tag every clue with one type.

| Type | What it is | Example |
|------|-----------|---------|
| **static** | Fixed information found in a fixed place by a stated action | A ledger in the desk drawer |
| **flexible** | Fixed information reachable several ways | The same names via the ledger, a bribed clerk, or the foreman's confession |
| **proactive** | Comes to the party | A runner delivers a threat; the villain's next move happens in view |
| **reactive** | Found by a general action such as canvassing or research; unreliable unless the group habitually does it | Asking around the market |

Dynamic clues (improvised when the party does something logical you did not prep) are the DM's tool at the table, not a type to write in advance. When a prepped clue is missed, improvise one from the thread's list of conclusions.

## Rules
1. **Three independent routes per conclusion.** The three clues must not share a room, a source, or a single check. For a dungeon: three different rooms. For a settlement: three different sources (a rumor, a notice, an NPC).
2. **At least one clue is not static**: flexible or proactive, so the party is not relying on a search roll.
3. **Every clue has a lead**: the place or person to go to next. A clue that only states a fact dead-ends. Write it `fact → lead`.
4. **State the fact, not the conclusion.** The clue is what the party can see or hear. A reader who does not know the secret should still understand it.
5. **No chokepoint with one route.** Never make a single secret door, check, or NPC mandatory. Ask for a specific declared action ("search the lid for a compartment"), not a bare skill name, and say which better approaches succeed outright.
6. **No deliberate red herrings.** Players invent their own. If a secret is easily mistaken for a different culprit or cause, that is story prep's job to flag (an exculpatory clue that rules out the likeliest wrong answer).
7. **Failure is information.** A failed check or empty search may say "nothing here" or "something is off". Do not invent a clue for every roll.
8. **Stall backstop.** If the party stalls, something proactive happens and it carries a new clue (an inhabitant acts, a messenger arrives). A fight alone does not count.
9. **No orphan facts.** Do not write background that has no route by which the party could learn it.

## Notation
One cell per clue, in the site note's "Secrets seeded" table (and the same shape in a settlement's rumor table):

`Room 4, static: ledger lists payments to Harl → the boathouse (Room 9)`

- Dungeon: `Room N`. Settlement: `Rumor`, `Notice`, or `NPC <Name>`.
- Then the type, a colon, the fact, an arrow, and the lead.
- `check_site.py` counts distinct rooms and warns when a clue has no recognized type or no `→` lead.

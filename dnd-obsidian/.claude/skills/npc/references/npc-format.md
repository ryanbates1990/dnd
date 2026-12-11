# NPC note format

Notes are read mid-session, so the top of every note must be scannable in a few seconds. Fields are single lines, and everything else sits underneath.

## Tiers
| Tier | Use for | Sections |
|------|---------|----------|
| card | minor named folk: a shopkeeper, a guard, a sprout | Look, I/B/F, Wants/Fear/Secret, Voice and mannerism, 1-2 taglines |
| standard | named NPCs: lieutenants, talkers, quest-givers, recurring faces | card plus Knows, Roleplay tips, 3 taglines, Combat style (if they fight) |
| major | bosses, faction leaders, key NPCs, villains | standard plus Arrival line, Talk options, Fight reactions |

The skill picks the tier from the role and states it in the report. The DM can ask to raise or lower it.

## Frontmatter
`type: npc`, `status: draft`, `parent` (location or site, quoted wikilink), `threads` (quoted wikilinks), `tier`, `role` (quest-giver, boss, lieutenant, informant, rival, bystander, ...), `faction`, `statblock` (quoted wikilink, empty if they do not fight).

## Fields
- **Look:** one to three sentences. Only what the party can see; one odd concrete detail. May be omitted for a card if nothing is worth saying.
- **Ideal / Bond / Flaw:** one sentence each, on one line each. Ideal is a belief that drives them, bond is a person, place, or thing they would not abandon, flaw is a weakness the party can exploit or pity. Make them specific to this person, not generic ("loyalty").
- **Wants / Fear / Secret:** Wants is for this scene. Fear is what makes them give ground. Secret is what they would never volunteer; it may link a clue (name the thread in plain text, never a wikilink).
- **Voice / Mannerism:** pace, register, one verbal habit; one physical habit to perform. Not an accent unless the DM asked.
- **Knows:** facts they can give. If it has to be earned, add the skill and DC for each tier of result, using `Rules/Balance.md` DCs.
- **Roleplay tips:** two or three. Say what to do, not what they are.
- **Taglines:** short, speakable, specific to this person, in the DM's voice (`Voice.md`), no catchphrases. 1 or 2 for a card, 3 for standard and major.
- **Combat style:** how competent and what they do (flee, bluff, hold the door, fight to the end). Numbers live in the linked statblock note, never inline.

## Major tier
- **Arrival line:** what they say when the party appears. A read-aloud line in blockquote.
- **Talk options:** at least Bargain and one of Threat or Plea. Each row has what they offer, what they fear, what changes their mind, and a skill with DC. This is how a boss fight becomes a conversation, so each option should end in something other than "they attack".
- **Fight reactions:** fight starts, half HP, an ally falls, flees or surrenders, last words. One line each, in their voice.
- Monologues are not written here. They belong to a story prep step or a major plot point.

## Story role
Never in the NPC note. If the DM asks for it, write a Story-layer note `Story/Villains/<Name>.md` from `Templates/villain.md` that links to the NPC. A World body must not link Story notes (only the `threads` property).

## Locations
- Created by a dungeon: `World/Sites/<Site>/NPCs/<Name>.md`, next to `StatBlocks/`.
- Standalone: `World/NPCs/<Name>.md`.
- A statblock for a unique homebrew NPC is named `<Name> (npc).md` so note names stay unique. Official SRD creatures keep their SRD name.
- Link the NPC from its parent location or site note (the site's Inhabitants section).

## Style
Avoid the phrases listed under "Avoid" in the vault's `Voice.md`. No stacked adjectives. Prefer one odd concrete thing over atmosphere.

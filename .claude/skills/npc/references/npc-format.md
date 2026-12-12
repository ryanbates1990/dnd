# NPC note format

Notes are read mid-session, so the top of every note must be scannable in a few seconds. Fields are single lines, and everything else sits underneath.

## Tiers
| Tier | Use for | Sections |
|------|---------|----------|
| card | minor named folk: a shopkeeper, a guard, a sprout | Look, I/B/F, Wants/Fear/Secret, Voice and mannerism, 1-2 taglines |
| standard | named NPCs: lieutenants, talkers, quest-givers, recurring faces | card plus Key Info, Knows, Roleplay tips, 3 taglines, Actions and Resources (when they apply), Combat style (if they fight) |
| major | bosses, faction leaders, key NPCs, villains | standard plus Arrival line, Talk options, Fight reactions |

The skill picks the tier from the role and states it in the report. The DM can ask to raise or lower it.

## Frontmatter
`type: npc`, `status: draft`, `parent` (location or site, quoted wikilink), `threads` (quoted wikilinks), `tier`, `role` (quest-giver, boss, lieutenant, informant, rival, bystander, ...), `faction`, `statblock` (quoted wikilink, empty if they do not fight).

## Fields
- **Look:** one or two sentences. Follow `library/Description.md`: what they are doing, what they wear, one physical trait. Only what the party can see; one odd concrete detail. No headshots (height, eye color). May be omitted for a card if nothing is worth saying.
- **Ideal / Bond / Flaw:** one sentence each, on one line each. Ideal is a belief that drives them, bond is a person, place, or thing they would not abandon, flaw is a weakness the party can exploit or pity. Make them specific to this person, not generic ("loyalty").
- **Wants / Fear / Secret:** Wants is for this scene. Fear is what makes them give ground. Secret is what they would never volunteer; it may link a clue (name the thread in plain text, never a wikilink).
- **Voice / Mannerism:** pace, register, one verbal habit; one physical habit to perform. Not an accent unless the DM asked.
- **Key Info** (standard and major): what the party should get from this NPC in the current story: clues, deal terms, discounts, introductions. One bullet each. A clue bullet follows `library/Clues.md`: type, fact, then `→ lead`, plus how it is earned (freely, or skill and DC). Put scene-critical facts here, not buried in Knows. If the NPC has no story function, write one bullet: `None; color only.`
- **Knows:** other facts they can give that may come up. Only include what changes a decision or what the party is likely to learn. If it has to be earned, add the skill and DC for each tier of result, using the DCs in `Balance.md`.
- **Roleplay tips:** two or three bullets, each a different category (a physical habit, a way of speaking, a value or attitude). Do not repeat Voice, Mannerism, Ideal, Bond, or Flaw. Say what to do, not what they are.
- **Actions** (standard and major, only when they apply): two or three things this NPC does unprompted to drive a scene ("questions the party about who sent them", "slips a runner out the back"). Leave the section out if they are purely reactive.
- **Resources** (standard and major, only when they apply): what they can give or spend: money, favors, access, people. Leave the section out if none.
- **Taglines:** short, speakable, specific to this person, in the DM's voice (`Voice.md`), no catchphrases. 1 or 2 for a card, 3 for standard and major.
- **Combat style:** how competent and what they do (flee, bluff, hold the door, fight to the end). Numbers live in the linked statblock note, never inline.

## Major tier
- **Arrival line:** what they say when the party appears. A read-aloud line in blockquote.
- **Talk options:** at least Bargain and one of Threat or Plea. Each row has what they offer, what they fear, what changes their mind, and a skill with DC. This is how a boss fight becomes a conversation, so each option should end in something other than "they attack".
- **Fight reactions:** fight starts, half HP, an ally falls, flees or surrenders, last words. One line each, in their voice.
- Monologues are not written here. They belong to a story prep step or a major plot point.

## Story role
Never in the NPC note. If the DM asks for it, write a Story-layer note `Story/Villains/<Name>.md` from `library/templates/villain.md` that links to the NPC. A World body must not link Story notes (only the `threads` property).

## Locations
- Created by a dungeon: `World/Sites/<Site>/NPCs/<Name>.md`, next to `StatBlocks/`.
- Standalone: `World/NPCs/<Name>.md`.
- A statblock for a unique homebrew NPC is named `<Name> (npc).md` so note names stay unique. Official SRD creatures keep their SRD name.
- Link the NPC from its parent location or site note (the site's Inhabitants section).

## Style
Avoid the phrases listed under "Avoid" in `Voice.md`. No stacked adjectives. Prefer one odd concrete thing over atmosphere. Follow `library/Description.md` for Look and the arrival line (act first, then the line that needs a response). Do not fill a section just to fill it: if Actions or Resources have nothing real, omit them.

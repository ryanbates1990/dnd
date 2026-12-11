# Statblocks (2024 / 5.5e)

## When to write one
- **Official monsters:** link them ("2 [[Ghoul]]s") to a note in the vault-wide `World/StatBlocks/` folder created with `tools/statblock.py`, which pulls the SRD 5.2 text (CC-BY 4.0) once and skips creatures the vault already has. A site embeds them with `![[Ghoul]]`. Do not copy Monster Manual text that is not in the SRD.
- **Not in the SRD:** write a homebrew statblock in the site's own `StatBlocks/` folder (unique names only).
- **Reskins and NPCs:** a small note in the site's `StatBlocks/` that embeds the official statblock (`![[Scout]]`) and lists the changes, named for the reskin (`Rimebloom`) or `<Name> (npc)`. Never copy the official text into a second note.
- **Homebrew:** only for story-specific creatures (a boss, a unique inhabitant). Reskin an official monster when a reskin does the job and say so ("Ogre, reskinned as...").

## Layout
Use `library/templates/statblock.md`: name, *Size Type, Alignment*, AC, Initiative, HP, Speed, ability table (score, mod, save), Skills, Resistances, Immunities, Senses, Languages, CR and proficiency bonus, then Traits, Actions, Bonus Actions, Reactions (and Legendary Actions only for a true boss).

Set frontmatter `review: homebrew, needs DM review` on every statblock you write.

## Keeping numbers honest
- Do not invent a defensive or offensive profile from memory. Base the numbers on an **official monster of similar CR and role** and name it in a `GM Note` ("tuned from Ogre; check AC, HP, attack bonus, damage, and save DC against the 2024 Monster Manual and DMG").
- Balance is by CR (milestone leveling, no XP). Pick a CR the encounter guide allows and keep the numbers consistent with it.
- Give every homebrew creature one **handle** the party can play with: a weakness, a social lever, or a terrain interaction.
- Bosses: prefer separate phases or legendary-style actions over inflated HP.

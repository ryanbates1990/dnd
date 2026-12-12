---
type: location
kind: settlement
size: city
status: draft
parent: "[[Slygarten Region]]"
threads: ["[[The Shifting Lab]]"]
tables: ["[[Slygarten Encounters]]"]
factions: ["[[Rockwell Concern]]", "[[Blackburne Cabinet]]"]
---
> **Summary:** A wealthy, semi-arid university and clockwork city of seven districts, run by an elected mayor. Its mayor's cabinet is funding a lab that moves, to reach the quarantined lands.

# Slygarten

> The road drops through olive terraces gone gray with dust, and then the walls open onto a city that smells of coal smoke and hot brass. A clock somewhere tolls a quarter hour that nobody answers. Above the rooftops a bright crystal turns slowly over a white dome, and a thin plume of orange haze leans away from the east.

## Overview
- **Known for:** The university's planar studies and elemental convergence; clockwork constructs doing the city's labor; wealth despite the dry climate.
- **Status quo:** Farmers bring olives, figs and grapes in at dawn. Constructs carry loads. The Forgeheart smelters never go cold, and carts leave at dusk for Traders Alley. Guards sweep the markets by day.
- **Geography:** Slygarten sits in semi-arid country, ringed by farms and roaming hunting tribes. Seven districts surround wealthy Atrani at the center. Forgeheart sits on the edge, refining the materials Clocktown's firms use. Humble Haven sits on the flood-prone fringe. Etherium conduits and a cable tram link Clocktown and the University; ore carts run on the Slag Road from Forgeheart to Traders Alley.
- **Feel:** mixed class; gnomish, elven and human academics and merchants; trade, research and industry; Kelemvor's cathedral at the edge.

## Power and factions
- **Runs it:** Mayor Theodore Blackburne and his appointed council, elected by taxpaying households (the farms vote too). His predecessor, Frederick Van Greene, served three terms before losing.
- **Tension:** The cabinet is quietly funding a lab that moves, while a jeweler buys up the smelters and the guilds pretend not to notice.
- **Factions:** [[Rockwell Concern]] (wants the whole supply chain); [[Blackburne Cabinet]] (wants a route to the quarantine). The Merchants' Guild is not a faction note here; it appears in Traders Alley.

## Diagrams
Routes:

```mermaid
flowchart LR
  FH[Forgeheart] -->|Slag Road ore carts| TA[Traders Alley]
  TA -->|Exchange Avenue| AT[Atrani]
  AT -->|Feylight Avenue| FE[Feylight]
  FE -->|back alleys behind the theaters| HH[Humble Haven]
  HH -->|Tallow Lane| CT[Clocktown]
  CT -->|cable tram and etherium conduits| UD[University District]
  UD -->|Scholars Walk| AT
  CT -->|conduit road| FH
```

Relationships:

```mermaid
flowchart LR
  BB[Mayor Blackburne] --- CAB[Blackburne Cabinet]
  CAB -->|funds| LAB[Shifting lab]
  ROCK[Rockwell Concern] -->|supplies| CAB
  SIL[Silas] -->|watches| LAB
  DREESE[Dr. Elara Dreese] -->|power rerouted| LAB
  ALA[Alarion Swiftwind] -.->|drow in the stacks| CAB
  FELI[Felicity Gearspark] -.->|builds for drow| CAB
```

## Districts
- [[Atrani]]: noble, old families; law and jewels
- [[Clocktown]]: middle class, gnomish and academic; engineering
- [[Feylight]]: mixed, fey-touched performers; entertainment
- [[Forgeheart]]: working class; smelting and metalwork
- [[Humble Haven]]: working poor, mixed families; Kelemvor
- [[Traders Alley]]: merchant, cosmopolitan; trade
- [[University District]]: scholarly; research

## Cast
- **Named NPCs:** [[Lady Isabella]], [[Kaldor Ironhand]], [[Felicity Gearspark]], [[Master Thaddeus]], [[Old Maggie]], [[Thessa Hearthwise]], [[Esmeralda Starwhisper]], [[Dr. Elara Dreese]], [[Alarion Swiftwind]], [[Silas]]
- **Recommended major NPCs (run /npc on each):** Mayor Theodore Blackburne: head of the Blackburne Cabinet; Adolphus Rockwell: head of the Rockwell Concern and owner of Rockwell's jewelers; Lady Yvanna Harrowind: guildmaster of the Merchants' Guild.

## Rumors
| # | Hook / detail | Truth | Points to | Heard from |
|---|---------------|-------|-----------|------------|
| 1 | The storms north of the city aren't natural / a weather wizard has been asking about blue dragons | half-true | [[Feylight]] | a farmer |
| 2 | The old Astral Nexus lab was shut down years ago / its curtains are still drawn and its lights come on at night | true | [[Clocktown]] | a night watchman |
| 3 | The Ravenqueen is amassing an underground following / drow have been seen reading planar charts in the university library after closing | half-true | [[University District]] | a student |
| 4 | Guards in Forgeheart let certain wagons through uninspected / the crates carry a gold crown | true | [[Rockwell Concern]] | a smelter |
| 5 | Someone runs a diamond mine east of the city / kobolds and bound laborers work it | half-true | [[Rockwell Concern]] | a trader |
| 6 | People come out of the House of Illusions not themselves / one couple's quarrel ended in a funeral | half-true | [[Feylight]] | a gambler |
| 7 | A sinkhole took a row of olive trees north of the city / the farmer swears the hole hummed | half-true | [[Humble Haven]] | a farmer |

## Secrets seeded
| Secret | Clue 1 (source, type → lead) | Clue 2 | Clue 3 |
|--------|------------------------------|--------|--------|
| Mayor Blackburne is funding a lab aimed at the quarantined lands | Clocktown Rumor 2, reactive: lights come on in a closed lab at night → Astral Nexus | NPC Silas, proactive: a cart's false bottom hides crates with city seals → Humble Haven | NPC Dr. Elara Dreese, flexible: her wing's power was rerouted by a council order → Blackburne Cabinet |
| The lab's door moves, following the hum of a master crystal | Forgeheart Rumor 2, reactive: a lab-like building appeared where a warehouse stood → Silas | NPC Alarion Swiftwind, flexible: library records show construct control crystals share one master hum → University District | Notice 2, static: the Guildhall Contract Board seeks engineers who can tune crystals → Guildhall of the Merchants' Guild |
| The cabinet meets drow and Ravenqueen followers in the old Astral Nexus lab | Hub Rumor 3, reactive: drow read planar charts in the stacks after closing → University District | NPC Felicity Gearspark, flexible: a client paid in drow silver for constructs sized for a meeting hall → Clocktown | Notice 1, static: a street preacher's flyer about Kelemvor and the Ravenqueen → Cathedral of Kelemvor |

**Stall event:** an agent of the cabinet visits the party and offers them a contract that would send them away from Clocktown, carrying a note with the lab's current address.

## Scenic encounters
Table: [[Slygarten Encounters]]

## Appeared in play
-

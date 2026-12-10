---
type: reference
status: draft
---
> **Summary:** Balance lookups for 5.5e (2024). The table uses milestone leveling and balances by monster CR, not XP.

# Balance

## Check DCs
| Difficulty | DC |
|-----------|----|
| Very easy | 5 |
| Easy | 10 |
| Moderate | 15 |
| Hard | 20 |
| Very hard | 25 |
| Nearly impossible | 30 |

Tiered investigation checks usually span DC 10 to 15 for low-level parties; raise a tier or two as the party levels.

## Combat encounters (CR-based)
Run `python tools/encounter_budget.py <party_level> <party_size>`.

- **Ceiling:** total monster CR above 1/4 of the party's total levels (levels 1-4) or 1/2 (levels 5-20) is a deadly encounter.
- **Single monster cap:** a lone monster above CR = average party level (1.5x from level 5) is deadly. Give big monsters lieutenants or minions.
- **Standard fight:** about half the ceiling (this project's adaptation; tune to your table).
- **Tough fight or boss:** up to the ceiling.
- Source: [Sly Flourish, lazy encounter benchmark](https://slyflourish.com/2024_dmg_encounter_building_versus_the_lazy_benchmark.html). Treat it as a loose gauge, not a rule.

## TODO
- Damage by level for traps and hazards
- Record what "standard" and "tough" actually feel like at the table, then adjust
- House rules

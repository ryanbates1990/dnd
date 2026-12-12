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

## Prices (shops, inns, taverns)
Use book prices for goods; do not invent a price for an item that has one. Check these against your own books (2024 Player's Handbook equipment and lifestyle tables).

| Item | Price |
|------|-------|
| Ale, mug | 4 cp |
| Torch | 1 cp |
| Candle | 1 cp |
| Rations (1 day) | 5 sp |
| Rope, 50 ft | 1 gp |
| Backpack | 2 gp |
| Healer's kit | 5 gp |
| Dagger | 2 gp |
| Longsword | 15 gp |
| Potion of healing | 50 gp |

| Quality | Lodging per night | Meal |
|---------|-------------------|------|
| Squalid | 1 sp | 3 cp |
| Poor | 2 sp | 6 cp |
| Modest | 1 gp | 3 sp |
| Comfortable | 2 gp | 5 sp |
| Wealthy | 4 gp | 8 sp |
| Aristocratic | 10 gp | 2 gp |

- **Service tiers:** low-class places use Squalid to Poor, middle Modest to Comfortable, high Wealthy to Aristocratic.
- **Same goods, different class:** a high-class shop may charge up to double for the same item (house rule; tune to your table).
- **Items not in the book** (magic items beyond a potion of healing, custom brews): write the price as a DM call and mark it for review. Do not present an invented price as a book price.

## TODO
- Damage by level for traps and hazards
- Record what "standard" and "tough" actually feel like at the table, then adjust
- House rules

#!/usr/bin/env python3
"""CR-based encounter guide (milestone leveling; no XP).

Usage: python tools/encounter_budget.py <party_level> <party_size> [--avg-level]

Based on the "lazy encounter benchmark" (Sly Flourish): an encounter becomes deadly
when total monster CR exceeds
  - 1/4 of the party's total character levels (levels 1-4), or
  - 1/2 of total character levels (levels 5-20).
A single monster is deadly above CR = average level (1.5x average level from level 5).
"Standard" (about half the ceiling) is this project's own adaptation; tune it to your table.
Source: https://slyflourish.com/2024_dmg_encounter_building_versus_the_lazy_benchmark.html
"""
import sys

def guide(level, size):
    total = level * size
    ceiling = total / (4 if level <= 4 else 2)
    cap = level * (1 if level <= 4 else 1.5)
    return {"total_levels": total, "ceiling": ceiling, "standard": ceiling / 2, "single_cap": cap}

if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    lvl, n = int(sys.argv[1]), int(sys.argv[2])
    g = guide(lvl, n)
    print(f"party: {n} x level {lvl} (total levels {g['total_levels']})")
    print(f"ceiling  (total monster CR; above this is deadly): {g['ceiling']:g}")
    print(f"standard (about half the ceiling):                 {g['standard']:g}")
    print(f"single monster cap (CR above this is deadly):      {g['single_cap']:g}")
    print("CR values: 1/8=0.125, 1/4=0.25, 1/2=0.5. Add bosses' lieutenants/minions; a lone big monster needs backup.")

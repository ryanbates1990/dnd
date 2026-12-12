#!/usr/bin/env python3
"""Pull an official SRD 5.2 (2024) creature into a statblock note.

Usage: python tools/statblock.py "<Creature>" <out_dir> [--parent "[[Site Name]]"]
Looks the creature up on the Open5e API (document srd-2024, CC-BY 4.0) and writes
<out_dir>/<Creature>.md in the project's statblock layout. Never overwrites a file, and
does nothing if a note with that name already exists anywhere in the vault (official
creatures are shared: pull them into <vault>/World/StatBlocks once).
Exit 0 = written or already present, 2 = not in the SRD (write a homebrew one instead),
3 = network/API failure.
"""
import json, sys, os, argparse, urllib.parse, urllib.request

API = "https://api.open5e.com/v2/creatures/"
ABIL = [("STR", "strength"), ("DEX", "dexterity"), ("CON", "constitution"),
        ("INT", "intelligence"), ("WIS", "wisdom"), ("CHA", "charisma")]

def sgn(n): return f"+{n}" if n >= 0 else f"−{abs(n)}"
def cr_str(c): return {0.125: "1/8", 0.25: "1/4", 0.5: "1/2"}.get(c, str(int(c)))
def prof(c): return 2 + max(0, (int(c) - 1) // 4) if c >= 1 else 2

def fetch(name):
    q = urllib.parse.urlencode({"name": name, "document__key": "srd-2024"})
    # The API rejects Python's default user agent (403); identify with a generic client name.
    req = urllib.request.Request(f"{API}?{q}", headers={"User-Agent": "dnd-obsidian-statblock-tool/1.0", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        res = json.load(r)["results"]
    for c in res:
        if c["name"].lower() == name.lower():
            return c
    return None

def speed(s):
    parts = [f"{s['walk']} ft."] if s.get("walk") else []
    for k in ("fly", "swim", "climb", "burrow"):
        if s.get(k):
            parts.append(f"{k.capitalize()} {s[k]} ft." + (" (hover)" if k == "fly" and s.get("hover") else ""))
    return ", ".join(parts) or "0 ft."

def render(c, parent):
    cr = c["challenge_rating"]
    m, sv = c["modifiers"], c["saving_throws"]
    ri = c["resistances_and_immunities"]
    senses = [f"{lbl} {c[k]} ft." for k, lbl in
              (("darkvision_range", "Darkvision"), ("blindsight_range", "Blindsight"),
               ("tremorsense_range", "Tremorsense"), ("truesight_range", "Truesight")) if c.get(k)]
    senses.append(f"Passive Perception {c['passive_perception']}")
    acts = {"ACTION": [], "BONUS_ACTION": [], "REACTION": []}
    for a in sorted(c["actions"], key=lambda a: a["name"] != "Multiattack"):
        acts.setdefault(a["action_type"], []).append(a)
    out = ["---", "type: statblock", "status: draft", f"creature_type: {c['type']['name'].lower()}",
           "role: ", f"cr: {cr_str(cr)}"]
    if parent: out.append(f'parent: "{parent}"')
    out += ["source: SRD 5.2 (CC-BY 4.0)", "review: official SRD, verify against the 2024 Monster Manual if in doubt", "---",
            f"> **Summary:** {c['name']}, CR {cr_str(cr)} {c['type']['name'].lower()}. Official SRD 5.2 statblock; add one line on how it plays at your table.",
            "", f"# {c['name']}", f"*{c['size']['name']} {c['type']['name']}, {c['alignment'].title()}*", "",
            f"**AC** {c['armor_class']}  **Initiative** {sgn(c['initiative_bonus'])} ({10 + c['initiative_bonus']})",
            f"**HP** {c['hit_points']} ({c['hit_dice']})", f"**Speed** {speed(c['speed'])}", "",
            "| Ability | Score | Mod | Save |", "|---------|-------|-----|------|"]
    for ab, key in ABIL:
        out.append(f"| {ab} | {c['ability_scores'][key]} | {sgn(m[key])} | {sgn(sv[key])} |")
    skills = ", ".join(f"{k.replace('_', ' ').title()} {sgn(v)}" for k, v in c["skill_bonuses"].items())
    out += ["", f"**Skills** {skills or '-'}",
            f"**Resistances** {ri['damage_resistances_display'] or '-'}",
            f"**Immunities** {', '.join(x for x in (ri['damage_immunities_display'], ri['condition_immunities_display']) if x) or '-'}",
            f"**Vulnerabilities** {ri['damage_vulnerabilities_display'] or '-'}",
            f"**Senses** {', '.join(senses)}", f"**Languages** {c['languages']['as_string'] or '-'}",
            f"**CR** {cr_str(cr)} (PB {sgn(c.get('proficiency_bonus') or prof(cr))})", ""]
    if c["traits"]:
        out.append("## Traits")
        out += [f"**{t['name']}.** {t['desc']}" for t in c["traits"]] + [""]
    for key, head in (("ACTION", "Actions"), ("BONUS_ACTION", "Bonus Actions"), ("REACTION", "Reactions")):
        if acts.get(key):
            out.append(f"## {head}")
            out += [f"**{a['name']}.** {a['desc']}" for a in acts[key]] + [""]
    out += ["`GM Note:`", "", "---", "Source: System Reference Document 5.2.1, © Wizards of the Coast, licensed CC-BY 4.0."]
    return "\n".join(out) + "\n"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("name"); ap.add_argument("out_dir"); ap.add_argument("--parent", default="")
    a = ap.parse_args()
    path = os.path.join(a.out_dir, f"{a.name}.md")
    if os.path.exists(path):
        print(f"exists, not overwritten: {path}"); return 0
    root = os.path.abspath(a.out_dir)
    while not os.path.exists(os.path.join(root, "Home.md")) and os.path.dirname(root) != root:
        root = os.path.dirname(root)
    if os.path.exists(os.path.join(root, "Home.md")):
        for dp, _, fs in os.walk(root):
            if f"{a.name}.md" in fs:
                print(f"exists in vault, not pulled: {os.path.join(dp, a.name + '.md')}"); return 0
    try:
        c = fetch(a.name)
    except Exception as e:
        print(f"ERROR: lookup failed: {e}"); return 3
    if not c:
        print(f"NOT IN SRD: {a.name} (write a homebrew statblock)"); return 2
    os.makedirs(a.out_dir, exist_ok=True)
    with open(path, "x", encoding="utf8") as f: f.write(render(c, a.parent))
    print(f"wrote {path}"); return 0

if __name__ == "__main__":
    sys.exit(main())

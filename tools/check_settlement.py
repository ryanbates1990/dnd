#!/usr/bin/env python3
"""Check a generated settlement folder against the settlement skill's rules.

Usage: python tools/check_settlement.py "<vault>/World/Settlements/<Name>"
Checks the hub note (frontmatter, size tier, place counts for a hamlet, village or town, priced stock
for inns, taverns and shops, tagged rumors with leads, secrets seeded from three different sources,
diagrams, factions, scenic table, read-aloud length and Avoid-list phrases, no body links to Story
notes, the parent link) and NPCs/ via check_npc.py. A city's districts live in Districts/<District>/
and are checked with check_district.py. Exit code 1 if any error. Requires PyYAML.
"""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from settlement_lib import (load, link_target, note_exists, place_blocks, check_place, check_rumors,
                            check_secrets, check_faction, common, find_vault, sections, LINK)
from check_district import check_district

SIZES = {"hamlet": (3, 4), "village": (5, 7), "town": (8, 12)}
CITY_DISTRICTS = (6, 8)


TITLES = {"dr", "dr.", "master", "lady", "lord", "mother", "father", "old", "warden", "captain", "sir", "madam"}


def check_name_collisions(dirs, W):
    """Warn when NPCs in different districts share a first name or a surname.

    Districts are written in parallel by separate agents that cannot see each other's names,
    so near-duplicates (Perrin Ashgrove / Perrin Vash, Ysolde Venn / Odalys Venn) slip in."""
    first, last = {}, {}
    for d in dirs:
        dn = os.path.basename(d)
        for f in glob.glob(os.path.join(d, "NPCs", "*.md")):
            full = os.path.splitext(os.path.basename(f))[0]
            parts = [p for p in re.sub(r"\(.*?\)", "", full).split() if p.lower().rstrip(".") not in TITLES and p.lower() not in TITLES]
            if len(parts) < 2:
                continue
            first.setdefault(parts[0].lower(), []).append((full, dn))
            last.setdefault(parts[-1].lower(), []).append((full, dn))
    for kind, idx in (("first name", first), ("surname", last)):
        for key, hits in sorted(idx.items()):
            if len({dn for _, dn in hits}) > 1:
                W(f"NPCs in different districts share a {kind} '{key}': " + ", ".join(f"{n} ({dn})" for n, dn in hits))


def main(folder):
    folder = os.path.abspath(folder.rstrip("/\\"))
    name = os.path.basename(folder)
    errs, warns = [], []
    E = lambda s: errs.append(s)
    W = lambda s: warns.append(s)
    hub = os.path.join(folder, name + ".md")
    if not os.path.exists(hub):
        sys.exit(f"ERROR settlement note not found: {hub}")
    fm, body, err = load(hub)
    if err:
        sys.exit(f"ERROR {err}")
    secs = sections(body)
    vault = find_vault(folder)
    tiers_seen = set()

    if fm.get("type") != "location": E("frontmatter type must be 'location'")
    if fm.get("kind") != "settlement": E("frontmatter kind must be 'settlement'")
    size = str(fm.get("size") or "").lower()
    if size not in SIZES and size != "city":
        E(f"size must be hamlet, village, town, or city (got {size!r})"); size = "village"
    common(fm, body, name, vault, E, W)
    has_threads = bool(fm.get("threads"))
    if not has_threads:
        W("threads is empty (a plain sandbox settlement; fine if the DM chose that)")

    if not re.search(r"\*\*Status quo:\*\*\s*\S", body): W("no **Status quo:** line")
    if not re.search(r"\*\*Known for:\*\*\s*\S", body): W("no **Known for:** line")

    # places (hamlet to town) or districts (city)
    if size == "city":
        dirs = sorted(d for d in glob.glob(os.path.join(folder, "Districts", "*")) if os.path.isdir(d))
        lo, hi = CITY_DISTRICTS
        if len(dirs) < lo: E(f"city has {len(dirs)} district folder(s); need at least {lo}")
        elif len(dirs) > hi: W(f"city has {len(dirs)} districts; the target is {lo}-{hi}")
        flat = glob.glob(os.path.join(folder, "Districts", "*.md"))
        if flat:
            E(f"flat district note(s) {[os.path.basename(f) for f in flat]}: districts are folders (Districts/<District>/<District>.md)")
        if place_blocks(secs.get("Places", "")):
            W("a city keeps its places in district notes; remove the hub's Places entries")
        for d in dirs:
            dn = os.path.basename(d)
            if f"[[{dn}]]" not in body: E(f"district {dn}: not linked from the hub's Districts list")
            check_district(d, name, vault, errs, warns, tiers_seen)
        check_name_collisions(dirs, W)
    else:
        lo, hi = SIZES[size]
        blocks = place_blocks(secs.get("Places", ""))
        if len(blocks) < lo: E(f"{size} has {len(blocks)} place(s); need at least {lo}")
        elif len(blocks) > hi: W(f"{size} has {len(blocks)} places; the target is {lo}-{hi}")
        for b in blocks:
            check_place(b, "hub", E, W, tiers_seen)
        if glob.glob(os.path.join(folder, "Districts", "*")):
            W("only a city has Districts")

    # rumors
    check_rumors(secs.get("Rumors", ""), vault, "hub (city-wide)" if size == "city" else "hub", 4, 8, E, W)
    if has_threads:
        check_secrets(secs.get("Secrets seeded", ""), "hub", E, W)
        if not re.search(r"stall event\s*(\(.*?\))?\s*:?\*{0,2}\s*:?\s*\S", secs.get("Secrets seeded", ""), re.I):
            W("no stall event under 'Secrets seeded' (something proactive that carries a new clue)")

    if len(tiers_seen) == 1 and size in ("town", "city"):
        W(f"every inn, tavern, and shop is {next(iter(tiers_seen))}-class; offer a low, middle, and high option")

    # diagrams
    blocks_m = [b for b in re.findall(r"```mermaid\s*(.*?)```", secs.get("Diagrams", ""), re.S) if "--" in b]
    need = 2 if size in ("town", "city") else 1
    if len(blocks_m) < need:
        what = "a routes graph and a relationships graph" if need == 2 else "a relationships graph"
        E(f"Diagrams needs {what} with edges (found {len(blocks_m)} graph(s) with edges)")
    elif need == 2:
        unlabeled = [l.strip() for l in blocks_m[0].splitlines() if "-->" in l and "|" not in l]
        if unlabeled:
            W(f"routes diagram has {len(unlabeled)} unlabeled edge(s); label each with the route or transit type")
        if not re.search(r"\*\*Geography:\*\*\s*\S", body): W("no **Geography:** paragraph to go with the routes diagram")

    # factions
    fl = [link_target(x) for x in LINK.findall(str(fm.get("factions", "")))]
    if not fl: W("no factions listed (reuse one or write 1-2 local factions)")
    elif len(fl) > 3: W(f"{len(fl)} factions listed; the target is 1-2 local ones")
    for fn in fl:
        hits = glob.glob(os.path.join(vault, "**", fn + ".md"), recursive=True) if vault else []
        if not hits:
            E(f"faction [[{fn}]] not found"); continue
        ffm, _, _ = load(hits[0])
        pm = LINK.search(str((ffm or {}).get("parent", "")))
        if pm and link_target(pm.group(1)) == name:
            check_faction(hits[0], E, W)
    if "Power and factions" not in secs: E("missing '## Power and factions'")
    elif not re.search(r"\*\*Tension:\*\*\s*\S", secs["Power and factions"]): W("no **Tension:** line")

    # scenic table
    tl = [link_target(x) for x in LINK.findall(str(fm.get("tables", "")))]
    if not tl: E("tables is empty (add the scenic encounter table)")
    for t in tl:
        if vault and not note_exists(vault, t): E(f"table [[{t}]] not found")

    # parent link
    if vault:
        pm = LINK.search(str(fm.get("parent", "")))
        if pm:
            pname = link_target(pm.group(1))
            hits = glob.glob(os.path.join(vault, "**", pname + ".md"), recursive=True)
            if not hits: E(f"parent note '{pname}' not found")
            elif f"[[{name}]]" not in open(hits[0], encoding="utf-8").read():
                E(f"parent '{pname}' does not link to [[{name}]] (add it to its ## Settlements list)")

    # settlement-wide NPCs (a city's district NPCs are checked per district)
    npc_dir = os.path.join(folder, "NPCs")
    if os.path.isdir(npc_dir):
        import check_npc
        for f in sorted(glob.glob(os.path.join(npc_dir, "*.md"))):
            e, w = check_npc.check(f)
            errs.extend(f"npc {x}" for x in e); warns.extend(f"npc {x}" for x in w)
    elif size != "city":
        W("no NPCs/ folder: named NPCs belong in NPCs/ with a link from the hub")

    for w in warns: print("WARN ", w)
    for e in errs: print("ERROR", e)
    print(f"{name}: {len(errs)} errors, {len(warns)} warnings")
    return 1 if errs else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))

#!/usr/bin/env python3
"""Check one district folder against the district skill's rules.

Usage: python tools/check_district.py "<vault>/World/Settlements/<Name>/Districts/<District>"
The folder holds <District>.md (the index), Places/<Place>.md (one per place, keyed in full), and
NPCs/. Checks the index (tags, customs, places, relationships graph, 2-3 situations, rumors, scenic
encounters), every place note (areas, staff and patrons, a local secret or hook, priced stock for
inns, taverns and shops, layout graph, read-aloud, proprietor link), and NPCs via check_npc.py.
Exit code 1 if any error. Requires PyYAML.
"""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from settlement_lib import (load, words, link_target, note_exists, strip_code, check_place, check_rumors,
                            common, find_vault, sections, table, LINK, SERVICES)

PLACES = (4, 6)
AREAS = (3, 8)


def check_district(folder, hub_name, vault, errs, warns, tiers_seen):
    """Check one district folder. Appends to errs/warns; returns nothing."""
    folder = os.path.abspath(folder.rstrip("/\\"))
    dn = os.path.basename(folder)
    E = lambda s: errs.append(f"district {dn}: {s}")
    W = lambda s: warns.append(f"district {dn}: {s}")
    idx = os.path.join(folder, dn + ".md")
    if not os.path.exists(idx):
        E(f"district note not found: {idx}"); return
    fm, body, err = load(idx)
    if err:
        E(err); return
    secs = sections(body)
    if fm.get("type") != "location" or fm.get("kind") != "district":
        E("type must be 'location' and kind 'district'")
    pm = LINK.search(str(fm.get("parent", "")))
    if hub_name and (not pm or link_target(pm.group(1)) != hub_name):
        E(f"parent must link to [[{hub_name}]]")
    common(fm, body, dn, vault, E, W)
    tags = [k for k in ("class", "culture", "trade", "religion") if fm.get(k) not in (None, "", [])]
    if len(tags) < 2: W("fill at least two neighborhood tags (class, culture, trade, religion)")

    # texture
    if not secs.get("Character", "").strip(): E("missing '## Character'")
    elif "Status quo" not in secs["Character"]: W("Character has no **Status quo:**")
    if not secs.get("Why come here", "").strip(): W("missing '## Why come here'")
    customs = [l for l in secs.get("Customs", "").splitlines() if re.match(r"\s*[-*]\s+\S", l)]
    if len(customs) < 2: W(f"{len(customs)} custom(s); give 2-3")

    # places: the index lists every place note, and every place note is listed
    pdir = os.path.join(folder, "Places")
    pfiles = sorted(glob.glob(os.path.join(pdir, "*.md")))
    lo, hi = PLACES
    if len(pfiles) < lo: E(f"{len(pfiles)} place note(s); need at least {lo}")
    elif len(pfiles) > hi: W(f"{len(pfiles)} place notes; the target is {lo}-{hi}")
    for f in pfiles:
        pn = os.path.splitext(os.path.basename(f))[0]
        if f"[[{pn}]]" not in secs.get("Places", ""):
            E(f"place {pn}: not linked from the district's Places list")
        check_place_note(f, pn, dn, vault, errs, warns, tiers_seen)
    for raw in LINK.findall(secs.get("Places", "")):
        t = link_target(raw)
        if not os.path.exists(os.path.join(pdir, t + ".md")):
            E(f"Places lists [[{t}]], but there is no Places/{t}.md")

    # relationships
    rel = [b for b in re.findall(r"```mermaid\s*(.*?)```", secs.get("Relationships", ""), re.S) if "--" in b]
    if not rel: E("Relationships needs a Mermaid graph with edges")

    # cast
    npcs = sorted(glob.glob(os.path.join(folder, "NPCs", "*.md")))
    standard = 0
    if npcs:
        import check_npc
        for f in npcs:
            e, w = check_npc.check(f)
            errs.extend(f"npc {x}" for x in e); warns.extend(f"npc {x}" for x in w)
            nfm, _, _ = load(f)
            if (nfm or {}).get("tier") == "standard": standard += 1
    else:
        E("no NPCs/ folder: every proprietor needs a card note")
    if standard < 1: W("no standard-tier NPC; add one or two key NPCs who connect places and factions")
    elif standard > 2: W(f"{standard} standard NPCs; the target is 1-2")
    if "Key NPCs" not in secs.get("Cast", "") or "[[" not in secs.get("Cast", ""):
        W("Cast should list the key NPCs with links")

    # situations
    sit = re.split(r"(?m)^###\s+", secs.get("Situations", ""))[1:]
    if len(sit) < 2: E(f"{len(sit)} situation(s); need 2-3")
    elif len(sit) > 3: W(f"{len(sit)} situations; the target is 2-3")
    for s in sit:
        sn = s.splitlines()[0].strip()[:30]
        for field in ("What's happening", "Who", "Escalation", "The party can"):
            if not re.search(rf"\*\*{re.escape(field)}:\*\*\s*\S", s):
                E(f"situation '{sn}' needs **{field}:**")
        esc = re.search(r"\*\*Escalation:\*\*\s*(.*)", s)
        if esc and esc.group(1).count(";") < 2:
            W(f"situation '{sn}': escalation should have three steps separated by ';'")
        if not re.search(r"\*\*Ties to:\*\*\s*\S", s):
            W(f"situation '{sn}' has no **Ties to:** (a faction move or thread secret)")

    # rumors and scenic encounters
    check_rumors(secs.get("Rumors", ""), vault, f"district {dn}", 3, 4, E=lambda s: errs.append(s), W=lambda s: warns.append(s))
    enc = [l for l in secs.get("Scenic encounters", "").splitlines() if re.match(r"\s*[-*]\s+\S", l)]
    if len(enc) < 3: E(f"{len(enc)} scenic encounter(s); need at least 3")
    el = " ".join(enc).lower()
    if enc and ("conflict" not in el or "color" not in el):
        W("scenic encounters should include at least one conflict and one color entry")


def check_place_note(path, pn, dn, vault, errs, warns, tiers_seen):
    E = lambda s: errs.append(f"place {pn}: {s}")
    W = lambda s: warns.append(f"place {pn}: {s}")
    fm, body, err = load(path)
    if err:
        E(err); return
    secs = sections(body)
    if fm.get("type") != "location" or fm.get("kind") != "place":
        E("type must be 'location' and kind 'place'")
    pm = LINK.search(str(fm.get("parent", "")))
    if not pm or link_target(pm.group(1)) != dn:
        E(f"parent must link to the district [[{dn}]]")
    common(fm, body, pn, vault, E, W)
    # the shared per-place checks (type, tier, priced stock, read-aloud) run on the whole note
    sub_e, sub_w = [], []
    check_place(pn + "\n" + body, f"place {pn}", sub_e.append, sub_w.append, tiers_seen)
    # in a place note the arrival and area read-aloud is checked below; avoid duplicate framing
    errs.extend(x.replace(f"place {pn}: place '{pn[:40]}'", f"place {pn}") for x in sub_e)
    warns.extend(x.replace(f"place {pn}: place '{pn[:40]}'", f"place {pn}") for x in sub_w)

    # proprietor
    tm = re.search(r"\*\*Type:\*\*\s*([A-Za-z]+)", body)
    ptype = tm.group(1).lower() if tm else ""
    prop = re.search(r"\*\*Proprietor:\*\*\s*(.*)", body)
    plinks = [link_target(x) for x in LINK.findall(prop.group(1))] if prop else []
    if ptype in SERVICES | {"guild"} and not plinks:
        E("a service or guild needs a linked proprietor NPC")
    for l in plinks:
        if vault and not note_exists(vault, l):
            E(f"proprietor [[{l}]] does not exist")

    # staff and patrons
    rows = [r for r in table(secs.get("Staff and patrons", ""))[1:] if len(r) >= 2 and r[1].strip()]
    if len(rows) < 2: E(f"Staff and patrons needs at least 2 filled rows (found {len(rows)})")

    # areas
    areas = re.split(r"(?m)^###\s+", secs.get("Areas", ""))[1:]
    lo, hi = AREAS
    if len(areas) < lo: E(f"{len(areas)} area(s); need at least {lo}")
    elif len(areas) > hi: W(f"{len(areas)} areas; the target is {lo}-{hi}")
    for a in areas:
        an = a.splitlines()[0].strip()[:30]
        body_a = "\n".join(a.splitlines()[1:]).strip()
        if len(body_a) < 20: E(f"area '{an}' is empty")
    if not any(x.lstrip().startswith(">") for a in areas for x in a.splitlines()):
        W("no read-aloud in any area (key areas should have some)")

    # local secret or hook
    sec = secs.get("Local secret or hook", "")
    km = re.search(r"\*\*Kind:\*\*\s*([A-Za-z ]+)", sec)
    kind = km.group(1).strip().lower() if km else ""
    if kind not in ("clue slot", "faction presence", "situation"):
        E("Local secret or hook needs **Kind:** clue slot, faction presence, or situation")
    if len([l for l in sec.splitlines() if re.match(r"\s*[-*]\s+\S", l)]) < 2:
        E("Local secret or hook needs a **Kind:** line and a bullet describing it")
    if kind == "clue slot" and not re.search(r"\b(static|flexible|proactive|reactive)\b", sec, re.I):
        W("clue slot has no type (static, flexible, proactive, reactive)")
    if kind == "clue slot" and not re.search(r"→|->", sec):
        W("clue slot has no '→ lead'")

    # layout
    graphs = [b for b in re.findall(r"```mermaid\s*(.*?)```", secs.get("Layout", ""), re.S) if "--" in b]
    if len(areas) >= 4 and not graphs: W("four or more areas: add a Mermaid layout")


def main(folder):
    folder = os.path.abspath(folder.rstrip("/\\"))
    vault = find_vault(folder)
    parts = folder.replace("\\", "/").split("/")
    hub = parts[parts.index("Districts") - 1] if "Districts" in parts else None
    errs, warns = [], []
    check_district(folder, hub, vault, errs, warns, set())
    for w in warns: print("WARN ", w)
    for e in errs: print("ERROR", e)
    print(f"{os.path.basename(folder)}: {len(errs)} errors, {len(warns)} warnings")
    return 1 if errs else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))

#!/usr/bin/env python3
"""Check a generated dungeon site folder against the dungeon skill's rules.

Usage: python tools/check_site.py "<vault>/World/Sites/<Name>"
Checks (also NPCs/ via check_npc.py): frontmatter, map (valid, title = folder name, files exist, entrances/loops),
three clues per secret in different rooms (warns on missing type, lead, or stall event), an Encounter framing row per encounter, read-aloud 60-120 words and no Avoid-list
phrases, encounter CR within the ceiling, monsters linked to statblocks in the site's
StatBlocks folder, no body links to Story notes, and the parent location links to the site.
Exit code 1 if any error. Requires PyYAML.
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    import yaml
except ImportError:
    sys.exit("PyYAML missing: pip install pyyaml")
import mapgen, encounter_budget

LIB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "library")

def voice_path(vault):
    """A vault's own Voice.md overrides the shared library/Voice.md."""
    own = os.path.join(vault, "Voice.md") if vault else None
    return own if own and os.path.exists(own) else os.path.join(LIB, "Voice.md")

LINK = re.compile(r"\[\[([^\]]+)\]\]")

def sections(body):
    out, cur = {}, None
    for line in body.splitlines():
        m = re.match(r"##\s+(.*)", line)
        if m and not line.startswith("###"):
            cur = m.group(1).strip(); out[cur] = []
        elif cur is not None:
            out[cur].append(line)
    return {k: "\n".join(v) for k, v in out.items()}

def table(text):
    rows = [l.strip() for l in text.splitlines() if l.strip().startswith("|")]
    cells = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
    cells = [r for r in cells if not all(re.fullmatch(r":?-{2,}:?", c) for c in r)]
    return cells  # first row = header

def find_vault(folder):
    d = os.path.abspath(folder)
    while True:
        if os.path.exists(os.path.join(d, "Home.md")):
            return d
        nd = os.path.dirname(d)
        if nd == d:
            return None
        d = nd

def main(folder):
    folder = os.path.abspath(folder.rstrip("/\\"))
    name = os.path.basename(folder)
    errs, warns = [], []
    note_path = os.path.join(folder, name + ".md")
    if not os.path.exists(note_path):
        sys.exit(f"ERROR site note not found: {note_path}")
    text = open(note_path, encoding="utf-8").read()
    m = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        sys.exit("ERROR no frontmatter")
    try:
        fm = yaml.safe_load(m.group(1)) or {}
    except Exception as e:
        sys.exit(f"ERROR invalid frontmatter: {str(e).splitlines()[0]}")
    body = text[m.end():]
    secs = sections(body)
    vault = find_vault(folder)

    # frontmatter
    if fm.get("type") != "site": errs.append("frontmatter type must be 'site'")
    for k in ("status", "parent", "party_level", "party_size"):
        if fm.get(k) in (None, "", []): errs.append(f"frontmatter '{k}' is empty")
    if not fm.get("threads"): errs.append("frontmatter 'threads' is empty (a story tie-in is required)")

    # map
    mp = os.path.join(folder, "map.json")
    spec = None
    if not os.path.exists(mp):
        errs.append("map.json missing")
    else:
        spec = json.load(open(mp, encoding="utf-8"))
        if spec.get("title") != name:
            errs.append(f"map.json title {spec.get('title')!r} must equal the folder name {name!r}")
        e, w = mapgen.validate(spec)
        errs += [f"map: {x}" for x in e]
        if not e:
            a = mapgen.analyze(spec)
            warns += [f"map: {x}" for x in w + a["warnings"]]
    for f in ("map.svg", "map.mmd"):
        if not os.path.exists(os.path.join(folder, f)): errs.append(f"{f} missing")
    if "![[map.svg]]" not in body: warns.append("note does not embed ![[map.svg]]")

    # secrets: three clues in different rooms
    st = table(secs.get("Secrets seeded", ""))
    if len(st) < 2:
        errs.append("no 'Secrets seeded' table")
    for r in st[1:]:
        rooms = set(re.findall(r"Room\s*(\d+)", " ".join(r[1:])))
        if len(rooms) < 3:
            errs.append(f"secret '{r[0][:50]}' has clues in only {len(rooms)} distinct room(s); need 3")
        if spec:
            known = {str(x["id"]) for x in spec.get("rooms", [])}
            bad = rooms - known
            if bad: errs.append(f"secret '{r[0][:50]}' cites rooms not on the map: {sorted(bad)}")
        clues = [c for c in r[1:] if c.strip()]
        types = [re.search(r"\b(static|flexible|proactive|reactive)\b", c, re.I) for c in clues]
        for c, t in zip(clues, types):
            if not t: warns.append(f"secret '{r[0][:40]}': clue '{c[:40]}' has no type (static, flexible, proactive, reactive)")
            if not re.search(r"→|->", c): warns.append(f"secret '{r[0][:40]}': clue '{c[:40]}' has no '→ lead'")
        if clues and all(t and t.group(1).lower() == "static" for t in types):
            warns.append(f"secret '{r[0][:40]}': every clue is static; make at least one flexible or proactive")
    if not re.search(r"stall event\s*(\(.*?\))?\s*:\s*\S", secs.get("Secrets seeded", ""), re.I):
        warns.append("no stall event under 'Secrets seeded' (something proactive that carries a new clue)")

    # read-aloud
    blocks, cur = [], []
    for line in secs.get("Rooms", "").splitlines():
        if line.startswith(">"):
            cur.append(line.lstrip("> ").strip())
        elif cur:
            blocks.append(" ".join(cur)); cur = []
    if cur: blocks.append(" ".join(cur))
    if not blocks: errs.append("no read-aloud blocks found under '## Rooms'")
    for b in blocks:
        n = len(b.split())
        if not 60 <= n <= 120:
            errs.append(f"read-aloud is {n} words (need 60-120): {b[:50]}...")
    avoid = []
    vp = voice_path(vault)
    if os.path.exists(vp):
        v = open(vp, encoding="utf-8").read()
        am = re.search(r"##\s+Avoid(.*?)(?:\n##\s|\Z)", v, re.S)
        avoid = [re.sub(r"(\.\.\.|…)$", "", p).strip().lower() for p in re.findall(r'"([^"]+)"', am.group(1))] if am else []
    else:
        warns.append("Voice.md not found; skipped Avoid-list check")
    low = body.lower()
    for ph in avoid:
        if len(ph) >= 4 and ph in low:
            errs.append(f"contains Avoid-list phrase: {ph!r}")

    # encounters
    try:
        g = encounter_budget.guide(int(fm["party_level"]), int(fm["party_size"]))
    except Exception:
        g = None; errs.append("cannot compute CR ceiling (party_level/party_size)")
    et = table(secs.get("Encounters and CR", ""))
    if len(et) < 2:
        errs.append("no 'Encounters and CR' table")
    else:
        hdr = [h.lower() for h in et[0]]
        try:
            mi = next(i for i, h in enumerate(hdr) if "monster" in h)
            ci = next(i for i, h in enumerate(hdr) if "cr" in h)
        except StopIteration:
            mi = ci = None; errs.append("encounter table needs 'Monsters' and 'Total CR' columns")
        if mi is not None:
            for r in et[1:]:
                label = f"room {r[0]}"
                links = [l.split("|")[0].strip() for l in LINK.findall(r[mi])]
                if not links:
                    errs.append(f"{label}: monsters are not linked to statblocks")
                for l in links:
                    local = os.path.join(folder, "StatBlocks", l + ".md")
                    shared = vault and glob.glob(os.path.join(vault, "World", "StatBlocks", l + ".md"))
                    if not (os.path.exists(local) or shared):
                        errs.append(f"{label}: statblock '{l}' not found in the site's StatBlocks/ or World/StatBlocks/")
                    if f"![[{l}]]" not in secs.get("Statblocks", ""):
                        warns.append(f"{label}: ![[{l}]] is not embedded under '## Statblocks'")
                cm = re.search(r"(\d+)/(\d+)|\d+(?:\.\d+)?", r[ci])
                if not cm:
                    warns.append(f"{label}: could not read Total CR from {r[ci]!r}"); continue
                cr = int(cm.group(1)) / int(cm.group(2)) if cm.group(2) else float(cm.group(0))
                if g and cr > g["ceiling"]:
                    errs.append(f"{label}: total CR {cr:g} exceeds the ceiling {g['ceiling']:g}")

    # encounter framing: one row per encounter room
    ft = table(secs.get("Encounter framing", ""))
    if len(ft) < 2 or not any(any(c.strip() for c in r) for r in ft[1:]):
        errs.append("no 'Encounter framing' table (why here, starts, notices first, reaction)")
    else:
        digits = lambda s: re.sub(r"\D", "", s)
        framed = {digits(r[0]) for r in ft[1:] if r and digits(r[0])}
        for r in et[1:] if len(et) > 1 else []:
            if digits(r[0]) and digits(r[0]) not in framed:
                errs.append(f"room {r[0]}: encounter has no row in 'Encounter framing'")
        starts, notices = {"sign", "ambient", "sudden"}, {"party", "them", "both"}
        ladder = {"friendly", "neutral", "cautious", "threatening", "hostile", "attacks"}
        for r in ft[1:]:
            if len(r) < 5 or not any(c.strip() for c in r): continue
            if not r[1].strip(): errs.append(f"room {r[0]}: framing needs a 'why here' line")
            if r[2].strip().lower() not in starts: warns.append(f"room {r[0]}: starts should be one of {sorted(starts)}")
            if r[3].strip().lower() not in notices: warns.append(f"room {r[0]}: notices first should be one of {sorted(notices)}")
            if r[4].strip().lower().split()[0:1] and r[4].strip().lower().split()[0].strip(".,") not in ladder:
                warns.append(f"room {r[0]}: reaction should start with one of {sorted(ladder)}")

    # link rule + parent link
    if vault:
        story = {os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(vault, "Story", "**", "*.md"), recursive=True)}
        stripped = re.sub(r"```.*?```", "", body, flags=re.S)
        for raw in LINK.findall(stripped):
            if os.path.basename(re.split(r"[|#^]", raw)[0].strip()) in story:
                errs.append(f"body links to Story note [[{raw}]]; use plain text (the threads property carries the link)")
        pm = LINK.search(str(fm.get("parent", "")))
        if pm:
            pname = pm.group(1).split("|")[0].strip()
            hits = glob.glob(os.path.join(vault, "**", pname + ".md"), recursive=True)
            if not hits:
                errs.append(f"parent note '{pname}' not found")
            elif f"[[{name}]]" not in open(hits[0], encoding="utf-8").read():
                errs.append(f"parent '{pname}' does not link to [[{name}]] (add it to its ## Sites list)")
    # NPC notes in the site's NPCs/ folder
    npc_dir = os.path.join(folder, "NPCs")
    if os.path.isdir(npc_dir):
        import check_npc
        for f in sorted(glob.glob(os.path.join(npc_dir, "*.md"))):
            e, w = check_npc.check(f)
            errs += [f"npc {x}" for x in e]; warns += [f"npc {x}" for x in w]
            nname = os.path.splitext(os.path.basename(f))[0]
            if f"[[{nname}]]" not in body:
                errs.append(f"npc {nname}: not linked from the site note (add it to Inhabitants)")
    for w in warns: print("WARN ", w)
    for e in errs: print("ERROR", e)
    print(f"{name}: {len(errs)} errors, {len(warns)} warnings")
    return 1 if errs else 0

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))

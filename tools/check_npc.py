#!/usr/bin/env python3
"""Check NPC notes against the npc skill's format (tiers: card, standard, major).

Usage: python tools/check_npc.py <note.md | folder> [more paths...]
A folder is searched recursively for notes with `type: npc`. Exit code 1 on any error.
Requires PyYAML.
"""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    import yaml
except ImportError:
    sys.exit("PyYAML missing: pip install pyyaml")
from check_site import sections, table, find_vault, voice_path, LINK

TIERS = ("card", "standard", "major")
PLACEHOLDER = re.compile(r"one sentence\.|Line (one|two|three)\.|What they say when the party appears\.|What the party should get from them \(|Unprompted moves that drive a scene|What they can give or spend: money", re.I)
SLOTS = {"fight starts": "start", "half hp": "half", "an ally falls": "ally", "flees or surrenders": "flee", "last words": "last"}

def field(body, name):
    m = re.search(rf"\*\*{name}:\*\*\s*(.*)", body)
    return m.group(1).strip() if m else None

def quotes(text):
    out, cur = [], []
    for line in text.splitlines():
        if line.startswith(">"):
            cur.append(line.lstrip("> ").strip())
        elif cur:
            out.append(" ".join(cur)); cur = []
    if cur: out.append(" ".join(cur))
    return [q for q in out if q]

def bullets(text):
    return [l for l in text.splitlines() if re.match(r"\s*[-*]\s+\S", l)]

def avoid_list(vault):
    vp = voice_path(vault)
    if not os.path.exists(vp): return None
    v = open(vp, encoding="utf-8").read()
    am = re.search(r"##\s+Avoid(.*?)(?:\n##\s|\Z)", v, re.S)
    return [re.sub(r"(\.\.\.|…)$", "", p).strip().lower() for p in re.findall(r'"([^"]+)"', am.group(1))] if am else []

def check(path):
    errs, warns = [], []
    name = os.path.splitext(os.path.basename(path))[0]
    text = open(path, encoding="utf-8").read()
    m = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        return [f"{name}: no frontmatter"], []
    try:
        fm = yaml.safe_load(m.group(1)) or {}
    except Exception as e:
        return [f"{name}: invalid frontmatter ({str(e).splitlines()[0]})"], []
    body = text[m.end():]
    secs = sections(body)
    vault = find_vault(os.path.dirname(path))
    E = lambda s: errs.append(f"{name}: {s}")
    W = lambda s: warns.append(f"{name}: {s}")

    tier = fm.get("tier")
    if tier not in TIERS: E(f"tier must be one of {TIERS}, got {tier!r}"); tier = "standard"
    if fm.get("type") != "npc": E("type must be 'npc'")
    for k in ("status", "role", "parent"):
        if fm.get(k) in (None, "", []): E(f"frontmatter '{k}' is empty")
    if not fm.get("threads"): W("frontmatter 'threads' is empty")
    if PLACEHOLDER.search(body): E("template placeholder text left in the note")

    if not re.search(r">\s*\*\*Summary:\*\*\s*\S", body): E("missing the Summary line")
    for f in ("Ideal", "Bond", "Flaw", "Wants", "Fear"):
        v = field(body, f)
        if not v: E(f"missing **{f}:** line")
        elif len(v) > 220: W(f"**{f}:** is {len(v)} chars; keep it to one scannable sentence")
    if not field(body, "Voice"): E("missing **Voice:** line")
    if not re.search(r"\*\*Mannerism:\*\*\s*\S", body): E("missing **Mannerism:** (on the Voice line)")
    if not field(body, "Secret"): (E if tier != "card" else W)("missing **Secret:** line")
    if tier != "card" and not field(body, "Look"): W("no **Look:** line")
    look = field(body, "Look")
    if look and len([s for s in re.split(r"(?<=[.!?])\s+", look) if s]) > 2: W("**Look:** is more than two sentences")

    tag = quotes(secs.get("Taglines", ""))
    need = 1 if tier == "card" else 3
    if len(tag) < need: E(f"{len(tag)} tagline(s); {tier} needs {need}")
    if tier != "card":
        rp = len(bullets(secs.get("Roleplay tips", "")))
        if rp < 2: E("Roleplay tips needs at least 2 bullets")
        elif rp > 3: W(f"Roleplay tips has {rp} bullets; keep it to 2-3, each a different category")
        if not bullets(secs.get("Knows", "")): E("Knows needs at least 1 bullet")
        if not bullets(secs.get("Key Info", "")): E("Key Info needs at least 1 bullet (write 'None; color only.' if there is no story function)")
        for ki in bullets(secs.get("Key Info", "")):
            if re.search(r"→|->", ki) is None and not re.search(r"none;\s*color only", ki, re.I) and re.search(r"\b(static|flexible|proactive|reactive)\b", ki, re.I):
                W("a Key Info clue has a type but no '→ lead'")
    combat = secs.get("Combat style", "").strip()
    sb = str(fm.get("statblock") or "")
    if combat and not sb and not combat.lower().startswith("not a combatant"): W("has a Combat style but no `statblock` property")
    if sb:
        sm = LINK.search(sb)
        target = sm.group(1).split("|")[0].strip() if sm else sb.strip()
        if vault and not glob.glob(os.path.join(vault, "**", target + ".md"), recursive=True):
            E(f"statblock note '{target}' not found")

    if tier == "major":
        if not quotes(secs.get("Arrival line", "")): E("major needs an Arrival line blockquote")
        rows = table(secs.get("Talk options", ""))[1:]
        good = [r for r in rows if len(r) >= 5 and re.search(r"DC\s*\d+", r[-1]) and r[1].strip() and r[3].strip()]
        if len(good) < 2: E(f"Talk options needs 2+ rows with an offer, a lever, and a DC (found {len(good)})")
        if not any(r[0].lower().startswith("bargain") for r in good): E("Talk options needs a Bargain row")
        fr = secs.get("Fight reactions", "").lower()
        found = [k for k in SLOTS if re.search(rf"\*\*{re.escape(k)}:\*\*\s*\S", fr)]
        if len(found) < 4: E(f"Fight reactions has {len(found)} filled slots; need at least 4 of {list(SLOTS)}")

    avoid = avoid_list(vault)
    if avoid is None: W("Voice.md not found; skipped Avoid-list check")
    else:
        low = body.lower()
        for ph in avoid:
            if len(ph) >= 4 and ph in low: E(f"contains Avoid-list phrase: {ph!r}")

    if vault:
        story = {os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(vault, "Story", "**", "*.md"), recursive=True)}
        stripped = re.sub(r"```.*?```", "", body, flags=re.S)
        for raw in LINK.findall(stripped):
            if os.path.basename(re.split(r"[|#^]", raw)[0].strip()) in story:
                E(f"body links to Story note [[{raw}]]; use plain text")
        pm = LINK.search(str(fm.get("parent", "")))
        if pm:
            pname = pm.group(1).split("|")[0].strip()
            hits = glob.glob(os.path.join(vault, "**", pname + ".md"), recursive=True)
            if not hits: E(f"parent '{pname}' not found")
            elif f"[[{name}]]" not in open(hits[0], encoding="utf-8").read():
                E(f"parent '{pname}' does not link to [[{name}]]")
    return errs, warns

def collect(paths):
    out = []
    for p in paths:
        if os.path.isdir(p):
            for f in glob.glob(os.path.join(p, "**", "*.md"), recursive=True):
                if "Templates" in f.replace("\\", "/").split("/"): continue
                if re.search(r"^type:\s*npc\s*$", open(f, encoding="utf-8").read(2000), re.M): out.append(f)
        else:
            out.append(p)
    return sorted(out)

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    files = collect(sys.argv[1:])
    ne = nw = 0
    for f in files:
        e, w = check(f)
        for x in w: print("WARN ", x)
        for x in e: print("ERROR", x)
        ne += len(e); nw += len(w)
    print(f"{len(files)} npc note(s): {ne} errors, {nw} warnings")
    sys.exit(1 if ne else 0)

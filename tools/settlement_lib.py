"""Shared helpers for check_settlement.py and check_district.py."""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    import yaml
except ImportError:
    sys.exit("PyYAML missing: pip install pyyaml")
from check_site import sections, table, find_vault, LINK
from check_npc import avoid_list, quotes

PRICE = re.compile(r"\b\d+(?:\.\d+)?\s*(?:cp|sp|ep|gp|pp)\b", re.I)
PLACE_TYPES = {"inn", "tavern", "shop", "temple", "landmark", "guild", "other"}
SERVICES = {"inn", "tavern", "shop"}
TIERS = {"low", "middle", "high"}
TRUTH = {"true", "false", "half-true"}
PLACEHOLDER = re.compile(r"<[A-Za-z][^>\n]*>|\[\[\s*\]\]")
FM = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)


def load(path):
    text = open(path, encoding="utf-8").read()
    m = FM.match(text)
    if not m:
        return None, text, "no frontmatter"
    try:
        fm = yaml.safe_load(m.group(1)) or {}
    except Exception as e:
        return None, text, f"invalid frontmatter ({str(e).splitlines()[0]})"
    return fm, text[m.end():], None


def words(s):
    return len(s.split())


def link_target(raw):
    return os.path.basename(re.split(r"[|#^]", raw)[0].strip())


def note_exists(vault, name):
    return bool(vault) and bool(glob.glob(os.path.join(vault, "**", name + ".md"), recursive=True))


def strip_code(body):
    return re.sub(r"```.*?```", "", body, flags=re.S)


def place_blocks(text):
    """Split a `## Places` section into its `### ` blocks (hub-style inline places)."""
    return re.split(r"(?m)^###\s+", text)[1:]


def check_place(block, label, E, W, tiers_seen):
    """Check one place. `block` starts with the place's name on its first line."""
    head = block.splitlines()[0].strip()
    where = f"{label}: place '{head[:40]}'"
    tm = re.search(r"\*\*Type:\*\*\s*([A-Za-z]+)", block)
    ptype = tm.group(1).lower() if tm else None
    if not ptype:
        E(f"{where} has no **Type:**")
    elif ptype not in PLACE_TYPES:
        W(f"{where} has type '{ptype}'; use one of {sorted(PLACE_TYPES)}")
    km = re.search(r"\*\*Tier:\*\*\s*([A-Za-z]+)", block)
    tier = km.group(1).lower() if km else None
    if ptype in SERVICES:
        if tier not in TIERS:
            E(f"{where} is a {ptype} and needs **Tier:** low, middle, or high")
        else:
            tiers_seen.add(tier)
        priced = [r for r in table(block)[1:] if len(r) >= 2 and PRICE.search(r[1])]
        if len(priced) < 3:
            E(f"{where} needs a priced stock table with at least 3 items (found {len(priced)})")
        elif len(priced) > 10:
            W(f"{where} lists {len(priced)} priced items; keep core stock plus a few notable items")
    if not re.search(r"\*\*Proprietor:\*\*\s*\S", block):
        W(f"{where} has no **Proprietor:**")
    if not re.search(r"\*\*Hook:\*\*\s*\S", block):
        W(f"{where} has no **Hook:**")
    qs = quotes(block)
    if ptype == "landmark" and not qs:
        W(f"{where} is a landmark with no read-aloud")
    for q in qs:
        n = words(q)
        if n > 120:
            E(f"{where} read-aloud is {n} words (max 120)")
        elif n < 15 and not q.startswith("**Summary"):
            W(f"{where} read-aloud is only {n} words")


def check_rumors(text, vault, label, lo, hi, E, W):
    t = table(text)
    if len(t) < 2:
        E(f"{label}: no Rumors table")
        return
    hdr = [h.lower() for h in t[0]]
    def col(word):
        return next((i for i, h in enumerate(hdr) if word in h), None)
    hi_, ti, pi, fi = col("hook"), col("truth"), col("points"), col("heard")
    if None in (hi_, ti, pi):
        E(f"{label}: Rumors table needs 'Hook / detail', 'Truth', and 'Points to' columns")
        return
    rows = [r for r in t[1:] if any(c.strip() for c in r)]
    if len(rows) < lo:
        E(f"{label}: {len(rows)} rumor(s); need at least {lo}")
    elif len(rows) > hi:
        W(f"{label}: {len(rows)} rumors; the target is {lo}-{hi}")
    truths = []
    for r in rows:
        r = r + [""] * (len(hdr) - len(r))
        tag = r[ti].strip().lower()
        truths.append(tag)
        if tag not in TRUTH:
            E(f"{label}: rumor '{r[hi_][:30]}' needs a Truth of true, false, or half-true")
        if " / " not in r[hi_]:
            E(f"{label}: rumor '{r[hi_][:30]}' must be 'hook / detail'")
        links = [link_target(x) for x in LINK.findall(r[pi])]
        if not links:
            E(f"{label}: rumor '{r[hi_][:30]}' has no 'Points to' link (every rumor leads somewhere)")
        for l in links:
            if vault and not note_exists(vault, l):
                E(f"{label}: rumor points to [[{l}]], which does not exist")
        if fi is not None and not r[fi].strip():
            W(f"{label}: rumor '{r[hi_][:30]}' has no 'Heard from'")
    if len(rows) >= 3 and all(x == "true" for x in truths):
        W(f"{label}: every rumor is true; include at least one false or half-true")


def check_secrets(text, label, E, W):
    t = table(text)
    if len(t) < 2:
        E(f"{label}: threads is set but there is no 'Secrets seeded' table")
        return
    for r in t[1:]:
        clues = [c for c in r[1:] if c.strip()]
        sources = {c.split(",")[0].strip().lower() for c in clues}
        if len(sources) < 3:
            E(f"{label}: secret '{r[0][:40]}' has clues from only {len(sources)} distinct source(s); need 3")
        types = [re.search(r"\b(static|flexible|proactive|reactive)\b", c, re.I) for c in clues]
        for c, ty in zip(clues, types):
            if not ty:
                W(f"{label}: clue '{c[:40]}' has no type (static, flexible, proactive, reactive)")
            if not re.search(r"→|->", c):
                W(f"{label}: clue '{c[:40]}' has no '→ lead'")
        if clues and all(ty and ty.group(1).lower() == "static" for ty in types):
            W(f"{label}: secret '{r[0][:40]}': every clue is static; make at least one flexible or proactive")


def arrival(body):
    head = re.split(r"(?m)^##\s", body, maxsplit=1)[0]
    return [q for q in quotes(head) if not q.startswith("**Summary")]


def common(fm, body, name, vault, E, W):
    """Checks shared by every settlement, district, and place note."""
    low = strip_code(body)
    if PLACEHOLDER.search(low):
        E("template placeholder text left in the note (<...> or empty [[]])")
    if not re.search(r">\s*\*\*Summary:\*\*\s*\S", body):
        E("missing the Summary line")
    for f in ("status", "parent"):
        if fm.get(f) in (None, "", []):
            E(f"frontmatter '{f}' is empty")
    arr = arrival(body)
    if not arr:
        W("no arrival read-aloud under the title")
    for q in arr:
        n = words(q)
        if n > 120:
            E(f"arrival read-aloud is {n} words (max 120)")
    if vault:
        story = {os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(vault, "Story", "**", "*.md"), recursive=True)}
        for raw in LINK.findall(low):
            if link_target(raw) in story:
                E(f"body links to Story note [[{raw}]]; use plain text (the threads property carries the link)")
    avoid = avoid_list(vault)
    if avoid:
        lowtxt = body.lower()
        for ph in avoid:
            if len(ph) >= 4 and ph in lowtxt:
                E(f"contains Avoid-list phrase: {ph!r}")
    if not re.search(r"(?m)^##\s+Appeared in play", body):
        W("no 'Appeared in play' section")


def check_faction(path, E, W):
    fm, body, err = load(path)
    name = os.path.splitext(os.path.basename(path))[0]
    if err:
        E(f"faction {name}: {err}"); return
    secs = sections(body)
    if fm.get("type") != "faction":
        E(f"faction {name}: type must be 'faction'")
    for s in ("Want", "Resources", "Offstage moves"):
        if not secs.get(s, "").strip():
            E(f"faction {name}: missing '## {s}'")
    moves = [l for l in secs.get("Offstage moves", "").splitlines() if re.match(r"\s*\d+\.\s+\S", l)]
    if len(moves) < 2:
        E(f"faction {name}: needs 2-3 ordered offstage moves (found {len(moves)})")
    elif len(moves) > 3:
        W(f"faction {name}: {len(moves)} offstage moves; keep it to 2-3")
    if PLACEHOLDER.search(strip_code(body)):
        E(f"faction {name}: template placeholder text left in the note")

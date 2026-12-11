#!/usr/bin/env python3
"""Render a simple dungeon/building battle map as SVG from a JSON layout spec.

Usage: python tools/mapgen.py layout.json [out.svg]
Validates, analyzes (entrances, loops, chokepoints), writes the SVG and a Mermaid diagram (out.mmd).

Spec (all coordinates in grid cells, origin top-left, 1 cell = 5 ft):
{
  "title": "Maggot Queen's Lair",
  "inches_per_cell": 1,                                    # print scale; 1 = one inch squares for minis
  "rooms":     [{"id": "1", "name": "Portal Chamber", "x": 0, "y": 0, "w": 10, "h": 8}],
  "corridors": [{"x": 10, "y": 3, "w": 4, "h": 2}],
  "doors":     [{"x": 10, "y": 3, "side": "e"}],       # side: n|s|e|w of that cell
  "features":  [{"x": 3, "y": 3, "kind": "hazard", "label": "Egg sac"}],
  "entrances": [{"x": 0, "y": 4, "side": "w", "name": "Main gate", "kind": "main"}]   # kind: main|secret|unusual
}
Walls are drawn wherever floor meets empty space, and between two different rooms.
Corridors are open to the rooms they touch. Feature kinds: hazard, treasure, stairs, enemy, other.
"""
import json, sys, html

CELL = 30
KIND = {"hazard": ("#b3402a", "H"), "treasure": ("#b08a1c", "T"), "stairs": ("#555", "S"),
        "enemy": ("#6b2d8a", "E"), "other": ("#2a6f97", "*")}

def render(spec):
    owner = {}
    for r in spec.get("rooms", []):
        for x in range(r["x"], r["x"] + r["w"]):
            for y in range(r["y"], r["y"] + r["h"]):
                owner[(x, y)] = ("room", str(r["id"]))
    for i, c in enumerate(spec.get("corridors", [])):
        for x in range(c["x"], c["x"] + c["w"]):
            for y in range(c["y"], c["y"] + c["h"]):
                owner.setdefault((x, y), ("corr", f"c{i}"))
    if not owner:
        raise SystemExit("empty layout")
    minx = min(x for x, _ in owner) - 1; miny = min(y for _, y in owner) - 1
    maxx = max(x for x, _ in owner) + 2; maxy = max(y for _, y in owner) + 2
    W, H = (maxx - minx) * CELL, (maxy - miny) * CELL
    legend_rows = [(str(r["id"]), r.get("name", "")) for r in spec.get("rooms", [])]
    LH = 22 * (len(legend_rows) + 2)
    px = lambda x: (x - minx) * CELL
    py = lambda y: (y - miny) * CELL
    inch = float(spec.get("inches_per_cell", 1))   # print scale: 1 square = 1 inch by default (miniatures)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W/CELL*inch:.2f}in" height="{(H+LH)/CELL*inch:.2f}in" viewBox="0 0 {W} {H+LH}" font-family="Georgia, serif">',
           f'<rect width="{W}" height="{H+LH}" fill="#f4efe4"/>']
    # floor
    for (x, y), (kind, _) in owner.items():
        out.append(f'<rect x="{px(x)}" y="{py(y)}" width="{CELL}" height="{CELL}" fill="{"#e8dcc0" if kind=="room" else "#ddd0b0"}"/>')
    # grid
    for gx in range(minx, maxx + 1):
        out.append(f'<line x1="{px(gx)}" y1="0" x2="{px(gx)}" y2="{H}" stroke="#00000014"/>')
    for gy in range(miny, maxy + 1):
        out.append(f'<line x1="0" y1="{py(gy)}" x2="{W}" y2="{py(gy)}" stroke="#00000014"/>')
    # doors (set of (x,y,side)), normalised so both sides of an edge match
    doors = {}
    for d in spec.get("doors", []):
        doors[(d["x"], d["y"], d["side"])] = d
    def has_door(x, y, side):
        opp = {"n": ("s", 0, -1), "s": ("n", 0, 1), "e": ("w", 1, 0), "w": ("e", -1, 0)}[side]
        return (x, y, side) in doors or (x + opp[1], y + opp[2], opp[0]) in doors
    edges = {"n": (0, 0, 1, 0, 0, -1), "s": (0, 1, 1, 1, 0, 1), "w": (0, 0, 0, 1, -1, 0), "e": (1, 0, 1, 1, 1, 0)}
    for (x, y), own in owner.items():
        for side, (ax, ay, bx, by, dx, dy) in edges.items():
            nb = owner.get((x + dx, y + dy))
            wall = nb is None or (nb != own and own[0] == "room" and nb[0] == "room")
            x1, y1, x2, y2 = px(x + ax), py(y + ay), px(x + bx), py(y + by)
            if wall and not has_door(x, y, side):
                out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#2b2118" stroke-width="4" stroke-linecap="square"/>')
            elif wall:
                mx, my = (x1 + x2) / 2, (y1 + y2) / 2
                horiz = y1 == y2
                w, h = (CELL * 0.6, 8) if horiz else (8, CELL * 0.6)
                out.append(f'<rect x="{mx - w/2}" y="{my - h/2}" width="{w}" height="{h}" fill="#8b5a2b" stroke="#2b2118" stroke-width="1.5"/>')
            if has_door(x, y, side) and not wall:   # doorway drawn in an open edge
                mx, my = (x1 + x2) / 2, (y1 + y2) / 2
                horiz = y1 == y2
                w, h = (CELL * 0.6, 8) if horiz else (8, CELL * 0.6)
                out.append(f'<rect x="{mx - w/2}" y="{my - h/2}" width="{w}" height="{h}" fill="#8b5a2b" stroke="#2b2118" stroke-width="1.5"/>')
    # room numbers
    for r in spec.get("rooms", []):
        cx, cy = px(r["x"]) + 16, py(r["y"]) + 18   # top-left corner, clear of features
        out.append(f'<text x="{cx}" y="{cy}" font-size="22" font-weight="bold" fill="#2b2118" text-anchor="middle" dominant-baseline="central" opacity="0.8">{html.escape(str(r["id"]))}</text>')
    # features
    for f in spec.get("features", []):
        col, glyph = KIND.get(f.get("kind", "other"), KIND["other"])
        cx, cy = px(f["x"]) + CELL / 2, py(f["y"]) + CELL / 2
        out.append(f'<circle cx="{cx}" cy="{cy}" r="10" fill="{col}" stroke="#2b2118" stroke-width="1.5"/>')
        out.append(f'<text x="{cx}" y="{cy}" font-size="12" font-weight="bold" fill="#fff" text-anchor="middle" dominant-baseline="central">{glyph}</text>')
    # entrances
    for i, e in enumerate(spec.get("entrances", [])):
        dx, dy = {"n": (0, -1), "s": (0, 1), "e": (1, 0), "w": (-1, 0)}[e["side"]]
        cx = px(e["x"]) + CELL / 2 + dx * (CELL / 2 + 12)
        cy = py(e["y"]) + CELL / 2 + dy * (CELL / 2 + 12)
        out.append(f'<circle cx="{cx}" cy="{cy}" r="11" fill="#2f6b3a" stroke="#2b2118" stroke-width="1.5"/>')
        out.append(f'<text x="{cx}" y="{cy}" font-size="12" font-weight="bold" fill="#fff" text-anchor="middle" dominant-baseline="central">E{i+1}</text>')
    # legend
    y = H + 22
    out.append(f'<text x="12" y="{y}" font-size="16" font-weight="bold" fill="#2b2118">{html.escape(spec.get("title", "Map"))} (1 square = 5 ft)</text>')
    for rid, name in legend_rows:
        y += 22
        out.append(f'<text x="12" y="{y}" font-size="14" fill="#2b2118">{html.escape(rid)}. {html.escape(name)}</text>')
    ents_l = spec.get("entrances", [])
    if ents_l:
        y2 = H + 22
        out.append(f'<text x="{W*0.75}" y="{y2}" font-size="13" font-weight="bold" fill="#2b2118">Entrances</text>')
        for i, e in enumerate(ents_l):
            out.append(f'<text x="{W*0.75}" y="{y2+18*(i+1)}" font-size="12" fill="#2f6b3a">E{i+1}: {html.escape(e.get("name", ""))} ({e.get("kind", "main")})</text>')
    feats = [f for f in spec.get("features", []) if f.get("label")]
    if feats:
        out.append(f'<text x="{W/2}" y="{H+22}" font-size="13" font-weight="bold" fill="#2b2118">Features</text>')
        for i, f in enumerate(feats):
            col, glyph = KIND.get(f.get("kind", "other"), KIND["other"])
            out.append(f'<text x="{W/2}" y="{H+22+18*(i+1)}" font-size="12" fill="{col}">{glyph}: {html.escape(f["label"])}</text>')
    out.append("</svg>")
    return "\n".join(out)

def validate(spec):
    """Return (errors, warnings) for a layout spec."""
    errs, warns = [], []
    rooms = spec.get("rooms", [])
    ids = [str(r["id"]) for r in rooms]
    for i in {x for x in ids if ids.count(x) > 1}:
        errs.append(f"duplicate room id {i}")
    own = {}
    for r in rooms:
        for x in range(r["x"], r["x"] + r["w"]):
            for y in range(r["y"], r["y"] + r["h"]):
                if (x, y) in own:
                    errs.append(f"room {r['id']} overlaps room {own[(x, y)][1]} near ({x},{y})")
                    break
                own[(x, y)] = ("room", str(r["id"]))
            else:
                continue
            break
    for i, c in enumerate(spec.get("corridors", [])):
        for x in range(c["x"], c["x"] + c["w"]):
            for y in range(c["y"], c["y"] + c["h"]):
                if own.get((x, y), ("",))[0] == "room":
                    warns.append(f"corridor {i} runs through room {own[(x, y)][1]} at ({x},{y})")
                own.setdefault((x, y), ("corr", f"c{i}"))
    # doors must sit on floor cells
    for d in spec.get("doors", []):
        if (d["x"], d["y"]) not in own:
            errs.append(f"door at ({d['x']},{d['y']}) is not on a floor cell")
        if d.get("side") not in ("n", "s", "e", "w"):
            errs.append(f"door at ({d['x']},{d['y']}) has bad side {d.get('side')!r}")
    for f in spec.get("features", []):
        if (f["x"], f["y"]) not in own:
            errs.append(f"feature '{f.get('label', f.get('kind'))}' at ({f['x']},{f['y']}) is not on a floor cell")
    for e in spec.get("entrances", []):
        if (e["x"], e["y"]) not in own:
            errs.append(f"entrance '{e.get('name')}' at ({e['x']},{e['y']}) is not on a floor cell")
        if e.get("side") not in ("n", "s", "e", "w"):
            errs.append(f"entrance '{e.get('name')}' has bad side {e.get('side')!r}")
    # connectivity over owners: open edges join corridor/anything; room-room only through a door
    doors = {(d["x"], d["y"], d["side"]) for d in spec.get("doors", [])}
    step = {"n": (0, -1), "s": (0, 1), "e": (1, 0), "w": (-1, 0)}
    adj = {}
    for (x, y), o in own.items():
        adj.setdefault(o, set())
        for side, (dx, dy) in step.items():
            n = own.get((x + dx, y + dy))
            if not n or n == o:
                continue
            opp = {"n": "s", "s": "n", "e": "w", "w": "e"}[side]
            door = (x, y, side) in doors or (x + dx, y + dy, opp) in doors
            if o[0] == "corr" or n[0] == "corr" or door:
                adj[o].add(n); adj.setdefault(n, set()).add(o)
    if adj:
        start = next(iter(adj)); seen = {start}; stack = [start]
        while stack:
            for n in adj[stack.pop()]:
                if n not in seen:
                    seen.add(n); stack.append(n)
        missing = sorted(o[1] for o in adj if o not in seen and o[0] == "room")
        if missing:
            errs.append(f"rooms not connected to the rest: {', '.join(missing)}")
    return errs, warns

STEP = {"n": (0, -1), "s": (0, 1), "e": (1, 0), "w": (-1, 0)}
OPP = {"n": "s", "s": "n", "e": "w", "w": "e"}

def _graph(spec):
    """Owner map and adjacency over rooms, corridors, and entrances."""
    own = {}
    for r in spec.get("rooms", []):
        for x in range(r["x"], r["x"] + r["w"]):
            for y in range(r["y"], r["y"] + r["h"]):
                own[(x, y)] = ("room", str(r["id"]))
    for i, c in enumerate(spec.get("corridors", [])):
        for x in range(c["x"], c["x"] + c["w"]):
            for y in range(c["y"], c["y"] + c["h"]):
                own.setdefault((x, y), ("corr", f"c{i}"))
    doors = {(d["x"], d["y"], d["side"]) for d in spec.get("doors", [])}
    adj = {o: set() for o in set(own.values())}
    for (x, y), o in own.items():
        for side, (dx, dy) in STEP.items():
            n = own.get((x + dx, y + dy))
            if not n or n == o:
                continue
            door = (x, y, side) in doors or (x + dx, y + dy, OPP[side]) in doors
            if o[0] == "corr" or n[0] == "corr" or door:
                adj[o].add(n); adj[n].add(o)
    for i, e in enumerate(spec.get("entrances", [])):
        node = ("ent", e.get("name") or f"Entrance {i+1}")
        adj.setdefault(node, set())
        o = own.get((e["x"], e["y"]))
        if o:
            adj[node].add(o); adj[o].add(node)
    return own, adj

def _reach(adj, starts, removed=None):
    seen = {s for s in starts if s != removed}
    stack = list(seen)
    while stack:
        for n in adj[stack.pop()]:
            if n != removed and n not in seen:
                seen.add(n); stack.append(n)
    return seen

def analyze(spec):
    """Structure report: entrances, loops, dead ends, chokepoints, plus warnings."""
    own, adj = _graph(spec)
    rooms = sorted(o for o in adj if o[0] == "room")
    ents = [o for o in adj if o[0] == "ent"]
    # room-level graph: contract corridors
    redges = set()
    for r in rooms:
        seen = {r}; stack = [r]
        while stack:
            for n in adj[stack.pop()]:
                if n in seen or n[0] == "ent":
                    continue
                seen.add(n)
                if n[0] == "room":
                    redges.add(frozenset((r[1], n[1])))
                else:
                    stack.append(n)
    comps = 0; left = set(rooms)
    while left:
        comps += 1
        start = next(iter(left))
        stack = [start]; seen = {start}
        adjr = {}
        for e in redges:
            a, b = tuple(e); adjr.setdefault(a, set()).add(b); adjr.setdefault(b, set()).add(a)
        while stack:
            u = stack.pop()
            for v in adjr.get(u[1], ()):
                if ("room", v) not in seen:
                    seen.add(("room", v)); stack.append(("room", v))
        left -= seen
    loops = len(redges) - len(rooms) + comps
    degree = {r[1]: 0 for r in rooms}
    for e in redges:
        for r in e:
            degree[r] += 1
    dead_ends = sorted(r for r, d in degree.items() if d == 1)
    chokepoints = []
    if ents:
        for n in adj:
            if n[0] == "ent":
                continue
            reach = _reach(adj, ents, removed=n)
            lost = sorted(r[1] for r in rooms if r not in reach and r != n)
            if lost:
                label = f"room {n[1]}" if n[0] == "room" else "corridor " + n[1][1:] + " (touching rooms " + ", ".join(sorted({m[1] for m in adj[n] if m[0] == "room"})) + ")"
                chokepoints.append({"at": label, "cuts_off": lost})
    warns = []
    if len(ents) < 2:
        warns.append(f"only {len(ents)} entrance(s); aim for 2 or more (one may be secret or unusual)")
    if loops < 1:
        warns.append("no loops; join two branches so the party can circle back")
    for c in chokepoints:
        warns.append(f"chokepoint at {c['at']} cuts off rooms {', '.join(c['cuts_off'])}; provide alternate routes or accept it as a deliberate barrier")
    return {"rooms": len(rooms), "entrances": len(ents), "loops": loops,
            "dead_end_rooms": dead_ends, "chokepoints": chokepoints, "warnings": warns}

def mermaid(spec):
    """Mermaid flowchart of rooms (nodes) and routes (edges) for pasting into a note."""
    own, adj = _graph(spec)
    clean = lambda t: str(t).replace('"', "'")
    names = {str(r["id"]): r.get("name", "") for r in spec.get("rooms", [])}
    ents = [o for o in adj if o[0] == "ent"]
    eid = {e: f"E{i+1}" for i, e in enumerate(ents)}
    comp, comps = {}, []
    for c in [o for o in adj if o[0] == "corr"]:
        if c in comp:
            continue
        idx = len(comps); comps.append([]); stack = [c]; comp[c] = idx
        while stack:
            u = stack.pop(); comps[idx].append(u)
            for v in adj[u]:
                if v[0] == "corr" and v not in comp:
                    comp[v] = idx; stack.append(v)
    lines = ["flowchart LR"]
    for rid, nm in names.items():
        lines.append(f'  R{rid}["{clean(rid)}. {clean(nm)}"]')
    for e, i in eid.items():
        lines.append(f'  {i}(["{clean(e[1])}"])')
    for idx, members in enumerate(comps):
        rs = sorted({n[1] for u in members for n in adj[u] if n[0] == "room"})
        es = sorted({eid[n] for u in members for n in adj[u] if n[0] == "ent"})
        if len(rs) == 2 and not es:
            lines.append(f"  R{rs[0]} --- R{rs[1]}")
        else:
            j = f"J{idx+1}"
            lines.append(f"  {j}(( ))")
            lines += [f"  {j} --- R{r}" for r in rs]
            lines += [f"  {e} --> {j}" for e in es]
    seen = set()
    for u in sorted(adj):
        if u[0] != "room":
            continue
        for v in sorted(adj[u]):
            if v[0] == "room" and (v, u) not in seen:
                seen.add((u, v)); lines.append(f"  R{u[1]} ---|door| R{v[1]}")
            elif v[0] == "ent":
                lines.append(f"  {eid[v]} --> R{u[1]}")
    return "\n".join(lines)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    errs, warns = validate(spec)
    for e in errs: print("ERROR", e)
    if errs:
        sys.exit("layout invalid; fix the errors above")
    a = analyze(spec)
    for w in warns + a["warnings"]: print("WARN ", w)
    print(f"rooms={a['rooms']} entrances={a['entrances']} loops={a['loops']} dead_end_rooms={a['dead_end_rooms']}")
    dest = sys.argv[2] if len(sys.argv) > 2 else sys.argv[1].rsplit(".", 1)[0] + ".svg"
    if not dest.lower().endswith(".svg"):
        sys.exit(f"output path must end in .svg (got {dest!r}); omit it to write next to the JSON")
    open(dest, "w", encoding="utf-8").write(render(spec))
    mmd = dest[:-4] + ".mmd"
    open(mmd, "w", encoding="utf-8").write(mermaid(spec) + "\n")
    print("wrote", dest, "and", mmd)

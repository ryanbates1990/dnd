#!/usr/bin/env python3
"""Check an Obsidian vault: frontmatter parses, required props exist, wikilinks resolve.

Usage: python tools/check_vault.py vaults/<name> [--strict]
Exit code 1 if any error is found. Requires PyYAML (pip install pyyaml).
"""
import re, sys, os, glob
try:
    import yaml
except ImportError:
    sys.exit("PyYAML missing: pip install pyyaml")

REQUIRED = ["type", "status"]           # keep this list small on purpose
LAYERS = {"World", "Story", "Sessions"}
# One-way link rule. Body links: Sessions -> Story -> World only.
# Exception: World notes may reference Story threads through frontmatter properties (e.g. `threads`).
FORBIDDEN = {"World": {"Story", "Sessions"}, "Story": {"Sessions"}}
FORBIDDEN_FM = {"World": {"Sessions"}, "Story": {"Sessions"}}
SKIP_DIRS = {".obsidian", "Templates", ".trash"}
LINK = re.compile(r"\[\[([^\]]+)\]\]")
FM = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)

def strip_code(text):
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", text)

def main(root, strict=False):
    notes = {}                           # name -> [relative paths]
    paths = []
    for p in glob.glob(os.path.join(root, "**", "*.md"), recursive=True):
        rel = os.path.relpath(p, root)
        if set(rel.replace("\\", "/").split("/")) & SKIP_DIRS:
            continue
        paths.append((p, rel))
        notes.setdefault(os.path.splitext(os.path.basename(p))[0], []).append(rel)

    # non-markdown files (images, svg, pdf) are valid link targets by full filename
    attachments = set()
    for p in glob.glob(os.path.join(root, "**", "*.*"), recursive=True):
        rel = os.path.relpath(p, root)
        if set(rel.replace("\\", "/").split("/")) & SKIP_DIRS or p.endswith(".md"):
            continue
        attachments.add(os.path.basename(p))

    errors, warns = [], []
    for name, rels in notes.items():
        if len(rels) > 1:
            errors.append(f"duplicate note name '{name}': {', '.join(rels)}")

    for p, rel in paths:
        text = open(p, encoding="utf-8").read()
        m = FM.match(text)
        if not m:
            warns.append(f"{rel}: no frontmatter")
            fm, body = {}, text
        else:
            body = text[m.end():]
            try:
                fm = yaml.safe_load(m.group(1)) or {}
                if not isinstance(fm, dict):
                    raise ValueError("frontmatter is not a key/value map")
            except Exception as e:
                errors.append(f"{rel}: invalid frontmatter ({str(e).splitlines()[0]})")
                fm = {}
            for k in REQUIRED:
                if k not in fm:
                    warns.append(f"{rel}: missing '{k}'")
        top = rel.replace("\\", "/").split("/")[0]
        links = [(r, FORBIDDEN) for r in LINK.findall(strip_code(body))] + \
                [(r, FORBIDDEN_FM) for r in LINK.findall(str(fm))]
        for raw, rule in links:
            target = re.split(r"[|#^]", raw)[0].strip()
            if not target:
                continue
            tname = os.path.basename(target)
            if tname in attachments:
                continue
            if tname not in notes:
                errors.append(f"{rel}: broken link [[{raw}]]")
                continue
            ttop = notes[tname][0].replace("\\", "/").split("/")[0]
            if ttop in rule.get(top, set()):
                errors.append(f"{rel}: {top} must not link to {ttop} ([[{raw}]])")

    linked = set()
    for p, rel in paths:
        text = open(p, encoding="utf-8").read()
        for raw in LINK.findall(text):
            linked.add(os.path.basename(re.split(r"[|#^]", raw)[0].strip()))
    for name, rels in notes.items():
        if name not in linked and name.lower() not in {"home"}:
            warns.append(f"{rels[0]}: orphan (nothing links here)")

    for w in warns: print("WARN ", w)
    for e in errors: print("ERROR", e)
    print(f"{len(paths)} notes, {len(errors)} errors, {len(warns)} warnings")
    return 1 if errors or (strict and warns) else 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], "--strict" in sys.argv))

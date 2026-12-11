#!/usr/bin/env python3
"""Scaffold a campaign vault: layers, templates, voice seed, balance notes, Obsidian settings.

Usage: python tools/new_vault.py <name>      # creates vaults/<name>/
Refuses to touch an existing vault.
"""
import os, shutil, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LIB = os.path.join(ROOT, "library")
DIRS = ["World/Locations", "World/Sites", "World/NPCs", "World/Factions", "World/Items",
        "World/Tables", "World/StatBlocks", "Story/Threads", "Story/Villains", "Story/Arcs", "Story/Party",
        "Sessions", "Rules", "Templates", ".obsidian"]

def main(name):
    dest = os.path.join(ROOT, "vaults", name)
    if os.path.exists(dest):
        sys.exit(f"vaults/{name} already exists; not touching it")
    for d in DIRS:
        os.makedirs(os.path.join(dest, d))
    for f in os.listdir(os.path.join(LIB, "templates")):
        if f != "home.md":
            shutil.copy(os.path.join(LIB, "templates", f), os.path.join(dest, "Templates", f))
    shutil.copy(os.path.join(LIB, "templates", "home.md"), os.path.join(dest, "Home.md"))
    shutil.copy(os.path.join(LIB, "Voice.seed.md"), os.path.join(dest, "Voice.md"))
    shutil.copy(os.path.join(LIB, "balance", "Balance.md"), os.path.join(dest, "Rules", "Balance.md"))
    for f in os.listdir(os.path.join(LIB, "obsidian")):
        shutil.copy(os.path.join(LIB, "obsidian", f), os.path.join(dest, ".obsidian", f))
    print(f"created vaults/{name}. Open that folder in Obsidian (Open folder as vault).")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])

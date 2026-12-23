#!/usr/bin/env python3
"""Print one short cleaning checklist.

    python checklist.py kitchen low
    python checklist.py --surprise low      picks a room for you
    python checklist.py bedroom low --one   first item only

Standard library only. Edit checklists.json to make the lists yours.
"""
import argparse
import json
import pathlib
import random

DATA = json.loads(pathlib.Path(__file__).with_name("checklists.json").read_text(encoding="utf-8"))
LEVELS = ["low", "medium", "high"]


def main():
    p = argparse.ArgumentParser(description="Print one short cleaning checklist.")
    p.add_argument("room", nargs="?", choices=sorted(DATA))
    p.add_argument("energy", nargs="?", choices=LEVELS, default="low")
    p.add_argument("--surprise", choices=LEVELS, metavar="ENERGY", help="pick a random room at this energy level")
    p.add_argument("--one", action="store_true", help="show the first item only")
    a = p.parse_args()

    if a.surprise:
        room, energy = random.choice(sorted(DATA)), a.surprise
    elif a.room:
        room, energy = a.room, a.energy
    else:
        p.error("name a room, or use --surprise low")

    items = DATA[room][energy][:1] if a.one else DATA[room][energy]
    print(f"{room} / {energy} energy")
    for item in items:
        print(f"[ ] {item}")
    print("One item is a full session.")


if __name__ == "__main__":
    main()

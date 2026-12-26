#!/usr/bin/env python3
"""Write the one-line grilled cheese recipe to /output/entry.txt."""

import os

ENTRY = (
    "Mayo two thick sourdough slices outside edge-to-edge, 1 tsp each, "
    "fill with 2 oz grated cheddar-Gruyere, cook medium-low 3 min a side, "
    "then stand it on its edge 1 min so steam never sogs the crust."
)


def main():
    # Gate self-check: one sentence, 1-200 characters, single line.
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

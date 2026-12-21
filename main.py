"""Grandpa's Funniest One-Liner entry.

Writes one short grandpa text message to /output/entry.txt.
The joke is built around a small, very grandpa mix-up: dentures
left in the wrong drinking glass, announced to the family like
a perfectly normal household update.
"""

import os

LINE = (
    "If your lemonade smiles back, don't panic — I left my teeth "
    "in the wrong glass again. Love, Grandpa (currently toothless)"
)


def output_path():
    """Return the harness output path when available, else a local one."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main():
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= 200, len(line)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    print(f"({len(line)} characters -> {path})")


if __name__ == "__main__":
    main()

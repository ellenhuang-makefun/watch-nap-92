"""Sleeping in a meeting: the watch scored the nap 92.

Prints the entry and writes it to entry.txt in the output directory
named by MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os

ENTRY = (
    "Sorry \u2014 my watch gave that nap a 92. "
    "It's the best performance review I've had all year."
)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return path


def main():
    path = write_entry(output_dir())
    assert os.path.getsize(path) == len(ENTRY.encode("utf-8"))
    assert 1 <= len(ENTRY) <= 160
    print(ENTRY)


if __name__ == "__main__":
    main()

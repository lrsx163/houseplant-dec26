"""Low-Maintenance: one houseplant excuse, written to /output/entry.txt.

Entry for the make.fun houseplant one-sentence bounty. The joke turns
on contrast: the real plant dies unnoticed while the plastic neighbour
gets a week of careful watering and praise for being low-maintenance.
Embarrassment, not thirst, is the stated cause, which keeps the excuse
in the plant's own wounded voice. The README carries the three live
make.fun badges (bounty, rank, reward) required by the kit check.
"""

import os

ENTRY = (
    "I didn't die of thirst, I died of embarrassment after your holiday "
    "neighbour watered the plastic plant beside me for a week and praised "
    "how low-maintenance it was."
)


def write_entry(path: str = "/output/entry.txt") -> None:
    """Write ENTRY as UTF-8 and leave the file readable (mode 0644)."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()

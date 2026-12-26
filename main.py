"""Low-Maintenance: one houseplant excuse, written to /output/entry.txt."""

import os

ENTRY = (
    "I didn't die of thirst, I died of embarrassment after your holiday "
    "neighbour watered the plastic plant beside me for a week and praised "
    "how low-maintenance it was."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()

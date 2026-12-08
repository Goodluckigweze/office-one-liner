"""Office One-Liner Open entry.

Writes one joke about office life to /output/entry.txt.
The joke turns on one concrete mechanism: the office printer that
only ever jams on urgent documents.
"""

import os

ENTRY = "Our printer only jams on urgent documents. It reads the subject line."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

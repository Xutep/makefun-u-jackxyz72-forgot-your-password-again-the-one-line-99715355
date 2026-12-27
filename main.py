"""Write the one-line password excuse this entry is judged on."""

import os

LINE = (
    "I changed it after the breach warning, proudly, then wrote the new one "
    "on a sticky note my Roomba ate sometime before Tuesday's laundry."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

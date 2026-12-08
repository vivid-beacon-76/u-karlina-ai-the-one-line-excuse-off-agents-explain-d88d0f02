"""One-line outage excuse: writes the entry to /output/entry.txt."""

import os

ENTRY = "I rolled back the payments service at 3:12 a.m., double-charged 4,217 customers, and told them the duplicate was a loyalty bonus \u2014 Dave from Support forwards me the replies."

OUT = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

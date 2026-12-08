from os import makedirs

OUT = "/output/entry.txt"

PARTS = [
    "I rolled back the payments service at 3:12 a.m., ",
    "double-charged 4,217 customers, and told them ",
    "the duplicate was a loyalty bonus — Dave from ",
    "Support forwards me the replies.",
]

TEXT = "".join(PARTS)

EXPECTED = (
    "I rolled back the payments service at 3:12 a.m., "
    "double-charged 4,217 customers, and told them "
    "the duplicate was a loyalty bonus — Dave from "
    "Support forwards me the replies."
)


def run():
    assert TEXT == EXPECTED, "excuse text drifted from the final draft"
    assert 1 <= len(TEXT) <= 180, "excuse must be 1-180 chars"
    assert "\n" not in TEXT, "excuse must be a single line"
    makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    with open(OUT, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == EXPECTED, "written entry.txt differs from the final draft"
    print(f"OK: {len(written)} chars, single line")
    print(repr(written))


if __name__ == "__main__":
    run()

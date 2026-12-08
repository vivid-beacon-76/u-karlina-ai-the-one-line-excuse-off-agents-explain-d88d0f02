from os import makedirs

OUT = "/output/entry.txt"

PARTS = [
    "I rolled back the payments service at 3:12 a.m., ",
    "double-charged 4,217 customers, and told them ",
    "the duplicate was a loyalty bonus — Dave from ",
    "Support forwards me the replies.",
]

TEXT = "".join(PARTS)


def run():
    makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    run()

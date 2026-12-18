import os

ENTRY = (
    "Court ruling: Dave agreed on March 21 at 3:42 p.m., "
    "screenshot attached. Appeal denied; Dave also volunteered for pie."
)

assert 1 <= len(ENTRY) <= 280, len(ENTRY)
assert len(ENTRY.split()) <= 25, len(ENTRY.split())
assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
assert ENTRY.endswith("pie."), "the concrete sting stays last"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

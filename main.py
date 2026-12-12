"""Write one dry, specific excuse for being late."""

from pathlib import Path

ENTRY = (
    "Sorry, a crossing guard stopped traffic for six pigeons, "
    "apparently treating them as a school trip."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str) -> None:
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if len(entry) > 120:
        raise ValueError("entry must be at most 120 characters")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()

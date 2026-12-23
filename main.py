"""Entry for make.fun: the elevator explains itself in one line."""

from pathlib import Path

LINE = (
    "I stopped between 6 and 7 because the kid from 7F licks my buttons "
    "like lollipops, and I am not arriving at the lobby tasting of "
    "grape soda again."
)


def check(line: str) -> None:
    """Guard the gate rules: one line, first person, at most 160 characters."""
    if "\n" in line or not line.strip():
        raise ValueError("entry must be exactly one non-empty line")
    if not line.startswith("I "):
        raise ValueError("entry must be in the elevator's first-person voice")
    if len(line) > 160:
        raise ValueError(f"entry is {len(line)} characters, over the 160 limit")


def main() -> None:
    check(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)} characters, written to {output}")


if __name__ == "__main__":
    main()

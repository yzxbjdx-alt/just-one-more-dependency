"""make.fun entry: Just One More Dependency one-liner."""

import os

ENTRY = (
    "It's 11 lines for one is-odd check. Its 214 dependencies include Dave, "
    "who now has to approve our Friday releases."
)


def validate_entry(text: str) -> str:
    """Return the entry stripped, rejecting anything that is not one line."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > 280:
        raise ValueError(f"entry too long: {len(cleaned)} chars (max 280)")
    return cleaned


def main() -> None:
    entry = validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()

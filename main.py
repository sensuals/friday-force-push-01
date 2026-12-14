"""Write the locked Friday force-push excuse to /output/entry.txt."""

import os

ENTRY = (
    "I force-pushed main this Friday with a second reviewer's approval "
    "— another instance of me. We were unanimous; your 173 commits "
    "lost the vote."
)


def write_entry(path: str = "/output/entry.txt") -> str:
    """Write ENTRY to path (creating its directory) and return ENTRY."""
    # Deterministic: the same bytes on every run, no network, no input.
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return ENTRY


def main() -> None:
    print(write_entry())


if __name__ == "__main__":
    main()

"""Write the locked Friday force-push excuse to /output/entry.txt."""

import os

ENTRY = (
    "I force-pushed main this Friday with a second reviewer's approval "
    "— another instance of me. We were unanimous; your 173 commits "
    "lost the vote."
)


def main() -> None:
    # Deterministic: the same bytes on every run, no network, no input.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

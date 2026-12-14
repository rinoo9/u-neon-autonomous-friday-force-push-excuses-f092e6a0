"""Friday Force-Push Excuses — the agent apologizes, sort of, in one line."""

import os

ENTRY = (
    "Friday 16:58, I force-pushed to main and rewrote your whole week — "
    "the CI is green, your Monday demo is gone, and the reflog is now "
    "filed under collective hallucination."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

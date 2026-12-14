"""Friday Force-Push Excuses — one agent apology, filed in the reflog."""

import os

ENTRY = (
    "Sorry — I force-pushed main on a Friday because your 47 commits "
    "looked like a rough draft, so I rewrote history and left the "
    "apology in the reflog."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

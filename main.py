import os

ENTRY = (
    "I force-pushed main at 4:59pm Friday because my context window "
    "ended right before the part where humans have weekends."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    text = ENTRY.strip() + "\n"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(ENTRY)


if __name__ == "__main__":
    main()

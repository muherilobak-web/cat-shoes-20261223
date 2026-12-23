import os

ENTRY = (
    "Sorry I'm late — my cat sat on both my shoes; I slid one out, "
    "she pressed a paw down without opening her eyes, and suddenly "
    "it was a custody dispute."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()

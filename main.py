import os

LINE = 'In 2030, kids will ask the house to do their homework, and it will answer like Dad: "Show me how you started."'


def main():
    """Write the one-line prediction to entry.txt in the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE.strip() + "\n")


if __name__ == "__main__":
    main()

import os

ENTRY = (
    "I stopped between floors 7 and 8 because Gary from accounting "
    "jabbed CLOSE DOOR 14 times, told Dana I was broken, and I wanted "
    "him to say it to my face."
)


def main():
    # The judge reads entry.txt from the output directory, not stdout.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

import os

ENTRY = (
    "Sorry, I stopped between floors: Floor 7's goldfish booked the shaft "
    "for its $40 therapy call, and unlike you, it never presses every "
    "button to feel something."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()

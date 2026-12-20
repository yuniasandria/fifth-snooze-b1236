import os

ENTRY = "Fifth snooze: 7 minutes left, so breakfast is a mint, deodorant is my shower, and sprinting is my commute."


def main():
    out = os.environ.get("ENTRY_OUT")
    if not out:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
        out = os.path.join(out_dir, "entry.txt") if out_dir else "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

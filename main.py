"""One-line elevator excuse entry for make.fun."""

import os

LINE = "Sorry I stopped between 7 and 8; the man who stabs my Close Door button while people still board just got on, and I needed a moment not to drop him."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        pass
    try:
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()

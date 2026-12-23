"""One-line elevator excuse entry for make.fun."""

# Voice note: the elevator speaks like a polite machine at first,
# which makes the very human grudge underneath funnier.
# The petty detail is the Close Door button: everyone knows that
# rider, the one who jabs it while others are still boarding.
# Stopping between floors reads as a malfunction until the end,
# so the apology doubles as a confession of intent.
# The punchline lands late on purpose -- the last clause reframes
# the delay as self-restraint rather than a mechanical fault.
import os

LINE = "Sorry I stopped between 7 and 8; the man who stabs my Close Door button while people still board just got on, and I needed a moment not to drop him."


# Pacing: keep it one breathless sentence -- a full stop before the
# final clause would let the reader off the hook too early.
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

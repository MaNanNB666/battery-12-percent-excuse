"""At 12%, the phone resigns and cites the night shift."""

import os

LINE = "12% left: I clocked out at your 2:13 AM doomscroll — the flashlight was overtime."


def main() -> None:
    print(LINE, flush=True)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass  # the printed line is the entry either way


if __name__ == "__main__":
    main()

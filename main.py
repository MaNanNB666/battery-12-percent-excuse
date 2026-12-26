"""Battery excuse entry: print it, then mirror to /output."""
import os

TEXT = "12% left: I clocked out at your 2:13 AM doomscroll — the flashlight was overtime."


def main() -> None:
    print(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()

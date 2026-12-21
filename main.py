"""Funniest excuse for hitting snooze: writes it to /output/entry.txt."""
from pathlib import Path

LINE = "Five more minutes, please — I'm not ignoring you, I'm granting us both a stay of execution, one snooze at a time."


def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path.cwd() / "output"
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

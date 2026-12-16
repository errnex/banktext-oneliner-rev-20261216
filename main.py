"""Write the 119-character 2 A.M. bank text to /output/entry.txt."""

from pathlib import Path

LINE = "It's me, your $9.17: after the $204 espresso machine at 2:07 a.m., I can cover exactly one oat latte and a life lesson."


def main():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

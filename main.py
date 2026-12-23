"""Write one guilty alarm-clock excuse to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Sorry — I hit snooze on myself, dreamed I was a sundial with zero "
    "responsibilities, and woke at 9:40 blaming the sun for running late."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

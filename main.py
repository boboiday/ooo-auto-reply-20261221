"""Write one out-of-office auto-reply line to /output/entry.txt."""

from pathlib import Path

LINE = (
    "I'm at my in-laws' until Jan 6 and won't be checking email. "
    "My father-in-law set the Wi-Fi password: GetARealJob."
)
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()

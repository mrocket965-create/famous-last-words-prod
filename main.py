"""Write the Famous Last Words entry line."""

from pathlib import Path

ENTRY_LINE = "Good news: every test passed. Bad news: I ran them in production, and production failed."


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

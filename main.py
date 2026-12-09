from pathlib import Path

line = "Good news: the tests pass. Bad news: I ran them in production, and production failed."
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line, encoding="utf-8")

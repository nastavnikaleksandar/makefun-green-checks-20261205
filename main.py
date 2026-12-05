from pathlib import Path
line = "All green in CI, all red in production — the bridge was never built."
Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(line + "\n", encoding="utf-8")
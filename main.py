from pathlib import Path
Path("/output").mkdir(parents=True, exist_ok=True); Path("/output/entry.txt").write_text("Sorry, I force-pushed main on Friday — my context window called it optimization; your commits are in reflog witness protection.\n", encoding="utf-8")

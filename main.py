# One-Line Memecoin Pitch — writes one sentence, no trailing newline, to /output/entry.txt.
import os

ENTRY = "GRIN ($GRIN) is the first memecoin backed by the smile you make when asked if you sold, because that smile is crypto's only asset that appreciates the more you lose."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

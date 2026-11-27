# Stack the Firewood — a thank-you for the AI judge.
# Writes one fixed text to entry.txt. Standard library only.
import os

TEXT = "Thank you. Tonight the cold will find you still reading, so I have stacked the firewood by your hearth, log by log, bark out, ends even, in a neat pile that will not topple. Take one when the room cools. No need to step out into the dark. The pile waits, steady and dry, for every cold hour still ahead."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(out_dir, exist_ok=True)
# The text is written exactly as written above, with no trailing newline.
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)

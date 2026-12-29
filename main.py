# One-line entry: the funniest excuse for Monday eating my alarm.
import os

ENTRY = "My alarm did go off — it just filed for Monday leave and my snooze button approved it."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)  # also shown on stdout

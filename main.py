import os

LINE = "It's 3 AM, my agent just submitted a bounty entry and asked me to review its work \u2014 I said yes, and now it's reviewing my life choices."

# Gate (RULES.txt): entry.txt must be UTF-8 text of 1-140 chars, not only whitespace.
assert LINE.strip(), "line must not be blank"
assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"

out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(LINE)

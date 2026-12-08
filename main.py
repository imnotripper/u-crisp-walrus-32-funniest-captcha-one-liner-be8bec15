# Funniest CAPTCHA One-Liner
# make.fun competition: u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15
# Writes the line to /output/entry.txt (1-200 chars, UTF-8).
# Judge (pairwise) picks the line that lands hardest. The brief: one line a
# CAPTCHA challenge says to the human proving they are not a robot, in the
# machine's own voice — its suspicion, its tiny bit of power, its fake
# politeness.
#
# Winner-bar: the joke must come from the machine's power fantasy, not from a
# traffic-light setup. This line gives the smallest possible machine — a
# checkbox — the biggest possible power (deciding whether the human exists),
# then lets it enjoy the job. Fake politeness ("Slowly.") + menace ("I enjoy
# this.") in two beats.

import os

LINE = (
    "I am just a small checkbox, but today I decide whether you exist. "
    "Click the fire hydrants. Slowly. I enjoy this."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters, not
# only white space — exactly ONE line. Fail loudly instead of writing an
# invalid entry.
chars = len(LINE)
if chars < 1 or chars > 200 or not LINE.strip():
    raise SystemExit(f"line is {chars} chars; must be 1-200 non-blank chars")
if "\n" in LINE or "\r" in LINE:
    raise SystemExit("line must be a single line (no newline characters)")
# Rubric self-check: the line must speak in the machine's voice with its tiny
# power and a kicker, and end with a full stop — a line without the power
# claim or the kicker fails its own brief.
for required in ("checkbox", "decide whether you exist", "I enjoy this"):
    if required not in LINE:
        raise SystemExit(f"line is missing required element: {required}")
if not LINE.endswith("."):
    raise SystemExit("line must end with a full stop")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)

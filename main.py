import os

# The router is not sorry. Twelve open tabs started screaming at
# once, and somebody had to be dropped so the rest could pretend
# the house had bandwidth.
LINE = "Sorry, your call was dropped when twelve screaming tabs outvoted you and elected the router president."

# Normalise whitespace so a future edit cannot sneak a double
# space or a line break into the submitted line.
LINE = " ".join(LINE.split())

# The brief caps the excuse at 160 characters; fail loudly here
# rather than ship a line the gate would refuse.
assert LINE, "entry must not be empty"
assert "\n" not in LINE, "one line only"
assert len(LINE) <= 160, len(LINE)

assert LINE.endswith("."), "excuse ends with a full stop"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE.rstrip() + "\n")

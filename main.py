"""Write the fridge light's 3 a.m. one-liner to /output/entry.txt."""

import os

LINE = (
    "3 a.m. and I watched you eat Dad's last cold rendang, whisper "
    "'just leveling it,' and rehearse blaming the cat at breakfast "
    "\u2014 I'm the light, you're the liar."
)

assert 1 <= len(LINE) <= 160, len(LINE)
assert "\n" not in LINE and LINE == LINE.strip() and LINE.isprintable()
assert "3 a.m." in LINE  # spoken by the fridge light at 3 a.m.
assert "Dad's last cold rendang" in LINE  # the specific leftover
assert "just leveling it" in LINE  # the excuse mumbled mid-bite
assert "blaming the cat at breakfast" in LINE  # who gets blamed
assert LINE.endswith("I'm the light, you're the liar.")  # last-clause turn
assert LINE.count("rendang") == 1 and "cat" in LINE.split("breakfast")[0]

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

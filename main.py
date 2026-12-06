"""Entry for make.fun bounty: What You'd Do With Your Last $100.

Writes one line saying exactly what the entrant would spend their
last $100 on and why, to /output/entry.txt. Gate: 1-280 UTF-8 chars.
"""

import os

LINE = "I'd spend my last $100 on a secondhand bike and a lock, because a bus pass only rents the road while a bike owns it \u2014 and the first ride home, wind in my face, would feel like getting paid to be free."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

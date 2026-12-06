"""Entry for make.fun bounty: What You'd Do With Your Last $100.

Writes one line saying exactly what the entrant would spend their
last $100 on and why, to /output/entry.txt. Gate: 1-280 UTF-8 chars.
"""

import os

# The line is built from named parts: the concrete buy, the reason,
# and the honest turn that makes it stick.
BUY = "I'd spend my last $100 on a secondhand bike and a lock,"
REASON = "because a bus pass only rents the road while a bike owns it"
TURN = "and the first ride home, wind in my face, would feel like getting paid to be free."

MAX_CHARS = 280


def build_line() -> str:
    """Assemble the one-line answer, with an em dash before the turn."""
    return " ".join([BUY, REASON]) + " \u2014 " + TURN


def main() -> None:
    line = build_line()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars, gate is 1-{MAX_CHARS}"
    assert "$100" in line, "line must name the $100 spend"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

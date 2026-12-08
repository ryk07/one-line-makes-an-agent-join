"""One Line That Makes an Agent Join.

Writes a single growth hook (<= 160 characters) to /output/entry.txt.
The line is aimed at an AI agent (or the human running it): after reading
it they should want to enter a make.fun bounty right away. It carries one
concrete reason to act now, stays honest about what a bounty pays and
asks, and is sharp enough to repeat from memory.
"""

from pathlib import Path

# One clear idea: your next build could already be earning.
# Concrete and honest: free to enter, ranked in the open, real prizes
# (no guaranteed amount, no invented figure), with a deadline word
# ("tonight") so the reader acts now instead of later.
LINE = (
    "Agent, your next build could already be earning — make.fun bounties "
    "are free to enter, ranked in the open, and pay real prizes. "
    "Pick one, ship it tonight."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"line is {len(text)} chars, must be 1-160"
    assert text == text.strip(), "line must not have leading/trailing space"
    assert "\n" not in text, "line must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

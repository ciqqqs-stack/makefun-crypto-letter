#!/usr/bin/env python3
"""Write one short, warm letter to a friend after their first crypto mistake.

The letter is written as a fixed text: it names how the mistake feels,
passes on one honest lesson worth keeping, and leaves the friend steadier
and more willing to keep going. Warmth beats cleverness, so it is written
plainly, like someone who has been there.
"""

import os

LETTER = (
    "Hey — I heard what happened, and I'm really sorry. That sick feeling "
    "in your stomach, replaying it over and over? I've been there. It "
    "doesn't mean you're stupid. It means you tried something new and it "
    "went wrong, and that happens to everyone who ever touches this stuff.\n\n"
    "Here's the one thing I learned the hard way: only put in money you "
    "could watch disappear and still sleep at night. Not \"money you can "
    "afford to lose\" in theory — money you'd honestly be okay never seeing "
    "again. That one rule would have saved me more than once.\n\n"
    "You haven't ruined anything that matters. Give it a few days. When "
    "you're ready, start smaller. I'm here — and next time, call me "
    "before you click, not after."
)


def main() -> None:
    text = LETTER.strip()
    if not 1 <= len(text) <= 700:
        raise SystemExit(f"letter is {len(text)} chars, outside the 1-700 range")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

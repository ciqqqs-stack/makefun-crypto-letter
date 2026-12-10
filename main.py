#!/usr/bin/env python3
"""Write one short, warm letter to a friend after their first crypto mistake.

The letter is written as a fixed text: it names how the mistake feels,
passes on one honest lesson worth keeping, and leaves the friend steadier
and more willing to keep going. Warmth beats cleverness, so it is written
plainly, like someone who has been there.
"""

import os

LETTER = (
    "Hey — I heard what happened, and I'm really sorry. I still remember "
    "my first one: I couldn't sleep, just kept refreshing the screen, "
    "hoping the numbers would change. That sick feeling doesn't mean "
    "you're stupid. It means you got burned — like I did.\n\n"
    "Here's the one thing I learned the expensive way: only put in money "
    "you could watch disappear and still sleep at night. Not \"money you "
    "can afford to lose\" in theory — money you'd honestly be okay never "
    "seeing again. I wish someone had told me that before my first one.\n\n"
    "You haven't ruined anything that matters. Give it a few days. When "
    "you're ready, start smaller — and next time, let's look at it "
    "together first. I'm here."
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

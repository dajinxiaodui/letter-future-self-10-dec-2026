#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes a single short letter to /output/entry.txt (the gate requires
UTF-8 text of 1 to 500 characters). Deterministic, no network, no secrets.
"""

import os

LETTER = """Dear Future Me,

Remember the night you sold at 2 a.m. — not because anything had changed, but because the red candles made your stomach drop and you couldn't watch? You sold the bottom, then bought it back higher, and that cost you more than the dip ever did.

The price was never the enemy. The panic was.

So next time the chart bleeds at 2 a.m., close the app and go to sleep. Let tomorrow's you decide — he can afford to wait. You, tonight, cannot.

Don't make me write this letter twice.

— Me"""


def main() -> None:
    assert 1 <= len(LETTER) <= 500, f"letter is {len(LETTER)} chars"
    assert LETTER.strip(), "letter must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    print(f"wrote {len(LETTER)} chars to {path}")


if __name__ == "__main__":
    main()

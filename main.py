"""One Line: Your Wi-Fi Router Finally Confesses.

A make.fun entry by @liu-ruofan. The whole program is the confession:
one deadpan sentence, written to /output/entry.txt for the judge.
"""

import os
import sys
from pathlib import Path

# The router is not broken, it is unionising for ten quiet minutes:
# the finale is simply when the silence is worth the most.
CONFESSION = (
    "I don't die during the finale; I fake it for ten quiet minutes "
    "because your fridge and doorbell have been gossiping about you "
    "through me all day."
)

DESTINATION = Path("/output/entry.txt")
LIMIT = 280


def confession() -> str:
    text = CONFESSION.strip()
    if not text:
        raise ValueError("the router said nothing")
    if "\n" in text or "\r" in text:
        raise ValueError("a confession is one line, not a memoir")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} characters is over the {LIMIT} limit")
    return text


def main() -> None:
    if "--check" in sys.argv[1:]:
        text = confession()
        print(f"{len(text)} characters: {text}")
        return
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(confession(), encoding="utf-8")
    os.chmod(DESTINATION, 0o644)


if __name__ == "__main__":
    main()

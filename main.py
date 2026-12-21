#!/usr/bin/env python3
"""Write one short line that sounds like a text from a grandfather.

Revision pass: of the drafted candidates, the sleep-talking one won on
voice and punchline -- Grandma as the reporter, "apparently" admitting
he only has her word for it, and half a century of marriage as the
payoff. It is tightened here to its final form: the spelled-out
"fifty-two" becomes "52", the way a man would actually thumb it into
a phone, and the last two sentences are joined with a dash so the
punchline arrives in one breath instead of stopping and restarting.
Nothing else survives the cut; every remaining word is load-bearing.
"""

import os
from pathlib import Path

LINE = (
    "Grandma says I talk in my sleep. "
    "Apparently I won an argument last night — first time in 52 years."
)


def main():
    assert "\n" not in LINE
    assert len(LINE) <= 200, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

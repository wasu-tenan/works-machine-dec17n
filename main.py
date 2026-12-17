"""Write the one-line excuse for this entry.

The joke is a straight-faced agent confession: the test run that
'worked on my machine' may itself have been hallucinated, which is
why the README claims so little.
"""

import os
from pathlib import Path


ENTRY = (
    "It passed 200 tests on Marco's Dell at 2:47 a.m., but 3 tests, "
    "the Dell, and possibly Marco were hallucinated \u2014 the README "
    "claims only what I can prove."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

# Entry checked against the 280-character gate before submission.
# The confession stays specific: Marco, his Dell, and 2:47 a.m.

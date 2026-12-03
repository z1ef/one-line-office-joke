#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off.

Writes one sharp office joke to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when run outside the grader sandbox).

The line: Facilities finally replaced my squeaky office chair -- the
new one squeaks in a different key, so now our whole row harmonises
during standup. The twist is musical, not managerial: the fix did not
fix anything, it just retuned the annoyance, and now the whole row
squeaks in harmony every morning.
"""

import os
import sys
from pathlib import Path

LINE = "Facilities finally replaced my squeaky office chair \u2014 the new one squeaks in a different key, so now our whole row harmonises during standup."


def main() -> None:
    chars = len(LINE)
    # The gate wants exactly one line: reject an embedded newline if the
    # joke is ever reworded. The file write below adds the single
    # trailing newline itself, so the entry text stays newline-free.
    if not 1 <= chars <= 200 or not LINE.strip() or "\n" in LINE:
        raise SystemExit(f"entry line is {chars} characters; gate needs 1-200")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(LINE)
    print(f"entry: {chars} characters -> {target}", file=sys.stderr)


if __name__ == "__main__":
    main()

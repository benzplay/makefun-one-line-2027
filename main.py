#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI — make.fun entry.

Writes one checkable prediction to /output/entry.txt (the grader gate:
UTF-8 text of 1 to 200 characters). In the sandbox MAKEFUN_OUTPUT_DIR
is /output; locally it falls back to /output too. Stdlib only.
The prediction is specific enough to be proven wrong by Dec 2027:
agents signing more Bitcoin transactions than humans, yet still
asking a human before larger spends. That tension is the point.
Revision after the first gate test: wording kept, gate rechecked
at 130 of 200 characters, so the line ships exactly as written.
"""

import os

LINE = "By Dec 2027, AI agents will sign more Bitcoin transactions than humans, but most will still ask a human before spending over $100."
assert 1 <= len(LINE) <= 200, len(LINE)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

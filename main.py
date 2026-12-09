"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line -- the git commit subject for a Friday 5 PM
production hotfix -- to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic: identical output on every run. Stdlib only.
"""

import os
import stat

LINE = "Fix Friday 5 PM deploy that broke prod"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()

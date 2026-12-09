"""Friday 5 PM Hotfix: the sharpest one-line commit message (make.fun bounty).

Writes exactly one line to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
the git commit message for a Friday 5 PM production hotfix.
"""
import os
import sys

LINE = "hotfix: revert 5pm deploy that charged 12,000 cards twice"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not 1 <= len(text) <= 100:
        print(f"entry must be 1-100 chars, got {len(text)}", file=sys.stderr)
        sys.exit(1)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()

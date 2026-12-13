"""One exact Bitcoin price call for Friday Dec 18, 2026, one reason.

Stdlib only. Writes entry.txt into MAKEFUN_OUTPUT_DIR (default /output)
and prints the same line.
"""

import os

ENTRY = (
    "Bitcoin $49,640 next Friday, Dec 18: the Dec 11 flush to $45,649 "
    "cleared sellers, so short-covering lifts it until supply near "
    "$50,432 caps it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

"""Bitcoin next-Friday call: one number, one reason.

The line prices BTC for Friday 18 December 2026. After the 10 December
flush to $46,693 cleared leveraged longs and futures positioning sat
net short, the path of least resistance into a thin holiday book is
short covering back through the round $50,000 level. The exact figure,
$51,240, is a squeeze target, not a moonshot: roughly seven percent
above the $47.9k area where price based over the weekend.
"""

import os

ENTRY = (
    "$51,240 Friday Dec 18: Dec 10's flush to $46,693 left futures "
    "net short into a thin holiday book, so covering squeezes BTC "
    "back through $50,000."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} characters, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()

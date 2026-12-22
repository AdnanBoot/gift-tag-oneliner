"""The Strangest Gift Tag Under the Christmas Tree.

Writes one funny, original fictional Christmas gift tag
(120 characters or fewer) to /output/entry.txt and prints it.
Python 3.13 stdlib only. No input, no network, deterministic.
"""

import os

TAG = "To: whoever opens this. From: Santa. Wrong present. Yours is under the neighbor's tree. Merry Christmas!"


def main():
    tag = TAG.strip()
    assert 1 <= len(tag) <= 120, f"tag must be 1-120 chars, got {len(tag)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(tag)
    print(tag)


if __name__ == "__main__":
    main()

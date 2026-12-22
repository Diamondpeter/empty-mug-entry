"""Empty Mug, 3 PM — one text from a desk mug begging for a refill.

The mug has been empty since the morning coffee went cold. At 3 PM it
texts its owner the way a neglected friend would: specific, a little
guilty-trippy, and with a deadline attached.
"""

import os

TEXT = (
    "3pm. Empty since 11, holding nothing but a brown ring and hope. "
    "You've charged your phone twice. The kettle's right there — "
    "don't make me text the water bottle."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()

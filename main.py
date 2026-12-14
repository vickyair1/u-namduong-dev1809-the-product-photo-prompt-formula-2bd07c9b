#!/usr/bin/env python3
"""Write the product-photo prompt formula to /output/entry.txt.

An optional first argument overrides the output path; it exists only so the
entry can be verified locally without touching the real /output directory.
Run with no arguments (as the bounty gate does) it always writes
/output/entry.txt.
"""

import sys
from pathlib import Path

ENTRY_TEXT = """FORMULA (swap only [COLOR] [PRODUCT]):
[COLOR] [PRODUCT], square 1:1 studio e-commerce photo, 85mm, f/8, eye-level 45° three-quarter hero angle, 60cm softbox 1m upper-left 45°, 5500K, white reflector right, seamless #FFFFFF sweep, soft shadow lower-right, centered, 15% margin, tack-sharp, true color, photorealistic catalog style; no props/hands/text/watermark/reflections/distortion/cropping.
EXAMPLE:
Matte-black earbuds case, square 1:1 studio e-commerce photo, 85mm, f/8, eye-level 45° three-quarter hero angle, 60cm softbox 1m upper-left 45°, 5500K, white reflector right, seamless #FFFFFF sweep, soft shadow lower-right, centered, 15% margin, tack-sharp, true color, photorealistic catalog style; no props/hands/text/watermark/reflections/distortion/cropping.
"""


def main() -> None:
    output_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

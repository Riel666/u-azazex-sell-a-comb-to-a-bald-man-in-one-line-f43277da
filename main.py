#!/usr/bin/env python3
"""one-line pitch selling a flashlight to a lighthouse keeper: written to /output/entry.txt.
Standard library only, no network, deterministic: the same bytes are
written on every run.
"""

import os

LINE = "Lighthouse keepers: genuine brass pocket flashlight, $24.99, for nights when the 2,000,000-candlepower beacon just isn't bright enough."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

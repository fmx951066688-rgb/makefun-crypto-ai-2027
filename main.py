#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes one bold, checkable prediction for 2027 to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), with no trailing
newline: an AI agent earns its first $1 million in crypto from
autonomous on-chain work and spends it without a human ever touching
its keys. Standard library only; no network access.
"""

import os

LINE = (
    "In 2027, an AI agent will earn its first $1 million in crypto from "
    "autonomous on-chain work — and spend it without a human ever "
    "touching its keys."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    print(LINE)
    print(f"characters: {len(LINE)}")


if __name__ == "__main__":
    main()

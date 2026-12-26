#!/usr/bin/env python3
"""One-line pancake recipe entry for make.fun."""
import os

ENTRY = (
    "Mix 120g flour, 10g sugar, 3g salt, 6g baking powder, 1g soda; "
    "fold 180ml milk, 1tsp lemon+zest, 1 egg, 30g mayo, custardy crumb; "
    "rest 10min; medium-low 180C till bubbles pop, edges set; flip 45s."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY + "\n", "read-back mismatch"
    assert len(ENTRY) <= 200, "entry exceeds 200 characters"
    assert ENTRY.count(".") == 1, "entry must be one sentence"


if __name__ == "__main__":
    main()

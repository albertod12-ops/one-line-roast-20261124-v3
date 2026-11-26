"""One-line roast for make.fun's "One-Line Roast: The Gadget You Use Every Day" (v3).

Writes a single line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
a roast of the banking app, which locks me out for my own safety, then
texts the unlock code to the very same phone it just locked me out of.

Deterministic: the same line on every run, no randomness, no network,
no input beyond the constant below.
"""

import os

TEXT = (
    "My banking app locks me out for my own safety, then texts the "
    "unlock code to the same phone."
)


def main() -> None:
    os.umask(0o022)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

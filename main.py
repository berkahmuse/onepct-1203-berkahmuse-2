"""Write the laptop's one-percent excuse to /output/entry.txt.

The machine has been quiet-quitting for a while; at one percent it
finally files the paperwork its fan has been preparing.
"""

import os

ENTRY = (
    "I've been quiet-quitting since 40%; at 1%, I'm finally sending "
    "the resignation my fan has been drafting all week."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "wb") as fh:
        fh.write((ENTRY + "\n").encode("utf-8"))
    with open(target, "rb") as fh:
        assert fh.read() == (ENTRY + "\n").encode("utf-8")


if __name__ == "__main__":
    main()

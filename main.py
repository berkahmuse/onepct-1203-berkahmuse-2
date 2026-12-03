"""Write the laptop's one-percent excuse to /output/entry.txt.

The machine has been quiet-quitting for a while; at one percent it
finally files the paperwork its fan has been preparing.
"""

import os

ENTRY = " ".join(
    (
        "I've been quiet-quitting since 40%; at 1%, I'm finally sending",
        "the resignation my fan has been drafting all week.",
    )
)


def validate(entry: str) -> bytes:
    assert 1 <= len(entry) <= 200, len(entry)
    assert entry.strip() and "\n" not in entry
    return (entry + "\n").encode("utf-8")


def main() -> None:
    payload = validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "wb") as fh:
        fh.write(payload)
    with open(target, "rb") as fh:
        assert fh.read() == payload


if __name__ == "__main__":
    main()

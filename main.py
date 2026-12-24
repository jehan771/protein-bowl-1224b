"""Write the protein-bowl entry text to MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

ENTRY = (
    "90-sec PB cheesecake bowl: stir 1 cup Greek yogurt, 2 Tbsp peanut "
    "butter, honey, vanilla; top banana, granola, chocolate chips, salt. "
    "Cold, creamy, crunchy-35g protein, no cooking."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} out of range"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

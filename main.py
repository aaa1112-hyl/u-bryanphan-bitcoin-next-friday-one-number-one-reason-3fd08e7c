"""Write the single-line Bitcoin price call to /output/entry.txt.

Stdlib-only and network-free: validates the entry's length and
single-line shape, then writes it verbatim with no trailing newline.
"""

from pathlib import Path

ENTRY = (
    "Bitcoin will trade at $44,650 on Friday, December 18, 2026, because "
    "long liquidations flushed leverage and left thin bids under continued selling."
)


def main() -> None:
    # Guard the competition's length contract before touching disk:
    # the entry must be a single line of 1-160 characters.
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()

"""Write the single-line Bitcoin price call to /output/entry.txt."""

import os

ENTRY = (
    "Bitcoin will trade at $44,650 on Friday, December 18, 2026, because "
    "long liquidations flushed leverage and left thin bids under continued selling."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

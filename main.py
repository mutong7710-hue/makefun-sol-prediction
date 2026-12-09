"""Writes this entry's text to /output/entry.txt."""

import os

TEXT = 'SOL lowest next 24h: $118.40 - weekend liquidity is thin, one liquidation cascade wicks 6% below spot before buyers step in.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

# Entry text is fixed at build time; the program only writes it out.

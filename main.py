"""Write the single-line recipe entry deterministically."""

import os

ENTRY = (
    "Pat scallops bone-dry, sear untouched 90 seconds until deep-gold; "
    "flip and baste 30 seconds in foaming salted lemon butter "
    "for a sweet, bistro-glossy center."
)


def main():
    assert len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

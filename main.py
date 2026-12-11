"""Write the single-line carbonara recipe entry deterministically.

Three cheap ingredients (spaghetti, egg yolks, pecorino) and one trick:
toss off the heat with splashes of pasta water so the sauce emulsifies
into a silk coating instead of scrambling.
"""

import os

ENTRY = (
    "Off heat, toss 200g steaming spaghetti with 3 egg yolks and 50g "
    "pecorino, splashing in pasta water until it coats like silk"
    "—true carbonara, no cream."
)


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

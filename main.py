"""Write the winning one-line recipe to /output/entry.txt.

Three cheap ingredients (cremini mushrooms, salted butter, thyme) and one
precise trick: a dry, untouched sear for deep browning, finished with a
short foaming-butter baste. Chosen by the twelve-candidate duel in
DUEL.md on appetite, specificity and cookability.
"""

import os

LINE = (
    "Sear sliced cremini mushrooms dry, untouched, 4 minutes until "
    "mahogany; baste 30 seconds in foaming salted butter and thyme "
    "for a glossy steakhouse finish."
)


def main() -> None:
    # Gate: one line of 1..160 characters, nothing but the line itself.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE == LINE.strip()
    os.makedirs("/output", exist_ok=True)
    # Write explicit UTF-8 bytes so every run is byte-identical,
    # whatever the locale or interpreter flags.
    with open("/output/entry.txt", "wb") as f:
        f.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()

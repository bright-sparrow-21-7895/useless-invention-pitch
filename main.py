"""Write a one-line pitch for a useless invention to /output/entry.txt.

The pitch sells the Umbrella Indoors, an umbrella that opens itself
inside the house, keeping its owner dry from rain that is not falling.
It is spoken to a pitch-show investor, straight-faced and confident,
and lands its joke on the ceiling learning what weather feels like.
"""

import os

PITCH = (
    "Investors, meet the Umbrella Indoors: it opens itself inside your "
    "home, keeping you perfectly dry from rain that isn\u2019t falling "
    "\u2014 and your ceiling finally learns what weather feels like."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()

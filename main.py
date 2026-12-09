#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — entry #513.

Writes one line of comedy about Wi-Fi passwords to /output/entry.txt.
"""

import os

JOKE = (
    "The Wi-Fi password lives on a sticky note under the router \u2014 "
    "our network security depends on burglars never looking down."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()

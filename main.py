"""The Dinner Table Argument Line — make.fun entry.

Writes one sharp, funny sentence arguing an unpopular food opinion:
ketchup on an expensive steak, defended as a rescue mission.
"""

import os

LINE = (
    "Ketchup on a $60 steak isn't a crime, it's a 4-minute rescue mission "
    "for meat that took the chef 3 hours to ruin."
)

# The line is one sentence, 113 characters — inside the 180-character cap —
# and reads like something a guest would blurt out mid-meal.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

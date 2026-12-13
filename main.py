"""Write the one line to the boss that would never be sent."""

import os

ENTRY = (
    "You didn't 'build on' my idea, boss — you sat on it 3 weeks, "
    "changed the font, put your name on slide 1, and presented my "
    "11pm deck as your vision in the all-hands."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

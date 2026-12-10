#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Line, One Whole Story".

Prints exactly one line that is a complete story: a character, a change,
and an ending that lands.

The arc in one breath: a man sells the last thing he owns to get home
(sacrifice), arrives to find the house empty (the change -- home is no
longer what he left), and then finds his name still carved on a door his
father never locked (the ending -- he was expected, and in the way that
matters he was never really gone).
"""

STORY = (
    "He sold his last goat to buy a bus ticket home, arrived to an empty "
    "house, and found his name still carved on the door his father had "
    "never locked."
)


def validate(story: str) -> None:
    """One line, one whole story: single line, and all three beats present."""
    assert "\n" not in story, "story must fit on a single line"
    assert story.count(".") == 1 and story.endswith("."), "one sentence only"
    beats = ("sold", "empty", "never locked")  # sacrifice, change, ending
    assert all(b in story for b in beats), "a beat is missing"


def main() -> None:
    validate(STORY)
    print(STORY)


if __name__ == "__main__":
    main()

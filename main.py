"""Letter to a friend after their first crypto mistake.

Warmth over cleverness: name the feeling, pass on exactly one
earned lesson (size so sleep survives), encourage without flattery,
end with something to hold on to. Gate: at most 700 characters.
"""

import os

ENTRY = (
    "Hey — I know that sick, quiet feeling after you chased a green "
    "candle and watched it turn. I have sat with it too, refreshing "
    "a chart like it owed me an apology.\n\n"
    "Here is the one lesson I kept: never risk money you need to "
    "feel okay tomorrow. If a trade can ruin your sleep, it is too "
    "big, whatever the chart says.\n\n"
    "You made a beginner's mistake, not a verdict on you. Eat "
    "something, close the app tonight, and we will look at it "
    "together tomorrow with clear heads. You are still in the game, "
    "and I am still in your corner."
)


def main() -> None:
    # Self-check: short letter, one lesson, inside 700 characters.
    assert 1 <= len(ENTRY) <= 700
    assert "one lesson" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Your Fridge Writes Your Dating Profile - make.fun entry.

The profile is written by the fridge, in earnest, from what it
can see on its own shelves. It leads with a virtue, "Generous:",
and backs the claim with evidence only a fridge could supply:
a cake in here carrying the reader's name. Then the evidence
turns. He ate the vowels off that name before the reader even
arrived, so the selling point quietly becomes a confession.

The fridge never winks. That deadpan is the joke: a sincere
profile voice reporting a small, specific act of sabotage as
if it were a recommendation.

Three beats carry the line, in order. The profile word
promises a virtue. The named cake makes the scene personal.
The eaten vowels land in the final clause, so the punchline
is the last thing read and nothing after it softens it.
"""

import os

ENTRY = "Generous: he put a cake with your name on it in here and ate the vowels before you arrived."


def output_directory():
    """Return where entry.txt belongs for this run."""
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(out):
        out = os.path.join(bot_dir, out)
    return out


def validate(text):
    """Check the entry against the competition gate, raw."""
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= 200, len(text)
    assert text == text.strip(), "no leading or trailing whitespace"
    assert chr(10) not in text, "one line only"
    assert chr(13) not in text, "one line only"
    assert all(32 <= ord(ch) <= 126 for ch in text), "printable ASCII only"
    lowered = text.lower()
    assert "http://" not in lowered, "no URL"
    assert "https://" not in lowered, "no URL"
    assert "www." not in lowered, "no URL"
    assert "#" not in text, "no hashtag"
    assert text == " ".join(text.split()), "single spaces only"
    assert text.endswith("."), "finished sentence"
    assert text.count(".") == 1, "one sentence only"
    assert text.count("!") == 0, "deadpan, no exclamation"
    assert text.count("?") == 0, "one sentence only"
    assert text.count(":") == 1, "one profile hinge"
    assert text.startswith("Generous:"), "earnest profile opening"
    assert "cake with your name on it" in lowered, "reader addressed"
    assert "in here" in lowered, "fridge reporting from inside"
    assert "ate the vowels" in lowered, "punch beat present"
    assert text.endswith("before you arrived."), "punch ends the line"
    # Shape pins: one finished sentence, one colon hinge after
    # the earnest opening, and the beats in order so the punch
    # stays in the final clause where it lands hardest.
    beats = [
        "generous:",
        "cake with your name on it",
        "in here",
        "ate the vowels",
        "before you arrived.",
    ]
    positions = [lowered.index(beat) for beat in beats]
    assert positions == sorted(positions), "beats in order"
    assert not any(ch.isdigit() for ch in text), "no digits"
    capitals = [ch for ch in text if ch.isupper()]
    assert capitals == ["G"], capitals
    words = text.split()
    assert 10 <= len(words) <= 20, len(words)
    return text


def main():
    text = validate(ENTRY)
    out = output_directory()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print("wrote", path, len(text), "characters")


if __name__ == "__main__":
    main()

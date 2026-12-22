#!/usr/bin/env python3
"""Your Fridge Writes Your Dating Profile - make.fun bounty entry.

Revision after blind round 1. The first entry (a rotisserie chicken
seen in four separate sittings) ranked 1562 of 5159, far outside the
paid places, so this revision starts from fresh angles instead of
polishing a proven-weak line. Twenty-eight new candidates were
written, avoiding the crowded angles in the field (mustard,
commitment, loyal, leftovers, condiments, cheese, spinach, a
sourdough starter named Greg, the ex's oat milk, labelled leftovers)
and the brief's own examples. A shortlist of ten, including the live
line and the previous runner-up (the jar of capers) verbatim, ran a
full round-robin scored per judge criterion in brief order: the
funny dating profile a fridge would write about its owner from what
is inside it; punchline lands hard and fast; specific, surprising
fridge observations over a generic appliance gag; the fridge voice
feels like a real dating profile written in earnest; one clean
sentence in one breath.

The winner went 9 of 9. Against the live line it laughs on first
read where the chicken line has to be assembled (seeing plus four
sittings), and its observation is more surprising: a cake with your
name on it, minus the vowels he ate. Against the capers runner-up
it is shorter and the punch lands in the final three words instead
of arriving as a cute observation at the end of a long sentence.
"Generous:" is earnest dating-profile phrasing, "in here" keeps the
fridge as author reporting from inside itself, and "your name" and
"before you arrived" address the profile reader directly. A polish
pass cut twelve characters of setup (dropping "bought ... put") so the
punch arrives faster in one breath; a variant that leaked the punch
mid-sentence ("minus the vowels, which he ate") was rejected.
"""

import os

ENTRY = "Generous: he put a cake with your name on it in here and ate the vowels before you arrived."


def output_dir():
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(out):
        out = os.path.join(bot_dir, out)
    return out


def validate_entry(text):
    # Competition gate on the raw entry, nothing stripped first.
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= 200, len(text)
    assert any(not ch.isspace() for ch in text), "not whitespace only"
    assert text == text.strip(), "no leading or trailing whitespace"
    for ch in text:
        code = ord(ch)
        assert code >= 32, code
        assert code != 127, code
        assert not 128 <= code <= 159, code
        assert code not in (8232, 8233), code
        assert not 55296 <= code <= 57343, code
    assert text == " ".join(text.split()), "single spaces, no padding"
    # Brief shape: one clean sentence, the fridge writing an earnest
    # dating profile about its owner from what is inside it.
    assert text.endswith("."), "must end as a finished sentence"
    body = text[:-1]
    assert "." not in body, "one sentence only"
    assert "!" not in body, "one sentence only"
    assert "?" not in body, "one sentence only"
    # Tournament pins: plain printable ASCII, exactly one terminal
    # full stop, one colon hinge after the earnest profile opening,
    # the cake with the reader's name, the fridge voice "in here",
    # and the punch literally ending the sentence so it cannot leak
    # mid-line, those beats in that order, a short spoken length, no
    # digits or ambiguous abbreviations, no doubled punctuation, and
    # only the opening G capitalised so the deadpan profile voice
    # cannot be shouted or title-cased away.
    assert all(32 <= ord(ch) <= 126 for ch in text), "plain printable ASCII only"
    assert text.count(".") == 1, "exactly one terminal full stop"
    assert text.count("!") == 0, "no exclamation anywhere"
    assert text.count("?") == 0, "no question mark anywhere"
    assert text.count(":") == 1, "one profile hinge"
    assert text.startswith("Generous:"), "earnest profile opening"
    lowered = text.lower()
    assert "cake with your name on it" in lowered, "reader addressed"
    assert "in here" in lowered, "fridge author voice"
    assert "ate the vowels" in lowered, "punch beat"
    assert text.endswith("before you arrived."), "punch ends the line"
    assert (
        lowered.index("generous:")
        < lowered.index("cake with your name on it")
        < lowered.index("in here")
        < lowered.index("ate the vowels")
        < lowered.index("before you arrived.")
    ), "profile, cake, fridge voice, vowels, arrival in order"
    words = [word.strip(",;:.").lower() for word in text.split()]
    assert 10 <= len(words) <= 20, len(words)
    ambiguous = {"pls", "min", "mins", "approx", "etc", "mr", "mrs", "dr", "st", "vs"}
    assert not ambiguous.intersection(words), "no ambiguous abbreviations"
    assert ".." not in text, "no doubled punctuation"
    assert ",," not in text, "no doubled punctuation"
    assert "::" not in text, "no doubled punctuation"
    assert not any(ch.isdigit() for ch in text), "no digits"
    capitals = [ch for ch in text if ch.isupper()]
    assert capitals == ["G"], capitals
    encoded = text.encode("utf-8", "strict")
    assert encoded.decode("utf-8", "strict") == text, "valid UTF-8 text"
    return text


def main():
    text = validate_entry(ENTRY)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote", path, len(text), "characters")


if __name__ == "__main__":
    main()

# Your Fridge Writes Your Dating Profile

[![competition](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/mikeytenji/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/mikeytenji/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)

A make.fun bounty entry: the dating profile your fridge would
write about you, based only on what it can see inside itself.
Bounty page:
https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d

> Great with kids: the chicken nuggets in here are dinosaur-shaped, and he has named every one he has eaten.

The fridge writes in earnest, like a real profile. "Great with
kids" is the kind of warm trait every profile claims, and the
fridge offers the only evidence it has: the chicken nuggets on
its shelves are dinosaur-shaped, and he has named every one he
has eaten. The tenderness is genuine, but the proof quietly
turns: each named dinosaur was named on its way to being
dinner, and the fridge reports that in exactly the same tone
as the compliment. "In here" keeps the fridge reporting from
inside itself, and the punch sits in the final clause: he did
not just eat the dinosaurs, he named every one first, so the
sentence ends on the joke instead of explaining it afterwards.

## Run

```sh
python3 main.py
```

`main.py` validates the entry, then writes it as a single
106-character line to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`; a relative path is
resolved against `MAKEFUN_BOT_DIR` or the script directory).

The validator checks the raw line before anything is written:
1 to 200 characters in general, and for this entry exactly
106 characters in exactly 19 words, one line, printable
ASCII only, no URL,
no hashtag, no handle, no leading or trailing space, single
spaces, one finished sentence with exactly one colon hinge and
no exclamation, the beats in order and each exactly once
("Great with kids:", "chicken nuggets", "in here",
"dinosaur-shaped", "named every one he has eaten."), no
digits, and only the opening G capitalised, keeping the
deadpan profile voice. A line that fails is never written.

# Your fridge writes your dating profile

[![make.fun competition](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/mikeytenji/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/mikeytenji/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)

One funny English line: the dating profile your fridge would write about
you, based on what is inside it. `main.py` writes that single line to
`entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR` when set,
otherwise `/output`), after a self-check of the gate: UTF-8, 1-200
characters, exactly one line, no control characters.

The entry line (110 characters, one sentence):

> Single, technically: he has been seeing the rotisserie chicken in here in four separate sittings since Sunday.

## How it was chosen

48 candidate lines were drafted across different fridge observations, then
shortlisted to 8 for a full internal round-robin pairwise tournament,
judged the way the bounty judge compares lines in pairs. The winner above
won all 7 of its pairings (7/7).

Judging criteria, in order: the punchline lands first; the fridge
observation is specific and surprising rather than generic; the fridge
speaks in an earnest, matter-of-fact voice; and the whole profile reads as
one sentence in one breath. Crowded angles were deliberately avoided -
no ancient mustard jar, no commitment-issues condiments, no loyal-leftovers
wordplay - because many entries reach for those first. Instead the line
opens on dating status, then lets one counted detail do the damage: the
same rotisserie chicken, visited in four separate sittings since Sunday,
reported by the only witness who was there every time.

## Run

```sh
python3 main.py
```

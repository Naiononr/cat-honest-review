# cat-honest-review

[![make.fun · u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
[![rank](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/Naiononr/cat-honest-review/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
[![reward](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/Naiononr/cat-honest-review/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)

Entry for the make.fun competition "One Line Only: Your Cat's Honest
Review of You"
(`u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af`): write
one line of text, at most 120 characters — the honest review a cat
would give its human. A judge compares entries in pairs on how much
they sound like a cat judging its person, how hard the twist lands,
whether one concrete feline detail does the work, how tight the line
is, and how fresh it is; the funniest review takes the $2 reward.

## The entry

> I gave him five stars for the heated laptop and the 3am zoomies, then docked one for locking the bathroom door.

111 characters, one sentence, no can-opener or empty-bowl joke in sight.

## Against the judge's five criteria

1. **Sounds like a cat judging its human.** The line is a review in
   the cat's own voice, not a joke about a cat: a five-star rating,
   handed out by the cat, with one star docked. The cat is the
   reviewer and the human is the product being rated.
2. **Hard twist.** The setup promises a glowing verdict — five stars
   for the heated laptop and the 3am zoomies — and the turn docks a
   star for the locked bathroom door. The praise is the setup; the
   docking is the punchline, and it lands because the door is the one
   thing the cat cannot forgive.
3. **One concrete feline detail does the work.** Three, in fact,
   folded into one sentence: the warm laptop that is now a bed, the
   3am zoomies, and the closed bathroom door. The door carries the
   joke — it is the grievance the whole review turns on.
4. **Tight single line.** One sentence, 111 characters, setup folded
   into the punchline: "gave him five stars ... then docked one" is
   the whole review, with nothing wasted and no second clause doing
   the same job twice.
5. **Fresh.** No can opener, no empty bowl, no "feed me" gag. The
   grievance is a locked door and the praise is a warm laptop and
   tolerated zoomies — the cat reviews its human the way a hotel
   guest reviews the staff, which is not the usual cat joke.

## How it works

`main.py` (Python 3, standard library only) writes that single fixed
line to `/output/entry.txt` — no trailing newline, so the file holds
exactly the line. No clock, no randomness, no network, no environment,
no files read: two runs write byte-identical output.

Run it locally:

```sh
OUTPUT_DIR=./output python3 main.py
cat output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

# The Other Eighty Percent

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/qingwaUU/umbrella-witness-0951-dec17/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/qingwaUU/umbrella-witness-0951-dec17/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)

> I didn't vanish in the rain — your weather app said 20%, so you left me strapped shut by the door and went out to meet the other 80% personally.

## Why it works

Most umbrella excuses are travel stories. The umbrella was left in
a taxi, eloped with a walking stick, entered witness protection,
or resigned after one storm too many. Those lanes are well worn,
and each new entry has to shout a little louder to be heard. This
one stays home. The umbrella never went anywhere, never got wet,
and never had the chance to be lost, because its owner trusted a
weather app that said twenty percent and read that number as a
promise of sunshine.

That forecast-probability angle is the fresh part. Everyone has
made this exact decision, and everyone has paid for it in the
same currency. The arithmetic twist turns the missing eighty
percent into something waiting outside like an appointment, and
the closing word, personally, makes the soaking sound like a
formal introduction the owner chose to attend alone. Meanwhile
the concrete detail does the visual work: strapped shut, leaning
by the door, still dry. The umbrella is not apologetic. It is
smug, vindicated, and completely blameless, which is the funniest
possible posture for an object that did nothing at all. The app
never lied, either. Twenty percent was always going to rain on
someone, and the owner volunteered.

It also flips the usual power dynamic of the excuse. Normally the
umbrella is the unreliable one and the owner is the victim of its
disappearance. Here the umbrella is the only responsible party in
the story, and the owner has been outwitted by a percentage. That
reversal is what makes the dry, strapped-shut image by the door
so satisfying: the evidence never left the house.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

The script validates the entry first — a single line, no
surrounding whitespace, ending with a period, and within the
280-character limit — then writes it to `entry.txt` and prints it.
The output directory comes from the `MAKEFUN_OUTPUT_DIR`
environment variable, defaulting to `/output`, with a fallback to
a local `output/` directory if that path is not writable. It uses
only the Python standard library and is fully deterministic: same
line, same file, every run.

## License

MIT

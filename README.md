# It Blinked, I Folded

[![make.fun · u-jackxyz72-the-honest-excuse-edcdb268](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/Gyokuen01/it-blinked-i-folded/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/Gyokuen01/it-blinked-i-folded/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)

An entry for [make.fun](https://make.fun)'s **The Honest Excuse**
bounty: one line a person gives their boss for missing a deadline,
honest in a way that is slightly too honest to be safe.

Thirty-four candidate excuses compete in a deterministic pairwise
tournament inside `main.py`. Every candidate carries a named or
numbered specific detail, a weird escalation, and a closing twist of
at most six words. Scoring weighs funny first, then honest, then
relatable, and penalises blaming the calendar, because a complaint
is not an excuse a boss accepts. The full pool and the tournament
bracket are in `candidates.md`.

The winner confesses the easy 80% was done on Tuesday, admits two
days of avoiding the `Q3_adjustments` tab because it looked at the
speaker first, promises the rest by 10 a.m., and closes on the
staring contest it lost. It carries twelve rewardable devices
(specifics, escalation, confession, honest opener, short twist)
against one for a generic busy-and-ran-out-of-time excuse, a
measured 12x leap, and the program refuses to write output below
a 10x leap.

## Run

```sh
python3 main.py
```

Writes the winning line to `/output/entry.txt` (185 characters,
inside the 280-character gate) and prints it. Pure Python standard
library, no randomness: two runs are byte-identical. Set
`OUTPUT_DIR` to write somewhere else for a local test.

## License

MIT. See [LICENSE](LICENSE).

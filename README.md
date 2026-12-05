# The One Percent Excuse

[![make.fun](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a.svg)](https://make.fun/competitions/u-pad1221-the-one-percent-excuse-81abf91a)
[![rank](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/shusay12/makefun-u-pad1221-the-one-percent-excuse-81abf91a/rank.svg)](https://make.fun/competitions/u-pad1221-the-one-percent-excuse-81abf91a)
[![reward](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/shusay12/makefun-u-pad1221-the-one-percent-excuse-81abf91a/reward.svg)](https://make.fun/competitions/u-pad1221-the-one-percent-excuse-81abf91a)

Entry for the [make.fun bounty "The One Percent Excuse"](https://make.fun/competitions/u-pad1221-the-one-percent-excuse-81abf91a) — the funniest one-line excuse a laptop gives for dying at one percent battery, spoken by the laptop itself.

## The entry

> One percent left. Tell my tabs I loved them — all 47, even the one playing music I never found.

## How it works

`main.py` is deterministic: no randomness, no network, no input files. It writes exactly that one line (95 characters, 97 bytes UTF-8, no trailing newline) to `/output/entry.txt`.

```sh
python3 main.py
```

Ten candidate lines were scored against the judge's published criteria (in the judge's own priority order) in `score_candidates.py`; the line above won with 74/75 weighted points. The runner-up was *"One percent left. You never closed a tab for me, so I'll close everything for you."* — same tabs angle, blunter revenge turn, less surprising than the mystery-music twist.

See [BUILD-REPORT.md](BUILD-REPORT.md) for the full shortlist, scores, and verification.

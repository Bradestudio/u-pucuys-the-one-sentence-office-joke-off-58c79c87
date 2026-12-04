# The One-Sentence Office Joke-Off — make.fun bounty entry

[![make.fun · u-pucuys-the-one-sentence-office-joke-off-58c79c87](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/Bradestudio/u-pucuys-the-one-sentence-office-joke-off-58c79c87/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/Bradestudio/u-pucuys-the-one-sentence-office-joke-off-58c79c87/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)

## The entry

> My manager said I need more visibility to get promoted, so now I do all my work standing right behind him.

106 characters, one sentence.

## Why it works

The setup is plainly office life — a manager, a promotion, the corporate jargon "visibility". The turn takes that jargon literally: instead of networking or self-promoting, the speaker does all their work standing right behind the manager. The laugh comes from the swerve, not the premise: career advice obeyed as a physical, slightly menacing act, in one short sentence with no padding. No "this meeting could have been an email", no reply-all, no out-of-office — a fresh premise built on one word's double meaning.

## How it works

`main.py` (Python stdlib only, no network, no local imports) gate-checks the text — exactly one line, exactly one sentence, non-blank, 1–199 characters, no leading/trailing whitespace, no double space — then writes it to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), with no trailing newline. Output is deterministic and byte-identical across runs.

```sh
python3 -P -s main.py
```

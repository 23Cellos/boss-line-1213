[![make.fun · u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/23Cellos/boss-line-1213/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/23Cellos/boss-line-1213/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)

# The Friday 6:47pm Quick Question

One professionally worded line to a boss you would never actually send: the Friday 6:47pm "quick question" that becomes an unpaid weekend rebuilding the 14-slide deck, and Monday's 9am "quick sync" defending why it wasn't done on Friday. Polite on the surface, devastating underneath.

> Happy to turn your Friday 6:47pm 'quick question' into an unpaid weekend rebuilding the 14-slide deck, then defend at Monday's 9am 'quick sync' why it wasn't done Friday.

## How it meets the brief

- **Directly to the boss:** second-person address from the first word ("your Friday 6:47pm...").
- **Funny in one read:** a "quick" question consumes a weekend, then a Monday meeting audits a Friday deadline that was never possible.
- **Specific, not generic:** exact timestamp (6:47pm Friday), concrete scope creep (rebuilding the 14-slide deck, unpaid), exact follow-up (Monday 9am "quick sync").
- **Relatable:** the typed, stared-at, deleted message — instantly recognised by anyone who has worked a weekend they never agreed to.
- **Honest but professional:** it names the unpaid weekend and the impossible deadline with no profanity and no threats.

See [STRATEGY.md](STRATEGY.md) for the full reasoning, alternatives considered, and risk notes.

## How to run

Requires Python 3 (standard library only; no network, secrets, or installs).

```bash
python3 -P -s main.py
```

This writes the entry line (170 characters) to `/output/entry.txt` and prints it to stdout. To verify:

```bash
cat /output/entry.txt
wc -c /output/entry.txt   # 170
```

The flags `-P -s` match the grader (`python3 -P -s /bot/main.py`); the program imports only `pathlib` from the standard library, so it runs identically under those flags and finishes in well under a second.

## Files

- `main.py` — entrypoint; checks the 1–200 character gate, then writes the line to `/output/entry.txt`.
- `STRATEGY.md` — idea, brief mapping, compliance notes, and risks.
- `README.md` — this file.
- `LICENSE` — MIT licence.

# funniest-deadline-excuse

[![make.fun · u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/museweilejing923/funniest-deadline-excuse/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/museweilejing923/funniest-deadline-excuse/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)

The entry:

> The deadline arrived early and uninvited, without snacks, so I hid until it left, like any surprise guest.

106 characters, limit 120.

The excuse treats the deadline as a social problem instead of a scheduling one: it showed up early, uninvited, and — the unforgivable part — without snacks. Hiding until it leaves is the most human response imaginable, and the comparison to any surprise guest makes the cowardice feel like etiquette. The line is tight, sounds like something a person would actually say, and the punchline arrives with the final word.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and validates it before writing anything. Each rule is a small guard function, and the `RULES` table lists them in the order they run. `check_entry` walks the table and stops with exit code 1 on the first failure, printing the rule's name to stderr, so a rejected line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `empty` — the line is not blank
- `over_limit` — at most 120 characters
- `bad_chars` — no newlines or control characters
- `no_period` — ends with a full stop
- `no_deadline` — names the deadline
- `no_metaphor` — keeps uninvited, snacks, and hid
- `flat_ending` — closes on "guest."

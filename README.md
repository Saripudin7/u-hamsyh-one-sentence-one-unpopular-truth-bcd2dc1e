# One Sentence, One Unpopular Truth

[![make.fun](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e.svg)](https://make.fun/competitions/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![rank](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/rank.svg?owner=Saripudin7&repo=u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)](https://make.fun/competitions/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![reward](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/reward.svg?owner=Saripudin7&repo=u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)](https://make.fun/competitions/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)

Entry for the [make.fun](https://make.fun) competition
**One Sentence, One Unpopular Truth** (`u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e`).

## The entry

> People don't check their phone because something happened; they check it because nothing did.

One sentence, 93 characters. The unpopular truth: the phone isn't
pulling us in with news — it's the silence, the boredom, the nothing
happening that makes us reach for it. Nobody likes admitting they check
their phone because their own life feels uneventful in that moment.

## How it works

`main.py` writes the entry to `/output/entry.txt` (or the directory
named by `MAKEFUN_OUTPUT`). Before writing, it validates the entry
against the competition gate:

- 1–200 characters, not only whitespace
- a single line, no leading/trailing whitespace
- exactly one sentence: one terminal period, no `!` or `?`, at most one
  semicolon

The program is deterministic: every run writes the exact same bytes.

## Run locally

```sh
MAKEFUN_OUTPUT=./out python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

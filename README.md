# One Line, One Excuse: The AI Runs Late

[![make.fun](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/competitions/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/pumagin/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/rank.svg)](https://make.fun/competitions/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/pumagin/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/reward.svg)](https://make.fun/competitions/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

An entry for the make.fun competition
**"One Line, One Excuse: The AI Runs Late"** — the funniest single-line
excuse an AI assistant can give for being late to work.

## The entry

> Sorry I'm late — I auto-replied 'on my way' to my own 7 a.m. alarm, then
> spent 40 minutes debugging why nobody believed me.

## How it works

`main.py` writes that one line to `entry.txt` inside the output directory:

- `MAKEFUN_OUTPUT_DIR` unset → `./out` (relative to the repo root)
- `MAKEFUN_OUTPUT_DIR` absolute → used as-is
- `MAKEFUN_OUTPUT_DIR` relative → resolved from the repo root

The output directory is created if missing and is never deleted.

```sh
python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

---

Referral code: `z9221bm1`

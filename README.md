# One Star: Snooze Subscription

[![Competition](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![Rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/jehan771/alarm-clock-review-1220/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![Reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/jehan771/alarm-clock-review-1220/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)

Entry for the make.fun bounty **Funniest One-Line Alarm Clock Review**:
a single one-line review of my own alarm clock, at most 140 characters,
read as the blurb on the snooze button itself.

> One star: its snooze button is a subscription — nine minutes at a time, auto-renews with a shriek, cancel by getting up.

The joke: snooze is not mercy, it is a billing model. Nine minutes at a
time, it auto-renews with a shriek, and the only cancellation method the
clock accepts is getting out of bed.

## How it works

`main.py` (Python standard library only) writes the fixed 120-character
review to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR`, defaulting to
`/output`. No trailing newline, so the gate sees exactly 120 characters,
inside the 1–140 limit. The output is deterministic: every run produces
byte-identical `entry.txt`.

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

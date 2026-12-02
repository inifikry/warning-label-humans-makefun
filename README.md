[![make.fun](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/c/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/inifikry/warning-label-humans-makefun/rank.svg)](https://make.fun/c/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/inifikry/warning-label-humans-makefun/reward.svg)](https://make.fun/c/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

# The Most Honest Warning Label for Humans

Entry for the make.fun bounty `u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6`.

## What it does

`main.py` (stdlib only, deterministic) writes a single warning label line to
`/output/entry.txt`:

> WARNING: Will agree to plans, cancel at the last minute, and feel guilty about it for a week.

18 words, 93 characters, one line, plain text. The label follows the classic
warning-label format ("WARNING: ...") and names a truth almost everyone
recognises in themselves: saying yes to plans, bailing at the last minute,
then feeling guilty about it for days. Witty through understatement, not
shock; honest, not cruel.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

The program validates its own output against the bounty gate before writing:
1-180 characters, a single line, at most 25 words, not only whitespace.

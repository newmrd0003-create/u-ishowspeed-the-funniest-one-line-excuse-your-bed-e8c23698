# The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up

[![make.fun](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/newmrd0003-create/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/leaderboard)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/newmrd0003-create/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)

## About

A tiny Python program that writes one funny line (at most 280 characters):
the excuse your bed gave for not letting you get up this morning, in the
bed's own voice. The bed deflects blame through three escalating,
bed-specific beats — the alarm giving up, the pillow snitching, and a foot
claiming asylum under the blanket after touching the cold floor — before
the twist lands: it is not your bed anymore, it is border security.

## How to run

```bash
python3 main.py
```

This writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to
`/output/entry.txt` when `MAKEFUN_OUTPUT_DIR` is not set:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

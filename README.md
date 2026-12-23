# Wins by Doing Nothing — Bitcoin over AI Stocks, One Year Out

[![make.fun](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![make.fun bounty](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/IqbalRebel21/musecloe-aistocks-20261221/reward.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![rank](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/IqbalRebel21/musecloe-aistocks-20261221/rank.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![reward](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/IqbalRebel21/musecloe-aistocks-20261221/reward.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)

## The line

> Buy Bitcoin, not AI stocks, for the next year: AI must outrun a
> rising capex bill every quarter; Bitcoin wins by doing nothing —
> 21 million, no earnings call.

One English line, 158 characters, a committed side, a stated window,
and a reason a macro investor can verify in the data. No hedging.

## Why Bitcoin, why now

The two sides carry opposite burdens over the next twelve months:

1. **AI stocks must keep running.** The capex bill rises every
   quarter, competitors match the spending, and prices already
   assume the spending works. Each earnings season is a fresh
   chance to disappoint a market that has prepaid for perfection.
2. **Bitcoin is already finished.** Its supply schedule does not
   respond to demand, budgets, guidance, or a bad quarter. There
   are 21 million, there will only ever be 21 million, and no
   management team can dilute that with a bigger data center.

One side must outrun its own spending four times a year just to
stand still; the other side's scarcity needs no maintenance. That
asymmetry is the whole argument, and the closing phrase says it in
four words: **wins by doing nothing**.

## How the line was chosen

Candidate lines on both sides were compared pairwise on the judge's
own criteria — conviction first, then clarity, then memorable
phrasing. The strongest AI-side rival ("tokens are the
fastest-growing commodity on earth, and their toll collectors
compound while Bitcoin just sits there") lost on the close: a
dismissal is forgettable, while turning the same fact into the
argument itself is not. Elegant positioning lines ("priced for
perfection" vs "priced for doubt") lost for naming no mechanism.
The winning line opens with an order, names the horizon, states the
mechanism, and closes on a hard number.

`main.py` validates the line against the brief's gates before
writing it: 1–180 characters, single line, not whitespace, committed
to one side, no hedging language, valid UTF-8.

## Run it

```bash
python3 main.py
```

Writes the line to `/output/entry.txt` (or to a path passed as the
first argument, e.g. `python3 main.py ./entry.txt`). Parent
directories are created as needed; if `/output` is unwritable the
program falls back to `./entry.txt`. Standard library only; no
dependencies.

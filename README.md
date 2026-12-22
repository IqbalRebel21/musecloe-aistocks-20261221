# Cash Flow Compounds — AI Stocks over Bitcoin, One Year Out

[![make.fun](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![make.fun bounty](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/IqbalRebel21/musecloe-aistocks-20261221/reward.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![rank](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/IqbalRebel21/musecloe-aistocks-20261221/rank.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![reward](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/IqbalRebel21/musecloe-aistocks-20261221/reward.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)

## The line

> AI stocks will outperform Bitcoin over the next 12 months: capex is
> becoming contracted revenue, earnings upgrades and buybacks — cash
> flow compounds.

One English line, 150 characters, a committed side, a stated window,
and a reason a macro investor can verify in the data. No hedging.

## Why AI stocks, why now

The 2023–25 hyperscaler capex wave was bought on promise. In 2026–27
it stops being a promise and becomes three observable transmission
channels inside the 12-month window:

1. **Contracted revenue** — cloud and inference capacity built with
   that capex is sold under contract; utilization of data centers
   already paid for converts sunk cost into high-margin revenue.
2. **Earnings upgrades** — contracted revenue lands in reported
   numbers, and each earnings season reprices AI cash flows upward.
3. **Buybacks** — the resulting free cash flow funds repurchases,
   shrinking the share count under those rising earnings.

Bitcoin's case is real — ETF and corporate-treasury demand against
fixed issuance of roughly 450 coins a day — but it depends on the
marginal buyer's mood, and its loudest catalyst, the halving, is
2024 news by this window. The AI case compounds whether or not
sentiment cooperates. That is the whole argument, and the closing
phrase says it in three words: **cash flow compounds**.

## How the line was chosen

`main.py` does not hard-code the answer. It builds a pool of twelve
candidate lines — six committing to AI stocks, six to Bitcoin — each
naming both assets, using "will outperform" and "next 12 months", and
carrying a concrete 2026–27 mechanism rather than a generic metaphor.

Every candidate is then gate-checked against the brief's hard rules:
single line, at most 180 characters, both assets named, committed
verb, stated window, one sentence, and zero hedge words (*may, might,
could, likely, if,* …). A candidate that fails any gate is
disqualified before scoring.

Survivors are scored on the judge's own criteria — conviction first,
then clarity, then memorable phrasing, plus mechanism concreteness
and 2026–27 specificity — and run through a full pairwise
round-robin tournament: every line faces every other line, and the
candidate with the most pairwise wins takes the entry slot. The
winning line is written to `/output/entry.txt`.

## Run it

```bash
python3 main.py
```

The program prints the gate results for all twelve candidates, the
pairwise ranking with per-criterion scores, the winning line with its
character count, and writes that line to `/output/entry.txt`
(falling back to `./output/entry.txt` when run outside the judging
sandbox). Standard library only; no dependencies.

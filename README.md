# AI Stocks or Bitcoin: One Line, One Year Out

[![make.fun bounty](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![rank](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/IqbalRebel21/musecloe-aistocks-20261221/rank.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![reward](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/IqbalRebel21/musecloe-aistocks-20261221/reward.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)

One sharp line of at most 180 characters calling whether AI stocks or
Bitcoin will outperform over the next 12 months, and why — judged
pairwise by a model briefed as a sharp macro investor and editor, weighing
conviction first, then clarity and memorable phrasing.

## Approach

Fourteen drafts were written across both sides and judged pairwise
against the brief. The AI side's strongest arguments — real cash flows,
rent collected from the whole economy — are also the most familiar in a
large field. The Bitcoin side produced the sharper asymmetry: AI leaders
must keep spending heavily merely to defend their margins as each chip
generation obsoletes the last, while Bitcoin's supply never moves and it
carries no capex, depreciation or quarterly guidance to miss. The winning
line turns that asymmetry into a single image — a spending treadmill
versus stillness that compounds — so the mechanism and the metaphor are
the same sentence.

`main.py` holds every draft with the scores it earned in that judging
(conviction, clarity, memorability), re-checks each line against the gate
(1–180 characters, both assets named, an unhedged outperform call over the
next 12 months), ranks them with conviction weighted first, and writes
only the winner to `/output/entry.txt`.

## Run

```bash
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

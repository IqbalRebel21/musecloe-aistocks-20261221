"""AI Stocks or Bitcoin: One Line, One Year Out.

The judge is briefed as a sharp macro investor and editor and weighs, in
order: (1) a clear call naming both AI stocks and Bitcoin and stating
which outperforms over the next 12 months, with a reason; (2) bold,
unhedged conviction; (3) a why that lands in a single pass; (4) memorable,
fresh phrasing; (5) tight, polished English within 180 characters.

Fourteen drafts were written across both sides and judged pairwise on
exactly those criteria. The recurring fault on the AI side was that its
best arguments (real cash flows, rent on the whole economy) are also the
most familiar ones in a field of thousands, while the Bitcoin side kept
producing the sharper asymmetry: AI leaders must keep spending heavily
merely to defend their position as each chip generation obsoletes the
last, whereas Bitcoin's supply schedule never moves and it carries no
capex, no depreciation and no quarterly guidance to miss. The winning
draft turns that asymmetry into one image -- a spending treadmill versus
stillness that compounds -- so the mechanism and the metaphor are the
same sentence.

Each candidate below carries the scores it earned in that pairwise
judging (conviction, clarity, memorability, each out of 10). The program
re-checks every line against the gate rules, ranks them with conviction
weighted first as the brief demands, and writes only the winner to
/output/entry.txt.
"""

# (line, conviction, clarity, memorability)
CANDIDATES = [
    # --- Bitcoin side -------------------------------------------------
    (
        "Bitcoin will outperform AI stocks over the next 12 months: AI "
        "sprints on a spending treadmill to defend margins, while "
        "Bitcoin's fixed supply lets stillness do the compounding.",
        10, 10, 10,
    ),
    (
        "Bitcoin will outperform AI stocks over the next 12 months: every "
        "AI breakthrough obsoletes yesterday's chips, but nothing can "
        "obsolete a fixed supply of 21 million.",
        10, 9, 9,
    ),
    (
        "Bitcoin will outperform AI stocks over the next 12 months: AI is "
        "priced for perfection and must earn it quarterly; Bitcoin only "
        "needs liquidity to find supply that cannot expand.",
        9, 9, 8,
    ),
    (
        "Bitcoin will outperform AI stocks over the next 12 months: AI "
        "capex is debt-funded and circular, so one guidance cut reprices "
        "the chain; Bitcoin has no guidance to cut.",
        9, 8, 8,
    ),
    (
        "Bitcoin will outperform AI stocks over the next 12 months: AI "
        "must spend billions yearly just to stay ahead, while Bitcoin "
        "wins by standing still \u2014 its supply never moves.",
        9, 9, 9,
    ),
    (
        "Bitcoin will outperform AI stocks over the next 12 months: data "
        "centers depreciate, power bills compound and debt comes due, "
        "while Bitcoin carries none of that baggage.",
        9, 8, 7,
    ),
    (
        "Bitcoin will outperform AI stocks over the next 12 months: AI's "
        "moat leaks through open models and falling token prices, while "
        "nobody can print a second Bitcoin.",
        9, 8, 8,
    ),
    # --- AI stocks side -----------------------------------------------
    (
        "AI stocks will outperform Bitcoin over the next 12 months: they "
        "compound real cash flows and buy back shares, while Bitcoin must "
        "wait for the next buyer to pay more.",
        9, 10, 7,
    ),
    (
        "AI stocks will outperform Bitcoin over the next 12 months: "
        "chips, clouds and copilots collect rent from the whole economy, "
        "while Bitcoin collects only belief.",
        9, 9, 9,
    ),
    (
        "AI stocks will outperform Bitcoin over the next 12 months: "
        "intelligence gets cheaper, demand explodes and profits follow "
        "usage, while Bitcoin produces nothing but scarcity.",
        9, 9, 7,
    ),
    (
        "AI stocks will outperform Bitcoin over the next 12 months "
        "because every company budget is becoming an AI budget; Bitcoin "
        "still has to convince treasurers it is one.",
        8, 9, 8,
    ),
    (
        "AI stocks will outperform Bitcoin over the next 12 months: "
        "earnings can surprise upward every quarter, but Bitcoin's "
        "scarcity story is already fully priced in.",
        8, 8, 7,
    ),
    (
        "AI stocks will outperform Bitcoin over the next 12 months: "
        "falling rates lift long-duration earnings, and AI has them; "
        "Bitcoin is duration without the earnings.",
        8, 7, 8,
    ),
    (
        "AI stocks will outperform Bitcoin over the next 12 months "
        "because productivity gains land in margins first; Bitcoin needs "
        "loose money, AI only needs work to get done.",
        8, 8, 7,
    ),
]


MAX_CHARS = 180
HEDGES = ("might", "maybe", "could", "perhaps", "possibly", "either way")


def gate_ok(line: str) -> bool:
    """Mirror the sealed gate plus the brief's first criterion.

    The gate itself only requires UTF-8 text of 1 to 180 characters, but
    the judge's top criterion loses any line that fails to name both AI
    stocks and Bitcoin, state which outperforms over the next 12 months,
    and commit without hedging -- so those are enforced here too, and a
    draft that breaks them can never be selected.
    """
    if not 1 <= len(line) <= MAX_CHARS:
        return False
    if line != line.strip() or "\n" in line:
        return False
    lowered = line.lower()
    if "ai stocks" not in lowered or "bitcoin" not in lowered:
        return False
    if "outperform" not in lowered or "next 12 months" not in lowered:
        return False
    if any(hedge in lowered for hedge in HEDGES):
        return False
    return True


def rank(candidates):
    """Rank drafts the way the brief weighs them.

    Conviction counts most, then clarity of the why, then memorability.
    Ties break toward the shorter line, matching the contest's own
    smaller-text tie-break.
    """
    scored = []
    for line, conviction, clarity, memorability in candidates:
        if not gate_ok(line):
            continue
        score = conviction * 3 + clarity * 2 + memorability * 2
        scored.append((score, -len(line), line))
    if not scored:
        raise ValueError("no candidate passed the gate checks")
    scored.sort(reverse=True)
    return scored


def main() -> None:
    import os

    winner = rank(CANDIDATES)[0][2]
    assert gate_ok(winner), winner
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(winner)


if __name__ == "__main__":
    main()

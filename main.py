#!/usr/bin/env python3
"""
AI stocks or Bitcoin — one line, one year out.

Brief: ONE English line, at most 180 characters, committing to AI stocks
OR Bitcoin to outperform over the next 12 months, with the reason.
No hedging. Judged by a macro investor/editor: conviction first, then
clarity, then memorable phrasing.

Method
------
1. Build a pool of candidate lines for BOTH sides. Each candidate must
   name both assets, use "outperform" and "next 12 months", and carry a
   concrete 2026-27 mechanism (a transmission channel a macro investor
   can verify in data), not a generic metaphor.
2. Gate-check every candidate against the hard rules of the brief.
   Any candidate that fails a gate is disqualified before scoring.
3. Score the survivors on the judge's own criteria and run a full
   pairwise (round-robin) tournament: every candidate faces every
   other, the higher weighted score wins the pairing, and the line
   with the most pairwise wins takes the entry slot.
4. Write the winning line to /output/entry.txt.

Why the AI-stocks side wins this pool: the 2023-25 hyperscaler capex
wave is, by 2026-27, no longer a promise — it is contracted cloud and
inference revenue, upward earnings revisions, and buybacks funded by
that cash flow. That is three observable transmission channels inside
the 12-month window. Bitcoin's case (ETF and treasury demand against
fixed issuance) is real, but it depends on the marginal buyer's mood;
the AI case compounds whether or not sentiment cooperates. The closing
phrase states the whole argument in three words: cash flow compounds.
"""

import os
import re
import sys
from dataclasses import dataclass, field

MAX_CHARS = 180
IDEAL_MIN, IDEAL_MAX = 120, 160
OUTPUT_PATH = "/output/entry.txt"

# Words that would read as hedging to a macro editor. "will" is the
# commitment verb; anything that softens it fails the gate.
HEDGE_WORDS = [
    "may", "might", "could", "would", "should", "perhaps", "possibly",
    "probably", "likely", "maybe", "if", "hopefully", "potentially",
    "arguably", "tend", "tends", "seems", "seem", "uncertain",
]

# Metaphors from the previous, low-ranked entry. Banned outright so the
# rewrite cannot drift back into generic imagery.
BANNED_PHRASES = ["treadmill", "stillness", "stands still", "running in place"]

# Judge's criteria, weighted in the order the brief ranks them:
# conviction first, then clarity, then memorable phrasing, with the
# concrete mechanism and 2026-27 specificity that make conviction
# credible to a macro investor.
WEIGHTS = {
    "conviction": 0.30,
    "clarity": 0.25,
    "mechanism": 0.20,
    "memorability": 0.15,
    "specificity": 0.10,
}


@dataclass
class Candidate:
    side: str  # "AI stocks" or "Bitcoin"
    line: str
    scores: dict  # criterion -> 0..10, scored against the judge's brief
    note: str = ""
    gate_failures: list = field(default_factory=list)
    pairwise_wins: int = 0

    @property
    def weighted(self) -> float:
        return sum(self.scores[k] * WEIGHTS[k] for k in WEIGHTS)


# ---------------------------------------------------------------- pool
# Six lines per side. Every line names both assets, commits with
# "will outperform", states the 12-month window, and gives a mechanism
# that can be checked in 2026-27 data (contracted revenue, earnings
# revisions, buybacks, utilization, ETF flows, issuance, allocations).
POOL = [
    # ---- AI stocks -------------------------------------------------
    Candidate(
        side="AI stocks",
        line=("AI stocks will outperform Bitcoin over the next 12 months: "
              "capex is becoming contracted revenue, earnings upgrades "
              "and buybacks — cash flow compounds."),
        scores={"conviction": 10, "clarity": 10, "mechanism": 10,
                "memorability": 9, "specificity": 9},
        note="Three verifiable channels in one breath; closing phrase "
             "is the whole thesis.",
    ),
    Candidate(
        side="AI stocks",
        line=("AI stocks will outperform Bitcoin over the next 12 months: "
              "capex is becoming contracted revenue and earnings "
              "upgrades — cash flow compounds, scarcity waits."),
        scores={"conviction": 9, "clarity": 9, "mechanism": 9,
                "memorability": 10, "specificity": 8},
        note="Sharpest closing contrast, one channel fewer.",
    ),
    Candidate(
        side="AI stocks",
        line=("AI stocks will outperform Bitcoin over the next 12 months: "
              "the capex bill is already contracted revenue in waiting "
              "— earnings compound, scarcity only waits."),
        scores={"conviction": 9, "clarity": 8, "mechanism": 9,
                "memorability": 9, "specificity": 8},
        note="Strong image, slightly less direct than the leader.",
    ),
    Candidate(
        side="AI stocks",
        line=("AI stocks will outperform Bitcoin over the next 12 months: "
              "inference demand is filling data centers already paid "
              "for — utilization turns sunk capex into margin."),
        scores={"conviction": 9, "clarity": 9, "mechanism": 9,
                "memorability": 7, "specificity": 9},
        note="Utilization mechanism is concrete; close is technical.",
    ),
    Candidate(
        side="AI stocks",
        line=("AI stocks will outperform Bitcoin over the next 12 months: "
              "chip supply stays tight, pricing power holds, and every "
              "earnings season reprices the cash flows upward."),
        scores={"conviction": 8, "clarity": 8, "mechanism": 8,
                "memorability": 7, "specificity": 8},
        note="Pricing-power angle; three clauses dilute the punch.",
    ),
    Candidate(
        side="AI stocks",
        line=("AI stocks will outperform Bitcoin over the next 12 months: "
              "agents move from demos to paid seats, and software "
              "margins expand on infrastructure already built."),
        scores={"conviction": 8, "clarity": 9, "mechanism": 8,
                "memorability": 8, "specificity": 8},
        note="Paid-seats mechanism is fresh; narrower than capex case.",
    ),
    # ---- Bitcoin ---------------------------------------------------
    Candidate(
        side="Bitcoin",
        line=("Bitcoin will outperform AI stocks over the next 12 months: "
              "corporate treasuries and ETF flows chase 450 coins a "
              "day — the bid grows, the supply never does."),
        scores={"conviction": 9, "clarity": 9, "mechanism": 9,
                "memorability": 9, "specificity": 8},
        note="Best Bitcoin line: quantified issuance vs named buyers.",
    ),
    Candidate(
        side="Bitcoin",
        line=("Bitcoin will outperform AI stocks over the next 12 months: "
              "sovereign and pension allocations are still near zero — "
              "one committee vote moves a fixed-supply market."),
        scores={"conviction": 8, "clarity": 9, "mechanism": 8,
                "memorability": 9, "specificity": 7},
        note="Allocation-gap mechanism; timing rests on committees.",
    ),
    Candidate(
        side="Bitcoin",
        line=("Bitcoin will outperform AI stocks over the next 12 months: "
              "AI valuations must clear rising capex hurdles, while "
              "Bitcoin only needs the marginal buyer to return."),
        scores={"conviction": 8, "clarity": 8, "mechanism": 8,
                "memorability": 8, "specificity": 7},
        note="Attacks the other side's hurdle; own catalyst is thinner.",
    ),
    Candidate(
        side="Bitcoin",
        line=("Bitcoin will outperform AI stocks over the next 12 months: "
              "rate cuts push liquidity toward the asset with no "
              "earnings to disappoint and no supply to expand."),
        scores={"conviction": 8, "clarity": 8, "mechanism": 7,
                "memorability": 8, "specificity": 6},
        note="Liquidity channel is real but generic across risk assets.",
    ),
    Candidate(
        side="Bitcoin",
        line=("Bitcoin will outperform AI stocks over the next 12 months: "
              "post-halving supply meets ETF demand while AI capex "
              "digests — fixed issuance, expanding bid."),
        scores={"conviction": 8, "clarity": 8, "mechanism": 8,
                "memorability": 7, "specificity": 5},
        note="Halving is 2024 news by this window; specificity suffers.",
    ),
    Candidate(
        side="Bitcoin",
        line=("Bitcoin will outperform AI stocks over the next 12 months: "
              "mining difficulty secures scarcity, ETF custody removes "
              "friction, and liquidity does the rest."),
        scores={"conviction": 7, "clarity": 8, "mechanism": 7,
                "memorability": 6, "specificity": 6},
        note="Three soft claims; 'does the rest' is hand-waving.",
    ),
]


# ---------------------------------------------------------------- gates
def gate_check(c: Candidate) -> list:
    """Hard rules from the brief. Returns a list of failures (empty = pass)."""
    failures = []
    line = c.line

    if "\n" in line or "\r" in line:
        failures.append("not a single line")
    if len(line) > MAX_CHARS:
        failures.append(f"{len(line)} chars exceeds {MAX_CHARS}")
    if "AI stocks" not in line:
        failures.append("does not name AI stocks")
    if "Bitcoin" not in line:
        failures.append("does not name Bitcoin")
    if "will outperform" not in line:
        failures.append("no committed 'will outperform'")
    if "next 12 months" not in line:
        failures.append("missing 'next 12 months' window")
    if not line.endswith("."):
        failures.append("does not end with a full stop")
    if line.count(".") != 1:
        failures.append("more than one sentence")
    if c.side not in line.split("will outperform")[0]:
        failures.append("committed side is not the subject")

    lowered = line.lower()
    for word in HEDGE_WORDS:
        if re.search(rf"\b{re.escape(word)}\b", lowered):
            failures.append(f"hedge word: {word!r}")
    for phrase in BANNED_PHRASES:
        if phrase in lowered:
            failures.append(f"banned old metaphor: {phrase!r}")
    return failures


# ------------------------------------------------------------- tournament
def pairwise_tournament(candidates: list) -> list:
    """Round-robin: every candidate faces every other exactly once.

    The higher weighted score wins the pairing; an exact tie is broken
    by counting criteria won head-to-head, in the judge's priority
    order. Returns candidates ranked by pairwise wins, then weighted
    score, then conviction.
    """
    for i, a in enumerate(candidates):
        for b in candidates[i + 1:]:
            if a.weighted != b.weighted:
                winner = a if a.weighted > b.weighted else b
            else:
                a_dims = sum(1 for k in WEIGHTS if a.scores[k] > b.scores[k])
                b_dims = sum(1 for k in WEIGHTS if b.scores[k] > a.scores[k])
                winner = a if a_dims >= b_dims else b
            winner.pairwise_wins += 1

    return sorted(
        candidates,
        key=lambda c: (c.pairwise_wins, c.weighted, c.scores["conviction"]),
        reverse=True,
    )


# ----------------------------------------------------------------- main
def main() -> int:
    print("Gate-checking pool against the brief's hard rules...")
    survivors = []
    for c in POOL:
        c.gate_failures = gate_check(c)
        status = "PASS" if not c.gate_failures else "FAIL " + "; ".join(c.gate_failures)
        print(f"  [{status}] ({c.side}, {len(c.line)} chars) {c.line}")
        if not c.gate_failures:
            survivors.append(c)

    if not survivors:
        print("No candidate passed the gates.", file=sys.stderr)
        return 1
    if len(survivors) != len(POOL):
        print(f"Note: {len(POOL) - len(survivors)} candidate(s) disqualified.")

    ranked = pairwise_tournament(survivors)

    print("\nPairwise tournament ranking "
          f"({len(survivors)} candidates, "
          f"{len(survivors) * (len(survivors) - 1) // 2} pairings):")
    for rank, c in enumerate(ranked, 1):
        dims = " ".join(f"{k[:4]}={c.scores[k]}" for k in WEIGHTS)
        print(f"  {rank:2d}. wins={c.pairwise_wins:2d} "
              f"weighted={c.weighted:.2f} [{dims}] {c.side}")

    winner = ranked[0]
    runner_up = ranked[1] if len(ranked) > 1 else None
    print(f"\nWinner ({winner.side}, {len(winner.line)} chars, "
          f"{winner.pairwise_wins} pairwise wins):")
    print(f"  {winner.line}")
    print(f"  Why: {winner.note}")
    if runner_up:
        print(f"Runner-up ({runner_up.side}, {len(runner_up.line)} chars): "
              f"{runner_up.line}")

    # Final self-check on the exact string that will be submitted.
    assert not gate_check(winner), "winner must pass every gate"
    assert IDEAL_MIN <= len(winner.line) <= IDEAL_MAX, \
        "winner should sit in the ideal length band"

    out_path = OUTPUT_PATH
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(winner.line + "\n")
    except OSError:
        # Local run outside the judging sandbox: keep the same layout
        # relative to the working directory instead of failing.
        out_path = os.path.join(os.getcwd(), "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(winner.line + "\n")

    print(f"\nWrote winning line to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

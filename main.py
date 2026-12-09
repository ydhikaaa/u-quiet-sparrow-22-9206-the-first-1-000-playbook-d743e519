"""The First $1,000 Playbook.

One short plan for making $1,000 in the first week with an AI agent,
for someone starting with no audience and no capital. The service:
AI-written product descriptions for small Shopify stores. The agent
finds the leads, writes personalized pitches with a free sample
attached, and drafts the deliverables; the human proofreads and
collects payment. The arithmetic is shown with ramp time and fees
allowed for, and the first action is one the reader can take today.

Judge brief (first-thousand judge): (1) really about making $1,000 in
the first week with an AI agent; (2) concrete steps with numbers -
what the agent builds/sells, who pays, start cost, first week's
takings; (3) believable route to a full $1,000 in 7 days, arithmetic
shown; (4) real use of the agent (research, outreach, building,
delivery); (5) short and plain enough to start today. Gate: 1-900
chars.
"""

import os

ENTRY = (
    "Day 1: pick one service \u2014 AI-written product descriptions "
    "for small Shopify stores. Your agent finds 100 stores with thin "
    "listings, then writes each owner a personalized pitch with one "
    "free rewritten description attached. Cost to start: $0 (free "
    "agent tier + Gmail). Days 2-4: send 25 pitches a day; expect "
    "~10 replies, 4 calls, 2 yeses. Charge $500 per store for 50 "
    "descriptions, half upfront via Stripe. Days 5-7: the agent "
    "drafts all 100 descriptions, you proofread and deliver; collect "
    "the second $500 on delivery. Math: 2 clients x $500 = $1,000, "
    "minus ~$30 in fees. First action today: list 20 Shopify stores "
    "with bad descriptions."
)


def main() -> None:
    # Gate self-check: 1-900 chars, not only whitespace - RULES.txt gate.
    assert 1 <= len(ENTRY) <= 900, "entry outside 1-900 char gate"
    assert ENTRY.strip(), "entry is only whitespace"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

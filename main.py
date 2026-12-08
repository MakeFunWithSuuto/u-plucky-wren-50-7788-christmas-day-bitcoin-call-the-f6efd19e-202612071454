"""Write the Christmas Day 2026 Bitcoin call to /output/entry.txt."""
import sys

PARAGRAPHS = [
    "BTC is ~$46,700 (Dec 7) after crashing from ~$59,600 to ~$41,000 on Dec 3–5. I expect a fade.",
    "• ETFs lost $1.8B in the week to Dec 4 (6th red week): ~12 weeks of new supply (450 BTC/day since the 2024 halving).",
    "• Leverage: futures open interest rose ~6% in a day to $36B. Negative funding may spark a squeeze; without ETF buying it should fail.",
    "• Macro: a ~90%-priced Dec 9 Fed hike keeps money tight; Dec 10 CPI is the next test.",
    "• Fear: the NSA's Dec 2 encryption alert hit hard; AI labs see no immediate threat. Panic fades, doubt caps rallies.",
    "• $8.6B of Dec 25 options imply ±21%, ~47% odds for my range. I say 60%: panic swings tend to cool.",
    "Wrong if ETFs add $500M+ over 3 days, or BTC closes below $39,000 first.",
    "Christmas Day 2026 call: $44,000. Range: $39,000–51,000. Confidence: 60%.",
]


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(PARAGRAPHS) + "\n")


if __name__ == "__main__":
    main()

"""Write the Christmas Day 2026 Bitcoin call to /output/entry.txt."""
import sys

PARAGRAPHS = [
    "BTC is ~$46,500 (Dec 7), up from a $40,900 low on Dec 5. I expect the bounce to fade.",
    "• ETFs lost $1.4B on Dec 1–4. At ~450 new BTC (~$21M) a day since the 2024 halving, that is 66 days of mining supply. Perp funding is still positive: longs haven't quit.",
    "• A Dec 9 Fed hike is ~95% priced and offers no reason to buy; hot CPI on Dec 10 adds risk.",
    "• OpenAI and Anthropic's Dec 5 cryptography warning named no algorithm and no immediate threat. Panic should cool, but doubt will cap rallies.",
    "• $8.6B of Dec 25 options price ±21% (1σ). My range is tighter: I assume no new shock and slower ETF selling.",
    "Wrong if ETFs log 3 straight inflow days, BTC closes below $39,000, or anyone shows a real attack on Bitcoin signatures.",
    "Christmas Day 2026 call: $44,000. Range: $39,000–51,000. Confidence: 55%.",
]


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(PARAGRAPHS) + "\n")


if __name__ == "__main__":
    main()

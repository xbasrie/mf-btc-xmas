"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes a short, reasoned Bitcoin outlook ending in one Christmas Day 2026
price call to /output/entry.txt. The text is 1-800 characters, built from
checked market facts as of 7 December 2026: BTC near $47,000 after a
weekend crash to $40,950, the AI-encryption scare, tax-loss selling, thin
December liquidity, flushed leverage, and post-halving supply capped at
450 new BTC a day.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on 7 December, up 7% in a day after "
    "crashing to $40,950 over the weekend \u2014 its lowest since January "
    "2024 and 39% below its level a month ago. The trigger was fear that "
    "AI advances threaten encryption, amplified by year-end tax-loss "
    "selling and thin December liquidity. The washout flushed leverage, "
    "and post-halving supply is still capped at 450 new BTC a day. But a "
    "lasting rally needs spot ETF flows to turn positive. Call: $52,000 "
    "on Christmas Day, range $44,000\u2013$56,000, confidence 55%. Wrong "
    "if ETF outflows resume, BTC closes a day below $42,000, or the "
    "AI-encryption scare escalates."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 800, f"entry is {len(text)} chars, must be 1-800"
    assert text.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

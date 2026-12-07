"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes a short, reasoned Bitcoin outlook ending in one Christmas Day 2026
price call to /output/entry.txt. The text is 1-800 characters, built from
checked market facts as of 7 December 2026: BTC near $47,000 after a
weekend crash to $40,950, the AI-encryption scare, tax-loss selling, thin
December liquidity, flushed leverage, and post-halving supply capped at
450 new BTC a day.
"""

import os
import sys

MIN_CHARS = 1
MAX_CHARS = 800
OUTPUT_PATH = "/output/entry.txt"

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


def validate_entry(text: str) -> str:
    """Return the entry text, or exit non-zero with a clear message.

    The bounty requires a single text entry of 1-800 characters. A bad
    length must fail loudly instead of writing an invalid file.
    """
    cleaned = text.strip()
    if not cleaned:
        print("error: entry text is empty or only whitespace", file=sys.stderr)
        sys.exit(2)
    if len(cleaned) < MIN_CHARS or len(cleaned) > MAX_CHARS:
        print(
            f"error: entry is {len(cleaned)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        sys.exit(2)
    if "\n" in cleaned:
        print("error: entry must be a single line of text", file=sys.stderr)
        sys.exit(2)
    return cleaned


def main() -> None:
    text = validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back and confirm what was written is exactly what we validated.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("error: written entry does not match validated text", file=sys.stderr)
        sys.exit(1)
    print(f"wrote {OUTPUT_PATH} ({len(text)} characters)")


if __name__ == "__main__":
    main()

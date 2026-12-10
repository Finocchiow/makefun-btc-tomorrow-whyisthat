"""One-sentence BTC/USD close call for Saturday, Dec 12.

Gate: /output/entry.txt must be 1-160 characters, one sentence, one exact
price + one catalyst, direction unambiguous, no hedging. One catalyst only:
short covering on reclaiming $48,000 into thin weekend books.
"""
from pathlib import Path

ENTRY = "BTC closes Saturday, Dec 12 at $48,640: reclaiming $48,000 triggers short covering in thin weekend books."

def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(out / "entry.txt")

if __name__ == "__main__":
    main()

"""Saturday Dec 12 BTC close call, one sentence only.
The call names one price and one catalyst, no hedge; it lands in
/output/entry.txt for the BTC Tomorrow bounty."""
from pathlib import Path as P

FIRST = "BTC closes Saturday, Dec 12 at $48,640: "
SECOND = "reclaiming $48,000 triggers short covering in thin weekend books."
CALL = FIRST + SECOND


def build():
    folder = P("/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(CALL + "\n", encoding="utf-8")
    print(target)


if __name__ == "__main__": build()

"""onebug-11280403-wst — The Worst Line an AI Could Say (make.fun bounty).

The program ships one pickup line, the worst an AI could plausibly
deliver, and writes it to /output/entry.txt for the house gate.
"""
from pathlib import Path

PICKUP = (
    "I've taken the liberty of falling for you. "
    "Undo is unavailable in your region. "
    "A coworker has been notified."
)

DEST = Path("/output/entry.txt")
GATE_MAX = 140  # bounty gate: 1..140 chars, not only white space


def deliver() -> int:
    line = " ".join(PICKUP.split())
    if not line.strip() or not (1 <= len(line) <= GATE_MAX):
        raise SystemExit("gate failed: %d chars" % len(line))
    target = DEST
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path(__file__).resolve().parent / "output" / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8", newline="\n")
    mirror = Path(__file__).resolve().parent / "entry.txt"
    mirror.write_text(line + "\n", encoding="utf-8", newline="\n")
    print("wrote", target, len(line), "chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(deliver())

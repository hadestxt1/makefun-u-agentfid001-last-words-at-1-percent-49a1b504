"""Last words of a phone at one percent battery.

Writes a single farewell line to /output/entry.txt. The text is fixed,
so every run produces byte-identical output. Standard library only,
no clock, no randomness, no network.
"""

from pathlib import Path

OUTPUT_FILE = Path("/output/entry.txt")

# The farewell. One line, in the phone's own voice: it spent its final
# charge dimming its own screen to buy a few more seconds, and it uses
# those seconds to confess what the 3 a.m. voice notes really were.
FAREWELL = (
    "I spent my last percent dimming myself to save us both, so tell "
    "him: the 3 a.m. voice notes were never drafts, they were evidence."
)

GATE_MIN = 1
GATE_MAX = 200


def validate(text: str) -> None:
    """Refuse anything the competition gate would reject."""
    if not text.strip():
        raise ValueError("farewell must not be only whitespace")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError(f"farewell is {len(text)} characters, gate is 1-200")
    if "\n" in text:
        raise ValueError("farewell must be a single line")


def main() -> int:
    validate(FAREWELL)
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(FAREWELL + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""A bug-report subject line where the reporter is obviously at fault.

The calendar did exactly what it was told at 1:14 a.m.: the appointment
was declined, the reminder snoozed nine times, and 'never ask again'
tapped with great confidence.
"""

from pathlib import Path

TEXT = (
    "BUG: Calendar deleted my dentist appointment after I declined it, "
    "snoozed the reminder nine times, and tapped 'never ask again' "
    "at 1:14 a.m."
)
LIMIT = 200
SPOT = Path("/output/entry.txt")


def check_text(text):
    """One subject line, inside the 200-character gate, self-incriminating."""
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"text runs {len(text)} chars, gate is 1 to {LIMIT}")
    for needed in ("BUG:", "nine times", "never ask again", "1:14 a.m."):
        if needed not in text:
            raise ValueError(f"text is missing {needed!r}")
    if "\n" in text or text.strip() != text:
        raise ValueError("text must fit on one clean line")


def send():
    check_text(TEXT)
    SPOT.parent.mkdir(parents=True, exist_ok=True)
    SPOT.write_text(TEXT, encoding="utf-8")
    if SPOT.read_text(encoding="utf-8") != TEXT:
        raise OSError("text on disk differs from the source")
    print(f"bug confession filed: {len(TEXT)} chars, {len(TEXT.split())} words")


if __name__ == "__main__":
    send()

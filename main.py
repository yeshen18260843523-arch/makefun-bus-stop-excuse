"""A one-sentence apology delivered by a bus that sailed past its stop.

The whole entry is a single line in the vehicle's own voice: the bus
admits it saw the waving rider, then blames its mirrors, its doors,
and a curbside misunderstanding involving pigeons.
"""

from pathlib import Path

CURBSIDE_CONFESSION = (
    "Sorry, I saw you waving, but my doors were arguing with the curb "
    "and my mirror swore you were just enthusiastically conducting "
    "traffic for the pigeons."
)

OUTPUT_GATE = Path("/output/entry.txt")
MINIMUM_CHARACTERS = 1
MAXIMUM_CHARACTERS = 280


def inspect_confession(confession: str) -> list[str]:
    """Return every reason this confession would fail the contest gate."""
    complaints: list[str] = []

    if not MINIMUM_CHARACTERS <= len(confession) <= MAXIMUM_CHARACTERS:
        complaints.append(
            f"length {len(confession)} is outside "
            f"{MINIMUM_CHARACTERS}-{MAXIMUM_CHARACTERS} characters"
        )

    if confession != confession.strip():
        complaints.append("confession carries stray surrounding whitespace")

    sentence_enders = [mark for mark in ".!?" if mark in confession]
    if confession.count(".") != 1 or sentence_enders != ["."]:
        complaints.append("confession is not exactly one plain sentence")

    if not confession.endswith("."):
        complaints.append("confession does not end with its only full stop")

    lowered = confession.lower()
    bus_voice_markers = ("my doors", "my mirror")
    for marker in bus_voice_markers:
        if marker not in lowered:
            complaints.append(f"missing bus-voice marker: {marker}")

    if "i saw you waving" not in lowered:
        complaints.append("the bus never admits it saw the rider waving")

    if "\n" in confession or "  " in confession:
        complaints.append("confession must be one clean line, no breaks")

    rider_voice_tells = ("you drove", "you passed me", "my stop")
    for tell in rider_voice_tells:
        if tell in lowered:
            complaints.append(f"rider-side voice slipped in: {tell}")

    return complaints


def deliver_confession(destination: Path = OUTPUT_GATE) -> Path:
    """Validate the line, then write it to the contest output gate."""
    complaints = inspect_confession(CURBSIDE_CONFESSION)
    if complaints:
        raise ValueError("; ".join(complaints))

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(CURBSIDE_CONFESSION, encoding="utf-8")
    return destination


if __name__ == "__main__":
    written_to = deliver_confession()
    print(f"wrote {len(CURBSIDE_CONFESSION)} characters to {written_to}")
    print(CURBSIDE_CONFESSION)

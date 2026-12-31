"""A curbside apology delivered at championship speed."""

import os

CURBSIDE_CHARACTER_CEILING = 280

foam_finger_misreading = (
    "Sorry, the driver thought your giant foam finger meant you were "
    "cheering for the express bus behind us, so he proudly gave you "
    "the full championship drive-by."
)


def inspect_the_drive_by(apology: str) -> int:
    """Check the one-sentence shape and return its character count."""
    tally = len(apology)
    if tally > CURBSIDE_CHARACTER_CEILING:
        raise ValueError(f"apology runs long: {tally} characters")
    if not apology.endswith("."):
        raise ValueError("apology must land on a single final period")
    if apology.count(".") != 1:
        raise ValueError("apology must be exactly one sentence")
    if "\n" in apology or apology.strip() != apology:
        raise ValueError("apology must be one clean line")
    # The joke only works if the foam finger is mistaken for a cheer and
    # the pass-by is framed as a championship drive-by; guard both beats.
    if "giant foam finger" not in apology:
        raise ValueError("the foam finger misreading went missing")
    if not apology.endswith("championship drive-by."):
        raise ValueError("the drive-by must stay championship-grade")
    return tally


def deliver_to_the_platform() -> None:
    tally = inspect_the_drive_by(foam_finger_misreading)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as platform_ledger:
        platform_ledger.write(foam_finger_misreading)
    print(foam_finger_misreading)
    print(f"characters: {tally}")


if __name__ == "__main__":
    deliver_to_the_platform()

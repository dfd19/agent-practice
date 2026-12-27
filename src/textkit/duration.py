import re

# re.ASCII stops IGNORECASE from matching look-alikes such as "ſ" (U+017F) for "s".
_DURATION = re.compile(
    r"(?:([0-9]+)h)?(?:([0-9]+)m)?(?:([0-9]+)s)?",
    re.ASCII | re.IGNORECASE,
)


def parse_duration(text: str) -> int:
    """Parse a duration such as "1h30m" into whole seconds."""
    stripped = text.strip(" ")
    match = _DURATION.fullmatch(stripped)
    if not stripped or match is None:
        raise ValueError(f"invalid duration: {text!r}")
    hours, minutes, seconds = (int(number or 0) for number in match.groups())
    return hours * 3600 + minutes * 60 + seconds

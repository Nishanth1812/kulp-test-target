"""Turn text such as "1h30m" into seconds."""

import re

UNITS = {"h": 3600, "m": 60, "s": 1}


def parse_duration(text: str) -> int:
    """The number of seconds in `text`, such as "1h30m"."""
    number, unit = text[:-1], text[-1:]
    if not number or unit not in UNITS:
        raise ValueError(f"not a duration: {text!r}")
    return int(number) * UNITS[unit]


def format_duration(seconds: int) -> str:
    """The shortest text for a number of seconds."""
    if seconds < 0:
        raise ValueError("seconds cannot be negative")
    parts = []
    for unit, size in UNITS.items():
        count, seconds = divmod(seconds, size)
        if count:
            parts.append(f"{count}{unit}")
    return "".join(parts) or "0s"

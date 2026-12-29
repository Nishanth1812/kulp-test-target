"""Turn text such as "1h30m" into seconds."""

import re

UNITS = {"h": 3600, "m": 60, "s": 1}


def parse_duration(text: str) -> int:
    """The number of seconds in `text`, such as "1h30m"."""
    import re

    UNITS = {"h": 3600, "m": 60, "s": 1}
    parts = re.findall(r"(\d+)([hms])", text)
    if not parts:
        raise ValueError(f"not a duration: {text!r}")
    reconstructed = ''.join(pair[0] + pair[1] for pair in parts)
    if reconstructed != text:
        raise ValueError(f"not a duration: {text!r}")
    return sum(int(number) * UNITS[unit] for number, unit in parts)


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

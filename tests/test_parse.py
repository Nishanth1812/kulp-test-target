import pytest

from durations import parse_duration


@pytest.mark.parametrize("text,seconds", [("45s", 45), ("2m", 120), ("1h", 3600)])
def test_single_unit(text, seconds):
    assert parse_duration(text) == seconds


@pytest.mark.parametrize("text", ["", "10", "m", "5d"])
def test_rejects_what_is_not_a_duration(text):
    with pytest.raises(ValueError):
        parse_duration(text)

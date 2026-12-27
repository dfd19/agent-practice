import pytest

from textkit import parse_duration


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        # Single units
        ("2h", 7200),
        ("90m", 5400),
        ("45s", 45),
        # Combined units, including skipped ones
        ("1h30m", 5400),
        ("1h5s", 3605),
        ("2m3s", 123),
        ("1h2m3s", 3723),
        # Zero, leading zeros and values above 59
        ("0s", 0),
        ("0h0m0s", 0),
        ("01h05m", 3900),
        ("100m100s", 6100),
        # Leading and trailing spaces
        ("  1h30m", 5400),
        ("1h30m  ", 5400),
        ("  1h30m  ", 5400),
        # Case-insensitive units
        ("1H30M5S", 5405),
        ("1H30m", 5400),
    ],
)
def test_parse_duration(text, expected):
    result = parse_duration(text)
    assert result == expected
    assert type(result) is int


@pytest.mark.parametrize(
    "text",
    [
        # No units present
        "",
        "   ",
        "90",
        # Missing number or unit
        "h",
        "hm",
        "1hm",
        "1h30",
        # Wrong order
        "30m1h",
        "5s1m",
        "5s1h",
        # Repeated units
        "1h2h",
        "1m1m",
        "1s1S",
        # Spaces inside
        "1h 30m",
        "1 h",
        # Negative, signed or fractional numbers
        "-1h",
        "1h-30m",
        "+1h",
        "1.5h",
        "1,5h",
        # Unknown units and extra text
        "1d",
        "10ms",
        "1hour",
        "abc",
        "1h30m!",
        "x1h",
        # Non-ASCII digits (Arabic-Indic one)
        "\u0661h",
    ],
)
def test_parse_duration_rejects_invalid_text(text):
    with pytest.raises(ValueError):
        parse_duration(text)

from textkit import truncate_words


def test_truncates_long_text() -> None:
    assert truncate_words("one two three four", 2) == "one two..."


def test_short_text_unchanged() -> None:
    assert truncate_words("one two", 2) == "one two"
    assert truncate_words("one", 5) == "one"

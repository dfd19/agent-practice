from textkit import truncate_words


def test_truncates_and_adds_ellipsis():
    assert truncate_words("one two three four", 2) == "one two..."


def test_short_text_unchanged():
    assert truncate_words("one two", 2) == "one two"
    assert truncate_words("one two", 5) == "one two"

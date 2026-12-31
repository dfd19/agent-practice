def reverse_words(text: str) -> str:
    """Reverse the order of whitespace-separated words, joined by single spaces."""
    return " ".join(reversed(text.split()))

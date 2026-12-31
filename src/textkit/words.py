def reverse_words(text: str) -> str:
    """Reverse the order of whitespace-separated words in text."""
    return " ".join(reversed(text.split()))

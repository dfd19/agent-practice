def truncate_words(text: str, n: int) -> str:
    """Keep the first n words of text, appending "..." if any were cut."""
    words = text.split()
    if len(words) <= n:
        return text
    return " ".join(words[: max(n, 0)]) + "..."

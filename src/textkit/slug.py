import re
import unicodedata


def slugify(text: str) -> str:
    """Turn text into a lowercase, hyphen-separated slug."""
    ascii_text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    words = re.findall(r"[a-z0-9]+", ascii_text.lower())
    return "_".join(words)

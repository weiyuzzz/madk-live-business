def first_word(value: str) -> str:
    """Return the first whitespace-delimited token, or an empty string."""
    parts = value.split(maxsplit=1)
    return parts[0] if parts else ""

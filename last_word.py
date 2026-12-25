def last_word(value: str) -> str:
    words = value.split()
    return words[-1] if words else ""

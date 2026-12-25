def longest_word(value: str) -> str:
    return max(value.split(), key=len, default="")

def shortest_word(value: str) -> str:
    return min(value.split(), key=len, default="")

import unicodedata


def greet(name: str) -> str:
    """Return a friendly greeting, defaulting to world for blank names."""
    cleaned_name = name.lstrip()
    end = len(cleaned_name)
    while end:
        char = cleaned_name[end - 1]
        if not (char.isspace() or unicodedata.category(char).startswith("P")):
            break
        end -= 1
    cleaned_name = cleaned_name[:end]
    if not cleaned_name:
        cleaned_name = "world"
    return f"Hello, {cleaned_name}!"


def farewell(name: str) -> str:
    """Say goodbye, defaulting to world for blank names."""
    cleaned_name = name.strip() or "world"
    return f"Goodbye, {cleaned_name}!"

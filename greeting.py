def greet(name: str) -> str:
    """Return a friendly greeting, defaulting to world for blank names."""
    cleaned_name = name.strip()
    if not cleaned_name:
        cleaned_name = "world"
    return f"Hello, {cleaned_name}!"

def normalize_label(value: str) -> str:
    """Strip surrounding whitespace and uppercase a label."""
    return value.strip().upper()

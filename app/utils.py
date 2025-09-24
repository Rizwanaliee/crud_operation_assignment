def normalize_name(name: str) -> str:
    """Lowercase, strip and collapse spaces into hyphens."""
    return "-".join(name.lower().strip().split())

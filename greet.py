def greet(name: str) -> str:
    """Return a greeting for the given name."""
    if not name or not name.strip():
        raise ValueError("name must not be empty")
    return f"Hello, {name.strip()}!"


def farewell(name: str) -> str:
    """Return a farewell for the given name."""
    if not name or not name.strip():
        raise ValueError("name must not be empty")
    return f"Goodbye, {name.strip()}!"

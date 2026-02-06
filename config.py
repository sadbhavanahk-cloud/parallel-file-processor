import os


def get_max_workers() -> int:
    """
    Load worker count from environment variable.

    Demonstrates production-style configuration
    (no hardcoded values).
    """
    return int(os.getenv("MAX_WORKERS", "8"))


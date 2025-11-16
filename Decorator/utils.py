"""Utility module - provides common utilities."""

from typing import Any, Tuple


def make_key(args, kwargs) -> Tuple:
    """Create a hashable cache key from args/kwargs."""
    return args, tuple(sorted(kwargs.items()))

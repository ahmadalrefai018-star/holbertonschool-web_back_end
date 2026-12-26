
#!/usr/bin/env python3
"""Module containing a helper function for pagination."""

from typing import Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """Return the start and end indexes for the requested page."""
    return ((page - 1) * page_size, page * page_size)

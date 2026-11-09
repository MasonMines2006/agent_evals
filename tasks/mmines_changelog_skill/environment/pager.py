def page_count(total_items, page_size):
    """Return how many pages are needed to show total_items, page_size at a time."""
    if page_size <= 0:
        raise ValueError("page_size must be positive")
    return (total_items + page_size - 1) // page_size

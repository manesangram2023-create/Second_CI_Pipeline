"""Program 36: Find the most frequent element in a list."""


def most_frequent(items):
    """Return the element that appears most often in items; raise ValueError if empty."""
    if not items:
        raise ValueError("List must not be empty")

    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1

    best_item = items[0]
    best_count = counts[best_item]
    for item in items[1:]:
        if counts[item] > best_count:
            best_item = item
            best_count = counts[item]
    return best_item


if __name__ == "__main__":
    print("Most frequent:", most_frequent([1, 3, 2, 3, 4, 3]))

"""Program 34: Check whether a list is sorted in ascending order."""


def is_sorted(items):
    """Return True if items is sorted in ascending order, False otherwise."""
    for i in range(len(items) - 1):
        if items[i] > items[i + 1]:
            return False
    return True


if __name__ == "__main__":
    print("Sorted:", is_sorted([1, 2, 3, 4]))

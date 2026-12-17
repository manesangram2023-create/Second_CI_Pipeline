"""Program 35: Move all zeros in a list to the end."""


def move_zeros(numbers):
    """Return a new list with all zeros moved to the end, preserving order."""
    non_zeros = [x for x in numbers if x != 0]
    zeros = [0] * (len(numbers) - len(non_zeros))
    return non_zeros + zeros


if __name__ == "__main__":
    print("Moved:", move_zeros([0, 1, 0, 3, 12]))

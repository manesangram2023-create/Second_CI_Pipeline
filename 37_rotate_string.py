"""Program 37: Rotate a string to the right by k positions."""


def rotate_string(text, k):
    """Return text rotated right by k positions (negative k rotates left)."""
    if not text:
        return ""
    shift = k % len(text)
    if shift == 0:
        return text
    return text[-shift:] + text[:-shift]


if __name__ == "__main__":
    print("Rotated:", rotate_string("abcdef", 2))

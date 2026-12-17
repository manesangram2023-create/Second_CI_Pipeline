"""Program 31: Check whether a string is a pangram."""

import string


def is_pangram(text):
    """Return True if text contains every letter of the English alphabet."""
    letters_found = set()
    for ch in text.lower():
        if "a" <= ch <= "z":
            letters_found.add(ch)
    return len(letters_found) == len(string.ascii_lowercase)


if __name__ == "__main__":
    s = input("Enter a sentence: ")
    print("Pangram:", is_pangram(s))

"""Program 38: Find the missing number in 0..n using XOR."""


def find_missing_number(numbers):
    """Given n distinct numbers from 0..n, return the single missing number using XOR."""
    xor_all = 0
    n = len(numbers)
    for i in range(n + 1):
        xor_all ^= i
    for num in numbers:
        xor_all ^= num
    return xor_all


if __name__ == "__main__":
    print("Missing:", find_missing_number([3, 0, 1]))

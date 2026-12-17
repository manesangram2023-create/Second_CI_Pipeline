"""Program 40: Find the Greatest Common Divisor (GCD) of two integers."""


def find_gcd(a, b):
    """Return the non-negative greatest common divisor of a and b."""
    x = abs(a)
    y = abs(b)
    while y != 0:
        x, y = y, x % y
    return x


if __name__ == "__main__":
    print("GCD:", find_gcd(48, 18))

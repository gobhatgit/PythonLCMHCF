"""Console program to compute HCF (GCD) and LCM for two integers."""


def get_integer(prompt: str) -> int:
    """Prompt until the user enters a valid integer."""
    while True:
        raw_value = input(prompt).strip()
        try:
            return int(raw_value)
        except ValueError:
            print("Please enter a valid integer.")


def compute_hcf(a: int, b: int) -> int:
    """Compute HCF using Euclidean algorithm on absolute values."""
    x, y = abs(a), abs(b)

    while y != 0:
        x, y = y, x % y

    return x


def compute_lcm(a: int, b: int, hcf: int) -> int:
    """Compute LCM using the relationship: LCM * HCF = |a * b|."""
    if a == 0 or b == 0:
        return 0

    return abs(a * b) // hcf


def main() -> None:
    """Run the console interaction and show results."""
    print("LCM & HCF Calculator")
    print("Enter two integers to compute their HCF and LCM.")

    first_number = get_integer("Enter first number: ")
    second_number = get_integer("Enter second number: ")

    hcf_value = compute_hcf(first_number, second_number)
    lcm_value = compute_lcm(first_number, second_number, hcf_value)

    print("\nResults")
    print(f"Numbers: {first_number}, {second_number}")
    print(f"HCF: {hcf_value}")
    print(f"LCM: {lcm_value}")

    if first_number == 0 and second_number == 0:
        print(
            "Note: HCF for (0, 0) is mathematically undefined; "
            "displayed as 0 by program convention."
        )


if __name__ == "__main__":
    main()

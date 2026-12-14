"""Simple Interest Calculator - reference implementation."""


def simple_interest(principal: float, rate: float, years: float) -> float:
    """Return the simple interest for a principal, annual rate (%) and time in years."""
    return (principal * rate * years) / 100


def total_amount(principal: float, rate: float, years: float) -> float:
    """Return the principal plus simple interest."""
    return principal + simple_interest(principal, rate, years)


if __name__ == "__main__":
    p = 1000.0   # principal
    r = 5.0      # annual rate in percent
    t = 3.0      # time in years

    interest = simple_interest(p, r, t)
    print(f"Simple Interest: {interest:.2f}")
    print(f"Total Amount:    {total_amount(p, r, t):.2f}")

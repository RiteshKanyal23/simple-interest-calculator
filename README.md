# Simple Interest Calculator

A lightweight, easy-to-understand guide and reference implementation for calculating **simple interest**.

## What is Simple Interest?

Simple interest is a quick method of calculating the interest charged on a loan or earned on an investment. Unlike compound interest, simple interest is calculated **only on the original principal amount** — interest is never added to the principal for subsequent periods.

## Formula

```
SI = P × R × T

A  = P + SI
```

Where:

| Symbol | Meaning |
|--------|---------|
| `SI`   | Simple Interest |
| `P`    | Principal amount (the initial sum of money) |
| `R`    | Annual interest rate (as a decimal, e.g. 5% = 0.05) |
| `T`    | Time period in years |
| `A`    | Total amount (principal + interest) |

If the rate is given as a percentage, use:

```
SI = (P × R% × T) / 100
```

## Worked Example

Suppose you deposit **$1,000** at an annual interest rate of **5%** for **3 years**:

```
SI = (1000 × 5 × 3) / 100 = 150
A  = 1000 + 150 = 1150
```

- **Interest earned:** $150
- **Total amount after 3 years:** $1,150

## Reference Implementation (Python)

```python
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
```

### Output

```
Simple Interest: 150.00
Total Amount:    1150.00
```

## Features

- Clear explanation of the simple interest concept
- Formula with a variable reference table
- Step-by-step worked example
- Ready-to-run Python reference implementation
- Works for any principal, rate, and time period

## How to Use

1. Clone the repository:

   ```bash
   git clone https://github.com/RiteshKanyal23/simple-interest-calculator.git
   cd simple-interest-calculator
   ```

2. Run the example:

   ```bash
   python simple_interest.py
   ```

## Use Cases

- Calculating interest on short-term loans
- Estimating returns on fixed-deposit savings
- Educational tool for learning basic finance and mathematics

## License

This project is open source and available for educational purposes.

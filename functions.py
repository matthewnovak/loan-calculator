"""
-------------------------------------------------------
Monthly Payment Calculator: Functions Document
-------------------------------------------------------
Author:  Matthew Novak
ID:      261003734
Email:   nova3734@mylaurier.ca
__updated__ = "2026-12-21"
-------------------------------------------------------
"""

from pathlib import Path

# Constants
MONTHS = 12
DATA_FILE = Path(__file__).parent / "data.txt"


def interest_rate(annual_interest_rate: float) -> float:
    """Calculates monthly effective interest rate from annual rate (e.g., 0.05 for 5%)."""
    return annual_interest_rate / MONTHS


def find_monthly_pmt(principal_amount: float, pmt_periods: int, rate: float) -> float:
    """Uses Present Value, Ordinary Annuity formula to calculate Monthly Payments."""
    if rate == 0:
        return principal_amount / pmt_periods
    return principal_amount * (rate / (1 - (1 + rate) ** (-pmt_periods)))


def calculate_payment_iterations(
    principal_amount: float,
    monthly_pmts: float,
    pmt_periods: int,
    name: str,
    rate: float,
) -> list[dict]:
    """Generates the amortization schedule, writes data.txt, and returns rows for the GUI."""
    month = 0
    balance = principal_amount
    schedule = []

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        file.write("-" * 76 + "\n")
        file.write(f"Name: {name}\n")
        file.write(
            f"Principal Amount: ${principal_amount:.2f}   "
            f"Monthly Payment: ${monthly_pmts:.2f}   "
            f"Payment Periods:{pmt_periods}\n"
        )
        file.write("-" * 76 + "\n")
        file.write("Month:     Principal Paid($):      Remaining Balance($):\n")

        while balance > 0 and month < pmt_periods:
            month += 1
            interest = balance * rate
            principal_paid = monthly_pmts - interest
            balance -= principal_paid

            if balance < 0:
                balance = 0.00

            file.write(f"{month}  {principal_paid:>15.2f}    {balance:>20.2f}\n")

            schedule.append({
                "month": month,
                "interest_paid": round(interest, 2),
                "principal_paid": round(principal_paid, 2),
                "remaining_balance": round(balance, 2),
            })

        file.write("-" * 76 + "\n")

    return schedule

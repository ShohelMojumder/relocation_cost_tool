from decimal import Decimal

ZERO = Decimal("0")
PENNY = Decimal("0.01")


def calculate_uk_income_tax(taxable_pay_before_tax):
    """Simplified England employment income tax, 2026/27 rates."""
    income = max(ZERO, taxable_pay_before_tax)
    allowance = Decimal("12570")
    if income > Decimal("100000"):
        allowance = max(ZERO, allowance - (income - Decimal("100000")) / 2)
    taxable = max(ZERO, income - allowance)
    basic = min(taxable, Decimal("37700"))
    higher = min(max(ZERO, taxable - Decimal("37700")), Decimal("87440"))
    additional = max(ZERO, taxable - Decimal("125140"))
    return (basic * Decimal("0.20") + higher * Decimal("0.40")
            + additional * Decimal("0.45"))


def calculate_employer_tax_gross_up(net_home_pay_gbp, taxable_cash_allowances_gbp,
                                    taxable_benefits_gbp):
    """Solve T = UKTax(net home pay + taxable cash + benefits + T)."""
    starting_income = net_home_pay_gbp + taxable_cash_allowances_gbp + taxable_benefits_gbp
    tax = ZERO
    for _ in range(500):
        updated = calculate_uk_income_tax(starting_income + tax).quantize(PENNY)
        if updated == tax:
            return {"starting_taxable_income": starting_income,
                    "employer_paid_tax": tax,
                    "taxable_income_after_gross_up": starting_income + tax}
        tax = updated
    raise ValueError("UK tax gross-up did not converge.")

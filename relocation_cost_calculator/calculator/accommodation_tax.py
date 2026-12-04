from decimal import Decimal


def calculate_accommodation_benefit(monthly_rent_gbp, annual_value_gbp,
                                    employee_contribution_gbp=Decimal("0")):
    """Basic accommodation benefit: greater of rent paid by provider or annual value."""
    employer_rent = monthly_rent_gbp * Decimal("12")
    gross_value = max(employer_rent, annual_value_gbp)
    taxable = max(Decimal("0"), gross_value - employee_contribution_gbp)
    return {"employer_annual_rent": employer_rent,
            "annual_value": annual_value_gbp,
            "taxable_accommodation_benefit": taxable}

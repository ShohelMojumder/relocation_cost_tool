
from decimal import Decimal

from .relocation_tax import calculate_relocation_tax_treatment
from .accommodation_tax import calculate_accommodation_benefit
from .uk_tax import calculate_employer_tax_gross_up


def calculate_assignment_uk_tax(
    salary_and_bonus_gbp,
    taxable_cash_allowances_gbp,
    monthly_rent_gbp,
    annual_value_gbp,
    moving_costs_gbp,
    temporary_housing_gbp,
    temporary_housing_qualifies,
):
    """
    Combine accommodation, relocation and UK income-tax
    calculations for one assignment year.
    """

    # 1. Calculate the relocation expense tax treatment.
    relocation = calculate_relocation_tax_treatment(
        moving_costs_gbp=moving_costs_gbp,
        temporary_housing_gbp=temporary_housing_gbp,
        temporary_housing_qualifies=temporary_housing_qualifies,
    )

    # 2. Calculate the accommodation taxable benefit.
    accommodation = calculate_accommodation_benefit(
        monthly_rent_gbp=monthly_rent_gbp,
        annual_value_gbp=annual_value_gbp,
    )

    # 3. Combine all taxable benefits.
    total_taxable_benefits = (
        relocation["total_taxable_benefits"]
        + accommodation["taxable_accommodation_benefit"]
    )

    # 4. Calculate the employer-paid UK income tax.
    tax = calculate_employer_tax_gross_up(
        salary_and_bonus_gbp=salary_and_bonus_gbp,
        taxable_cash_allowances_gbp=taxable_cash_allowances_gbp,
        taxable_benefits_gbp=total_taxable_benefits,
    )

    return {
        "relocation": relocation,
        "accommodation": accommodation,
        "total_taxable_benefits": total_taxable_benefits,
        "uk_tax": tax,
    }

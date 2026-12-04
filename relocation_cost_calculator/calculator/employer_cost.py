
from decimal import Decimal


def calculate_direct_employer_cost(
    salary_and_bonus_gbp,
    cash_relocation_allowance_gbp,
    monthly_housing_gbp,
    moving_costs_gbp,
    temporary_housing_gbp,
    employer_paid_uk_tax_gbp,
):
    """
    Calculate direct employer costs for one assignment year.

    This excludes employer social security contributions,
    which will be added separately.
    """

    annual_housing_cost = monthly_housing_gbp * Decimal("12")

    direct_costs = (
        salary_and_bonus_gbp
        + cash_relocation_allowance_gbp
        + annual_housing_cost
        + moving_costs_gbp
        + temporary_housing_gbp
    )

    total_employer_cost = (
        direct_costs + employer_paid_uk_tax_gbp
    )

    return {
        "salary_and_bonus": salary_and_bonus_gbp,
        "cash_relocation_allowance": cash_relocation_allowance_gbp,
        "annual_housing_cost": annual_housing_cost,
        "moving_costs": moving_costs_gbp,
        "temporary_housing": temporary_housing_gbp,
        "direct_employer_cost": direct_costs,
        "employer_paid_uk_tax": employer_paid_uk_tax_gbp,
        "total_employer_cost_before_social_security": (
            total_employer_cost
        ),
    }

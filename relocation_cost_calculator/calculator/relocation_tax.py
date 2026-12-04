from decimal import Decimal


def calculate_relocation_tax_treatment(moving_costs_gbp, temporary_housing_gbp,
                                       temporary_housing_qualifies=True,
                                       exemption_limit=Decimal("8000")):
    """Estimate taxable relocation benefits, subject to HMRC qualifying conditions."""
    qualifying = moving_costs_gbp
    non_qualifying_temporary = Decimal("0")
    if temporary_housing_qualifies:
        qualifying += temporary_housing_gbp
    else:
        non_qualifying_temporary = temporary_housing_gbp
    exempt = min(qualifying, exemption_limit)
    taxable_excess = max(Decimal("0"), qualifying - exemption_limit)
    taxable_benefits = taxable_excess + non_qualifying_temporary
    return {
        "qualifying_costs": qualifying,
        "exempt_costs": exempt,
        "taxable_excess_qualifying_costs": taxable_excess,
        "non_qualifying_temporary_housing": non_qualifying_temporary,
        "total_taxable_benefits": taxable_benefits,
    }

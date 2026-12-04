from decimal import Decimal
from .uk_tax import calculate_employer_tax_gross_up
from .relocation_tax import calculate_relocation_tax_treatment
from .accommodation_tax import calculate_accommodation_benefit
from .social_security import (calculate_swiss_social_security_contributions,
                              determine_social_security_system)


def calculate_assignment_year(*, salary_chf, bonus_chf, cash_allowance_chf,
                               monthly_rent_gbp, moving_costs_gbp,
                               temporary_housing_gbp, exchange_rate,
                               hypothetical_swiss_tax_chf,
                               annual_accommodation_value_gbp=Decimal("0"),
                               temporary_housing_qualifies=True,
                               swiss_coverage=True):
    """Tax-equalisation estimate for one full assignment year.

    Net home pay = gross home salary/bonus less hypothetical Swiss income tax
    and employee AHV/IV/EO + ALV. Employer-paid UK tax is grossed up iteratively.
    """
    home_pay_chf = salary_chf + bonus_chf
    home_pay_gbp = home_pay_chf / exchange_rate

    # Hypothetical employee social security is based on home salary and bonus,
    # not the one-off assignment cash allowance.
    hypothetical_social = calculate_swiss_social_security_contributions(home_pay_chf)
    hypothetical_tax_gbp = hypothetical_swiss_tax_chf / exchange_rate
    hypothetical_social_gbp = hypothetical_social["employee_contribution"] / exchange_rate
    net_home_pay_gbp = home_pay_gbp - hypothetical_tax_gbp - hypothetical_social_gbp

    relocation = calculate_relocation_tax_treatment(
        moving_costs_gbp, temporary_housing_gbp, temporary_housing_qualifies)
    accommodation = calculate_accommodation_benefit(
        monthly_rent_gbp, annual_accommodation_value_gbp)
    taxable_benefits = (relocation["total_taxable_benefits"]
                        + accommodation["taxable_accommodation_benefit"])
    cash_allowance_gbp = cash_allowance_chf / exchange_rate
    tax = calculate_employer_tax_gross_up(
        net_home_pay_gbp, cash_allowance_gbp, taxable_benefits)

    # Employer's actual Swiss contributions apply to remuneration including
    # the one-off cash allowance in Year 1. BVG, accident insurance and cantonal
    # family allowance contributions are outside this simplified estimate.
    actual_remuneration_chf = home_pay_chf + cash_allowance_chf
    swiss_employer_social = calculate_swiss_social_security_contributions(actual_remuneration_chf)

    social_decision = determine_social_security_system(
        24, True, True, swiss_coverage)
    swiss_employer_social_gbp = (
        swiss_employer_social["employer_contribution"] / exchange_rate
        if not social_decision["uk_national_insurance"] else Decimal("0")
    )
    uk_employer_nic = Decimal("0")
    uk_class_1a = Decimal("0")
    if social_decision["uk_national_insurance"]:
        # Simplified 2026/27 employer NI fallback: 15% above £5,000.
        payroll = home_pay_gbp + cash_allowance_gbp
        uk_employer_nic = max(Decimal("0"), payroll - Decimal("5000")) * Decimal("0.15")
        uk_class_1a = taxable_benefits * Decimal("0.15")

    annual_housing = monthly_rent_gbp * Decimal("12")
    direct_costs = (home_pay_gbp + cash_allowance_gbp + annual_housing
                    + moving_costs_gbp + temporary_housing_gbp)
    host_charges = tax["employer_paid_tax"] + swiss_employer_social_gbp + uk_employer_nic + uk_class_1a
    total = direct_costs + host_charges - hypothetical_tax_gbp - hypothetical_social_gbp

    return {
        "home_pay_gbp": home_pay_gbp,
        "net_home_pay_gbp": net_home_pay_gbp,
        "hypothetical_swiss_tax_gbp": hypothetical_tax_gbp,
        "hypothetical_swiss_social_gbp": hypothetical_social_gbp,
        "hypothetical_swiss_social_chf": hypothetical_social["employee_contribution"],
        "cash_allowance_gbp": cash_allowance_gbp,
        "annual_housing_gbp": annual_housing,
        "moving_costs_gbp": moving_costs_gbp,
        "temporary_housing_gbp": temporary_housing_gbp,
        "taxable_relocation_benefits_gbp": relocation["total_taxable_benefits"],
        "taxable_accommodation_benefit_gbp": accommodation["taxable_accommodation_benefit"],
        "taxable_benefits_gbp": taxable_benefits,
        "gross_up_starting_income_gbp": tax["starting_taxable_income"],
        "employer_paid_uk_tax_gbp": tax["employer_paid_tax"],
        "swiss_employer_social_chf": swiss_employer_social["employer_contribution"],
        "swiss_employer_social_gbp": swiss_employer_social_gbp,
        "uk_employer_nic_gbp": uk_employer_nic,
        "uk_class_1a_nic_gbp": uk_class_1a,
        "direct_employer_cost_gbp": direct_costs,
        "total_employer_cost_gbp": total,
        "multiple_of_home_pay": total / home_pay_gbp if home_pay_gbp else Decimal("0"),
        "social_security_country": social_decision["country"],
        "social_security_reason": social_decision["reason"],
        "relocation_tax_details": relocation,
    }


def calculate_two_year_assignment(data):
    common = {
        "salary_chf": data["annual_salary"],
        "bonus_chf": data["annual_bonus"],
        "monthly_rent_gbp": data["monthly_housing"],
        "exchange_rate": data["exchange_rate"],
        "annual_accommodation_value_gbp": data["annual_accommodation_value"],
        "temporary_housing_qualifies": data["temporary_housing_qualifies"],
        "swiss_coverage": data["swiss_certificate_confirmed"],
    }
    year_1 = calculate_assignment_year(
        **common, cash_allowance_chf=data["relocation_allowance"],
        moving_costs_gbp=data["moving_costs"],
        temporary_housing_gbp=data["temporary_housing"],
        hypothetical_swiss_tax_chf=data["hypothetical_swiss_tax_year_1"],
    )
    year_2 = calculate_assignment_year(
        **common, cash_allowance_chf=Decimal("0"),
        moving_costs_gbp=Decimal("0"), temporary_housing_gbp=Decimal("0"),
        hypothetical_swiss_tax_chf=data["hypothetical_swiss_tax_year_2"],
    )
    return {"year_1": year_1, "year_2": year_2,
            "total_two_year_cost_gbp": year_1["total_employer_cost_gbp"] + year_2["total_employer_cost_gbp"]}

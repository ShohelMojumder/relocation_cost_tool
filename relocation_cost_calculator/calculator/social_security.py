from decimal import Decimal


def determine_social_security_system(posting_duration_months, swiss_employer,
                                    swiss_employment_continues, valid_swiss_certificate):
    """Apply the assumed UK-Switzerland detached-worker test; certificate is essential."""
    if (posting_duration_months <= 24 and swiss_employer
            and swiss_employment_continues and valid_swiss_certificate):
        return {"country": "Switzerland", "uk_national_insurance": False,
                "reason": ("Swiss coverage is assumed under the temporary posting rules, "
                           "subject to the Swiss employer remaining the employer and a valid certificate.")}
    return {"country": "United Kingdom", "uk_national_insurance": True,
            "reason": "The Swiss detached-worker conditions/certificate are not established."}


def calculate_swiss_social_security_contributions(annual_remuneration_chf,
                                                   alv_salary_ceiling=Decimal("148200"),
                                                   ahv_iv_eo_rate=Decimal("0.053"),
                                                   alv_rate=Decimal("0.011")):
    """2026 AHV/IV/EO and ALV employee or employer share; BVG excluded."""
    ahv_iv_eo = annual_remuneration_chf * ahv_iv_eo_rate
    alv = min(annual_remuneration_chf, alv_salary_ceiling) * alv_rate
    total = ahv_iv_eo + alv
    return {"employer_contribution": total, "employee_contribution": total,
            "ahv_iv_eo": ahv_iv_eo, "alv": alv}

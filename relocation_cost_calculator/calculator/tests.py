from decimal import Decimal
from django.test import TestCase
from django.urls import reverse
from .uk_tax import calculate_uk_income_tax, calculate_employer_tax_gross_up
from .social_security import calculate_swiss_social_security_contributions, determine_social_security_system
from .relocation_tax import calculate_relocation_tax_treatment
from .calculations import calculate_two_year_assignment


class CalculationTests(TestCase):
    def test_uk_tax_personal_allowance_and_bands(self):
        self.assertEqual(calculate_uk_income_tax(Decimal("12570")), Decimal("0.00"))
        self.assertEqual(calculate_uk_income_tax(Decimal("50270")), Decimal("7540.00"))

    def test_tax_gross_up_satisfies_equation(self):
        result = calculate_employer_tax_gross_up(Decimal("80000"), Decimal("0"), Decimal("10000"))
        expected = calculate_uk_income_tax(Decimal("90000") + result["employer_paid_tax"]).quantize(Decimal("0.01"))
        self.assertEqual(result["employer_paid_tax"], expected)

    def test_swiss_social_security_2026(self):
        result = calculate_swiss_social_security_contributions(Decimal("175000"))
        self.assertEqual(result["employer_contribution"], Decimal("10905.200"))
        self.assertEqual(result["employee_contribution"], Decimal("10905.200"))

    def test_relocation_exemption(self):
        result = calculate_relocation_tax_treatment(Decimal("6000"), Decimal("4000"), True)
        self.assertEqual(result["exempt_costs"], Decimal("8000"))
        self.assertEqual(result["total_taxable_benefits"], Decimal("2000"))

    def test_social_security_requires_certificate(self):
        result = determine_social_security_system(24, True, True, False)
        self.assertEqual(result["country"], "United Kingdom")

    def test_calculator_get_and_post(self):
        self.assertEqual(self.client.get(reverse("home")).status_code, 200)
        payload = {
            "annual_salary": "150000", "annual_bonus": "20000",
            "monthly_housing": "3000", "relocation_allowance": "5000",
            "moving_costs": "6000", "temporary_housing": "4000",
            "exchange_rate": "1.10", "hypothetical_swiss_tax_year_1": "31167",
            "hypothetical_swiss_tax_year_2": "29578", "annual_accommodation_value": "0",
            "temporary_housing_qualifies": "on", "swiss_certificate_confirmed": "on",
        }
        response = self.client.post(reverse("home"), payload)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Total two-year employer cost")
        self.assertIn("total_two_year_cost_gbp", response.context["results"])

    def test_invalid_input_shows_form_error_not_server_error(self):
        response = self.client.post(reverse("home"), {"annual_salary": "not-a-number"})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["form"].errors)


    def test_tax_equalisation_uses_net_home_pay_and_both_years(self):
        data = {
            "annual_salary": Decimal("150000"),
            "annual_bonus": Decimal("20000"),
            "monthly_housing": Decimal("3000"),
            "relocation_allowance": Decimal("5000"),
            "moving_costs": Decimal("6000"),
            "temporary_housing": Decimal("4000"),
            "exchange_rate": Decimal("1.10"),
            "hypothetical_swiss_tax_year_1": Decimal("29578"),
            "hypothetical_swiss_tax_year_2": Decimal("29578"),
            "annual_accommodation_value": Decimal("0"),
            "temporary_housing_qualifies": True,
            "swiss_certificate_confirmed": True,
        }
        result = calculate_two_year_assignment(data)
        self.assertGreater(result["year_1"]["employer_paid_uk_tax_gbp"], Decimal("0"))
        self.assertEqual(result["year_1"]["taxable_relocation_benefits_gbp"], Decimal("2000"))
        self.assertEqual(result["year_1"]["social_security_country"], "Switzerland")
        self.assertGreater(result["total_two_year_cost_gbp"], Decimal("0"))

    def test_immigration_page(self):
        response = self.client.get(reverse("immigration:overview"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Senior or Specialist Worker")

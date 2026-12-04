from decimal import Decimal
from django import forms


class RelocationCostForm(forms.Form):
    annual_salary = forms.DecimalField(
        label="Annual base salary (CHF)", initial=Decimal("150000"),
        min_value=0, decimal_places=2, max_digits=12,
    )
    annual_bonus = forms.DecimalField(
        label="Annual bonus (CHF)", initial=Decimal("20000"),
        min_value=0, decimal_places=2, max_digits=12,
    )
    monthly_housing = forms.DecimalField(
        label="Monthly London rent paid by employer (£)", initial=Decimal("3000"),
        min_value=0, decimal_places=2, max_digits=12,
    )
    relocation_allowance = forms.DecimalField(
        label="Cash relocation allowance, Year 1 only (CHF)", initial=Decimal("5000"),
        min_value=0, decimal_places=2, max_digits=12,
    )
    moving_costs = forms.DecimalField(
        label="Moving costs, Year 1 only (£)", initial=Decimal("6000"),
        min_value=0, decimal_places=2, max_digits=12,
    )
    temporary_housing = forms.DecimalField(
        label="Temporary housing, Year 1 only (£)", initial=Decimal("4000"),
        min_value=0, decimal_places=2, max_digits=12,
    )
    exchange_rate = forms.DecimalField(
        label="Exchange rate (£1 = CHF)", initial=Decimal("1.10"),
        min_value=Decimal("0.0001"), decimal_places=4, max_digits=10,
    )
    hypothetical_swiss_tax_year_1 = forms.DecimalField(
        label="Hypothetical Swiss income tax, Year 1 (CHF)", initial=Decimal("29578"),
        min_value=0, decimal_places=2, max_digits=12,
        help_text="Default is the Zurich 2026 estimate on CHF 170,000 salary plus bonus. Replace if your FTA calculation differs.",
    )
    hypothetical_swiss_tax_year_2 = forms.DecimalField(
        label="Hypothetical Swiss income tax, Year 2 (CHF)", initial=Decimal("29578"),
        min_value=0, decimal_places=2, max_digits=12,
        help_text="Default is the supplied Zurich 2026 estimate. Replace if your FTA calculation differs.",
    )
    annual_accommodation_value = forms.DecimalField(
        label="Annual value of London accommodation (£, if known)", initial=Decimal("0"),
        min_value=0, decimal_places=2, max_digits=12,
        help_text="Enter the HMRC annual value if known. Zero means the model assumes the £36,000 annual rent is higher.",
    )
    temporary_housing_qualifies = forms.BooleanField(
        label="Assume the first 4 weeks' serviced apartment qualifies as temporary relocation accommodation",
        initial=True, required=False,
        help_text="Only tick if the employee intends to move into permanent accommodation and HMRC's conditions are met.",
    )
    swiss_certificate_confirmed = forms.BooleanField(
        label="Assume Swiss social-security coverage is confirmed by a valid certificate",
        initial=True, required=False,
        help_text="This is a key assumption, not an automatic consequence of a 24-month assignment.",
    )

# Switzerland to UK Relocation Cost Calculator

A small Django application for a two-year Switzerland-to-UK assignment. It provides a cost estimate and a separate UK immigration information page.

## Requirements
- Python 3.11 or later (tested design target: Python 3.13)
- pip

## Install and run on Windows (PowerShell)

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ for the cost calculator and http://127.0.0.1:8000/immigration/ for immigration information. The form is pre-filled with the assignment's test-case values; click **Calculate two-year cost** without changing them to see the example estimate.

## Run tests

```powershell
python manage.py test
python manage.py check
```

## Calculation method and assumptions

The calculator follows the candidate pack's tax-equalisation description:

1. Gross home pay is salary plus bonus.
2. Hypothetical Swiss income tax and employee AHV/IV/EO and ALV are deducted to derive net home pay.
3. Taxable assignment cash and benefits are added to net home pay.
4. Employer-paid UK income tax is grossed up iteratively using `T = UKTax(I + T)`.
5. Employer social-security contributions and other employer costs are added; hypothetical home-country tax and employee social-security deductions are subtracted.

The default hypothetical Swiss income-tax figures are CHF 29,578 for both years, from the supplied Zurich calculator outputs. The Year 1 figure is based on the same CHF 170,000 base salary plus bonus as Year 2; the one-off relocation allowance is an assignment benefit, not hypothetical home pay. The result uses additional assumptions (age 35 and CHF 0 net wealth) not specified in the assignment. Both years use the Swiss calculator's 2026 year. The figures are editable in the form.

The model assumes that the employee's Swiss employment continues and that a valid Swiss certificate of coverage is obtained for a 24-month posting. If the UK subsidiary becomes the legal employer or the certificate is not issued, the social-security treatment changes. A UK payroll arrangement alone does not settle that question. The code includes a simplified UK employer NIC fallback if the certificate box is unticked.

The model assumes that the £6,000 moving costs and the £4,000 temporary serviced apartment meet qualifying relocation conditions when the relevant checkbox is selected. The combined £10,000 qualifying costs produce £2,000 taxable excess under the £8,000 exemption. If temporary housing does not qualify, the form can be unticked and the full £4,000 is treated as taxable.

Employer-provided accommodation is modelled using the greater of annual rent paid (£36,000) and the annual value entered. The assignment does not provide the property's annual value or acquisition cost; additional accommodation charges, if applicable, need separate review.

The brief instructs use of 2026/27 UK income-tax rates for both years. The second year in the dates is 2027/28, so the model intentionally applies 2026/27 rates to Year 2 as an exercise assumption. The Swiss tax calculator's latest available year was 2026 when the figures were entered.

Swiss employer AHV/IV/EO and ALV are estimated at 5.3% of remuneration plus 1.1% of remuneration up to CHF 148,200. The employee share is used as the hypothetical Swiss social-security deduction. BVG is excluded as requested. Cantonal family allowance contributions, accident insurance, pension, other payroll charges and individual tax adjustments are excluded. This is an educational estimate, not tax, legal or immigration advice.

## Official sources

### UK tax and social security
- [HMRC: Employer NIC rates and thresholds 2026/27](https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2026-to-2027)
- [HMRC: Income Tax rates and allowances 2026/27](https://www.gov.uk/government/publications/rates-and-allowances-income-tax/income-tax-rates-and-allowances-current-and-past)
- [HMRC: Relocation costs exempt from reporting](https://www.gov.uk/expenses-and-benefits-relocation/whats-exempt)
- [HMRC: Reporting and paying tax/NIC on relocation costs](https://www.gov.uk/expenses-and-benefits-relocation/what-to-report-and-pay)
- [HMRC: Valuing employer-provided accommodation](https://www.gov.uk/expenses-and-benefits-accommodation/work-out-the-value)
- [HMRC: Social security for workers coming to the UK from Switzerland](https://www.gov.uk/guidance/social-security-contributions-for-workers-coming-to-the-uk-from-the-eea-or-switzerland)
- [Swiss Federal Social Insurance Office: contributions overview](https://www.bsv.admin.ch/en/contributions-overview)
- [Swiss Federal Tax Administration: tax calculator](https://www.estv.admin.ch/en/tax-calculator-calculate-taxes)

### UK immigration
- [Senior or Specialist Worker visa: eligibility](https://www.gov.uk/senior-specialist-worker-visa/eligibility)
- [Senior or Specialist Worker visa: costs](https://www.gov.uk/senior-specialist-worker-visa/how-much-it-costs)
- [Senior or Specialist Worker visa: overview and decision times](https://www.gov.uk/senior-specialist-worker-visa/overview)
- [Sponsor licence: fees and processing time](https://www.gov.uk/uk-visa-sponsorship-employers/apply-for-a-licence)
- [Certificates of Sponsorship and fee](https://www.gov.uk/uk-visa-sponsorship-employers/certificates-of-sponsorship)
- [Immigration Skills Charge](https://www.gov.uk/uk-visa-sponsorship-employers/immigration-skills-charge)
- [Visiting the UK as a Swiss citizen](https://www.gov.uk/guidance/visiting-the-uk-as-an-eu-eea-or-swiss-citizen)
- [Apply for a UK ETA and check current fee](https://www.gov.uk/eta/apply)
- [Before travelling to the UK](https://www.gov.uk/uk-border-control/before-you-leave-for-the-uk)
- [Employer sponsor responsibilities](https://www.gov.uk/uk-visa-sponsorship-employers/your-responsibilities)
- [Right-to-work checks](https://www.gov.uk/check-job-applicant-right-to-work)

Visa fees and processing times can change. The immigration page displays the researched figures as at November 2026 and links to the live official pages for rechecking.

## AI tools used
- ChatGPT: assisted with code review, explaining Django and Python concepts, identifying defects, and locating official government/tax-authority source material. All assumptions and outputs should be independently checked before use.

## Loom demonstration
Add the 5–10 minute Loom URL here after recording. Explain the Django form, calculation functions, tax-equalisation gross-up, tests, and assumptions in your own words.

## GitHub submission checklist
- Use your own original GitHub repository, not a fork.
- Commit your own work in at least five meaningful commits on at least two different days. Do not fabricate commit dates or authorship.
- Do not commit `venv/`, `db.sqlite3`, `.env`, API keys, tokens, passwords or production secrets.
- Add the Loom URL above before submission.

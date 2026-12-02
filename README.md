# Owner-Managed Business Tax Planning Lab

A practical tax planning, scenario modeling, and tax technology validation project

**Author:** Chaitanya Yarlagadda, EA
**Status:** Phase 1 core build complete; QBI limitation correction completed November 2026
**Tax Year:** 2026
**Data:** Fictional and synthetic only
**Purpose:** Independent portfolio and interview preparation project

## 1. Project Overview

The Owner-Managed Business Tax Planning Lab is an independent, hands-on project designed to demonstrate how tax rules, financial information, and analytical modeling can support tax planning decisions for owner-managed businesses.

The project follows a simulated tax planning engagement from initial client intake through scenario analysis, research documentation, recommendation development, implementation tracking, and tax software validation.

The central objective is to build a structured and traceable workflow that connects tax research with numerical projections and practical business decisions.

This is a portfolio simulation, not a professional client engagement. No actual taxpayer information or client tax returns are used.

## 2. Business Scenario

The project evaluates a fictional, owner-managed consulting business (Rivera Consulting LLC, owned by Alex Rivera), first as a sole proprietorship (Schedule C baseline), and compares it against a wholly owned S corporation under two shareholder compensation scenarios.

**Initial modeling assumptions:**

- Business profit before owner compensation and employer payroll taxes: $150,000
- Shareholder ownership: 100%
- Shareholder: full-time working owner
- Filing status: Single, 2026 standard deduction, no other income
- Estimated S corporation payroll and compliance costs: $2,500, treated as a deductible business expense that reduces K-1 income and QBI
- Retirement contributions: excluded from the initial model (see Phase 2)

**Scenarios:**

- Baseline: Sole proprietorship (Schedule C and self-employment tax)
- S Corp Scenario A: $60,000 shareholder W-2 compensation
- S Corp Scenario B: $80,000 shareholder W-2 compensation

**Key Analytical Summary (2026 Federal Baseline):**

| Scenario | SE tax or FICA | QBI deduction | Combined federal tax | Net savings vs. Schedule C (after $2,500 cost) |
|---|---|---|---|---|
| Sole proprietor baseline | $21,194.33 | $24,660.57 | $37,607.62 | n/a |
| S Corp A ($60,000 W-2) | $9,180.00 | $16,582.00 | $28,232.72 | $6,874.90 |
| S Corp B ($80,000 W-2) | $12,240.00 | $12,276.00 | $31,958.96 | $3,148.66 |

Combined federal tax = federal income tax plus SE tax (baseline) or employee and employer FICA (S corp scenarios).

The QBI deduction is the lesser of 20% of qualified business income and 20% of taxable income before the QBI deduction. In the baseline, the taxable income limit applies ($24,660.57 rather than $27,880.57).

Compensation amounts are modeling assumptions only. They are not conclusions about reasonable compensation.

**Key findings:**

- The lower salary produces larger payroll tax savings, but part of the benefit is offset by a smaller QBI deduction, because wages and the employer share of FICA reduce QBI.
- Savings shrink as salary rises; the salary chosen must be supported by reasonable compensation research, not by the tax result.
- State results can differ. For example, California imposes a 1.5% S corporation tax (minimum $800) and does not conform to the federal QBI deduction.

## 3. Project Objectives

- Develop structured tax projection models.
- Compare current and alternative business tax scenarios.
- Identify missing information and documentation requirements.
- Research relevant Internal Revenue Code provisions and Treasury Regulations.
- Document tax assumptions, limitations, and calculation methodology.
- Translate tax rules into testable calculation requirements.
- Validate model outputs against independent calculations.
- Present findings in a clear, reviewable planning report.

## 4. Workstreams

### A. Client Intake and Documentation

- Create a fictional business profile (`01_intake/alex_business_profile.md`).
- Develop an initial client questionnaire and document checklist (`01_intake/client_intake_checklist.md`).
- Identify missing information and follow-up questions.

### B. Tax Research

Research relevant provisions, including:

- IRC §162: Trade or business expenses and reasonable compensation
- IRC §199A: Qualified business income deduction
- IRC §179: Election to expense certain property
- IRC §168: Depreciation
- IRC §§1366 to 1368: S corporation pass-through items, stock basis, and distributions
- IRC §1401 and §164(f): Self-employment tax and the deduction for one-half of SE tax

Research notes (`02_research/`) distinguish statutory authority, Treasury Regulations, IRS guidance, and explicit model assumptions.

### C. Scenario Modeling

Multi-tab spreadsheet projection (`03_model/Alex_2026_Tax_Planning_Model.xlsx`) covering:

- 2026 single-filer inputs and progressive tax brackets
- Schedule C sole proprietor baseline
- S corporation $60,000 vs. $80,000 W-2 compensation comparison
- QBI deduction with both the QBI limit and the taxable income limit applied
- Section 179 vs. 100% bonus depreciation (§168(k)) vs. 5-year MACRS comparison, with the tax effect calculated from the actual brackets
- Built-in model checks (QA-01 to QA-08), including profit split and QBI limitation checks

### D. Tax Planning Report and Implementation Tracking

Simulated advisory report and Q1 to Q4 execution tracker (`04_report/`) covering trade-offs, reasonable compensation risk, state conformity sensitivity, and completion evidence.

### E. Tax Technology and QA

Validation test cases (`05_qa/test_cases_and_expected_results.md`) that translate tax rules into boundary and edge-case tests, and an independent Python check (`05_qa/validate_model.py`) that recalculates key outputs and compares them with expected results derived by hand from the statute. Running the script prints PASS or FAIL for each figure.

The QA log records a model error found during validation: the first version of the model did not apply the QBI taxable income limit, and the Python check initially agreed because it was built from the same logic. Expected results are now derived from the statute first, then compared with both the model and the script.

## 5. Deliverables Status

| Deliverable | Repository Location | Status |
|---|---|---|
| Fictional client profile | `01_intake/alex_business_profile.md` | Complete |
| Client intake checklist and follow-up questions | `01_intake/client_intake_checklist.md` | Complete |
| Primary tax authority and assumptions log | `02_research/authority_and_assumptions_log.md` | Complete |
| S corp reasonable compensation analysis | `02_research/reasonable_compensation_analysis.md` | Complete |
| 4-tab 2026 tax planning and depreciation model | `03_model/Alex_2026_Tax_Planning_Model.xlsx` | Complete (QBI limit corrected, Nov 2026) |
| Executive tax planning report | `04_report/tax_planning_executive_report.md` | Complete |
| Q1 to Q4 implementation tracker | `04_report/quarterly_implementation_tracker.md` | Complete |
| QA test cases and error log | `05_qa/test_cases_and_expected_results.md` | Complete |
| Independent Python validation script | `05_qa/validate_model.py` | Complete |

## 6. Repository Structure

```
owner-managed-business-tax-planning-lab/
├── README.md                                      # Executive overview, scope, and methodology
├── 01_intake/
│   ├── alex_business_profile.md                   # Fictional consulting profile and baseline facts
│   └── client_intake_checklist.md                 # Missing documents and follow-up questions
├── 02_research/
│   ├── authority_and_assumptions_log.md           # IRC §§1401, 162, 199A, 179, 168, 1366 to 1368, and 2026 inputs
│   └── reasonable_compensation_analysis.md        # Duties, time, comparable pay, and missing facts
├── 03_model/
│   └── Alex_2026_Tax_Planning_Model.xlsx          # Multi-tab scenario and projection workbook
├── 04_report/
│   ├── tax_planning_executive_report.md           # Client-ready summary, trade-offs, and risks
│   └── quarterly_implementation_tracker.md        # Q1 to Q4 action items, deadlines, and evidence
└── 05_qa/
    ├── test_cases_and_expected_results.md         # Boundary and edge-case test cases
    └── validate_model.py                          # Python script that independently checks Excel outputs
```

## 7. Methodology and Quality Controls

Every model follows a consistent 8-step workflow:

1. Identify the relevant facts.
2. Separate confirmed information from assumptions.
3. Identify applicable tax authority.
4. Define calculation requirements.
5. Calculate expected results independently.
6. Validate formulas and outputs.
7. Document exceptions and limitations.
8. Present findings for review.

## 8. Phase 2 (Planned)

- Solo 401(k) comparison: sole proprietor vs. S corporation contribution room at each salary
- Stock basis and distributions tab (ordering rules, excess distributions, suspended losses)
- Salary sensitivity table and breakeven salary analysis
- California overlay: 1.5% S corporation tax and state nonconformity with QBI

## 9. Tools and Technologies

- **Microsoft Excel / Google Sheets:** multi-tab scenario modeling and formula validation
- **Python:** independent calculation checks (`validate_model.py`)
- **GitHub:** version control and structured workpaper documentation
- **Primary tax authorities:** Internal Revenue Code, Treasury Regulations, Revenue Rulings, and IRS forms and instructions

## 10. Professional Scope and Disclaimer

This project is independently developed for educational, analytical, and portfolio purposes.

All business profiles, taxpayer information, and financial figures are fictional or synthetic.

The project does not represent paid tax preparation, professional tax planning, or work performed for an actual client.

Tax calculations are preliminary estimates based on stated assumptions. They are not individualized tax advice or filing recommendations.

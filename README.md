# Owner-Managed Business Tax Planning Lab

*A practical tax planning, scenario modelling, and tax technology validation project*

- **Author:** Chaitanya Yarlagadda, EA
- **Status:** Complete (Phase 1 Core Build)
- **Tax Year:** 2026
- **Data:** Fictional and synthetic only
- **Purpose:** Independent portfolio and interview preparation project

---

## 1. Project Overview

The **Owner-Managed Business Tax Planning Lab** is an independent, hands-on project designed to demonstrate how tax rules, financial information, and analytical modelling can support tax planning decisions for owner-managed businesses.

The project follows a simulated tax planning engagement from initial client intake through scenario analysis, research documentation, recommendation development, implementation tracking, and tax software validation.

The central objective is to build a structured and traceable workflow that connects tax research with numerical projections and practical business decisions.

> *This is a portfolio simulation, not a professional client engagement. No actual taxpayer information or client tax returns are used.*

---

## 2. Business Scenario

The project evaluates a fictional, owner-managed consulting business (**Rivera Consulting LLC**) first as a **Sole Proprietorship (Schedule C baseline)** and compares it against a wholly owned **S Corporation** under two shareholder compensation scenarios.

**Initial modelling assumptions:**
* **Business profit before owner compensation and employer payroll taxes:** \$150,000
* **Shareholder ownership:** 100%
* **Shareholder:** Full-time working owner
* **Filing status:** Single
* **Retirement contributions:** Excluded from the initial model
* **Scenarios:**
  1. **Baseline:** Sole Proprietorship (Schedule C / Self-Employment tax)
  2. **S-Corp Scenario A:** \$60,000 shareholder W-2 compensation
  3. **S-Corp Scenario B:** \$80,000 shareholder W-2 compensation

**Key Analytical Summary (2026 Federal Baseline):**
* **Sole Proprietor Baseline:** \$21,194.33 SE tax | \$27,880.57 QBI deduction | **\$37,115.63** combined federal tax.
* **S-Corp Scenario A (\$60,000 W-2):** \$9,180.00 FICA | \$17,082.00 QBI deduction | **\$28,798.66** combined federal tax (**+\$5,816.97** net savings after \$2,500 est. compliance cost).
* **S-Corp Scenario B (\$80,000 W-2):** \$12,240.00 FICA | \$12,776.00 QBI deduction | **\$32,469.38** combined federal tax (**+\$2,146.25** net savings after \$2,500 est. compliance cost).

*Compensation amounts are modelling assumptions only. They are not conclusions about reasonable compensation.*

---

## 3. Project Objectives

1. Develop structured tax projection models.
2. Compare current and alternative business tax scenarios.
3. Identify missing information and documentation requirements.
4. Research relevant Internal Revenue Code provisions and Treasury Regulations.
5. Document tax assumptions, limitations, and calculation methodology.
6. Translate tax rules into testable calculation requirements.
7. Validate model outputs against independent calculations.
8. Present findings in a clear, reviewable planning report.

---

## 4. Workstreams

### A. Client Intake and Documentation
* Create a fictional business profile (`01_intake/alex_business_profile.md`).
* Develop an initial client questionnaire and document checklist (`01_intake/client_intake_checklist.md`).
* Identify missing information and follow-up questions.

### B. Tax Research
Research relevant provisions, including:
* **IRC §162** – Trade or business expenses & reasonable compensation
* **IRC §199A** – Qualified business income deduction
* **IRC §179** – Election to expense certain property
* **IRC §168** – Depreciation
* **IRC §§ 1366–1368** – S-Corporation pass-through items, stock basis, and distributions
* **IRC §1401 & §164(f)** – Self-employment tax and 50% above-the-line deduction

Research notes (`02_research/`) distinguish statutory authority, Treasury Regulations, IRS guidance, and explicit model assumptions.

### C. Scenario Modelling
Multi-tab spreadsheet projection (`03_model/Alex_2026_Tax_Planning_Model.xlsx`) covering:
* 2026 Single-filer inputs and progressive tax brackets
* Schedule C Sole Proprietor baseline
* S-Corporation \$60,000 vs. \$80,000 W-2 compensation sensitivity
* Section 179 vs. 100% Bonus Depreciation (§168(k)) vs. 5-year MACRS comparison

### D. Tax Planning Report & Implementation Tracking
Simulated advisory report and Q1–Q4 execution tracker (`04_report/`) covering trade-offs, reasonable compensation risk, state conformity sensitivity, and completion evidence.

### E. Tax Technology and QA
Automated validation suite (`05_qa/`) translating tax rules into boundary test cases (`test_cases_and_expected_results.md`) and an independent Python verification script (`validate_model.py`).

---

## 5. Deliverables Status

| Deliverable | Repository Location | Status |
| :--- | :--- | :--- |
| Fictional client profile | `01_intake/alex_business_profile.md` | **Complete** |
| Client intake checklist & follow-up questions | `01_intake/client_intake_checklist.md` | **Complete** |
| Primary tax authority & assumptions log | `02_research/authority_and_assumptions_log.md` | **Complete** |
| S-Corp reasonable compensation analysis | `02_research/reasonable_compensation_analysis.md` | **Complete** |
| 4-tab 2026 tax planning & depreciation model | `03_model/Alex_2026_Tax_Planning_Model.xlsx` | **Complete** |
| Executive tax planning report | `04_report/tax_planning_executive_report.md` | **Complete** |
| Q1–Q4 implementation tracker | `04_report/quarterly_implementation_tracker.md` | **Complete** |
| QA test cases & AI error log | `05_qa/test_cases_and_expected_results.md` | **Complete** |
| Independent Python QA validation script | `05_qa/validate_model.py` | **Complete** |

---

## 6. Repository Structure

```text
owner-managed-business-tax-planning-lab/
├── README.md                                      # Executive overview, scope & methodology
├── 01_intake/
│   ├── alex_business_profile.md                   # Fictional consulting profile & baseline facts
│   └── client_intake_checklist.md                 # Missing documents & follow-up questions
├── 02_research/
│   ├── authority_and_assumptions_log.md           # IRC §§ 1401, 162, 199A, 179, 168, 1366–1368 & 2026 inputs
│   └── reasonable_compensation_analysis.md        # Duties, time, comparable pay & missing facts
├── 03_model/
│   └── Alex_2026_Tax_Planning_Model.xlsx          # Multi-tab scenario & projection workbook
├── 04_report/
│   ├── tax_planning_executive_report.md           # Client-ready summary, trade-offs & risks
│   └── quarterly_implementation_tracker.md        # Q1–Q4 action items, deadlines & evidence
└── 05_qa/
    ├── test_cases_and_expected_results.md         # Boundary & edge-case QA test suite
    └── validate_model.py                          # Python script independently verifying Excel outputs
```

---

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

---

## 8. Tools and Technologies

* **Microsoft Excel / Google Sheets** – Multi-tab scenario modelling & formula validation
* **Python** – Independent calculation verification (`validate_model.py`)
* **GitHub** – Version control and structured workpaper documentation
* **Primary Tax Authorities** – Internal Revenue Code, Treasury Regulations, Revenue Rulings, and IRS Forms/Instructions

---

## 9. Professional Scope and Disclaimer

This project is independently developed for educational, analytical, and portfolio purposes.

All business profiles, taxpayer information, and financial figures are fictional or synthetic.

The project does not represent paid tax preparation, professional tax planning, or work performed for an actual client.

Tax calculations are preliminary estimates based on stated assumptions. They are not individualized tax advice or filing recommendations.

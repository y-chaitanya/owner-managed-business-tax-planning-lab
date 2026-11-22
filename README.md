# Owner-Managed Business Tax Planning Lab

*A practical tax planning, scenario modelling, and tax technology validation project*

- **Author:** Chaitanya Yarlagadda, EA
- **Status:** In Progress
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

The project begins with a fictional, owner-managed consulting business evaluated first as a **Sole Proprietorship (Schedule C baseline)** and compared against a wholly owned **S Corporation** under two shareholder compensation scenarios.

**Initial modelling assumptions:**
* **Business profit before owner compensation and employer payroll taxes:** $150,000
* **Shareholder ownership:** 100%
* **Shareholder:** Full-time working owner
* **Filing status:** Single
* **Retirement contributions:** Excluded from the initial model
* **Scenarios:**
  1. **Baseline:** Sole Proprietorship (Schedule C / Self-Employment tax)
  2. **S-Corp Scenario A:** $60,000 shareholder W-2 compensation
  3. **S-Corp Scenario B:** $80,000 shareholder W-2 compensation

**The initial exercise evaluates how entity choice and shareholder compensation affect:**
* Self-employment tax vs. employee and employer payroll taxes
* S corporation ordinary business income
* Shareholder Schedule K-1 income
* Potential Section 199A qualified business income deduction
* Estimated federal income tax
* Combined owner and entity tax costs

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
* Create a fictional business profile.
* Develop an initial client questionnaire.
* Prepare a tax document checklist.
* Identify missing information and follow-up questions.
* Maintain an assumptions and information-gap log.

### B. Tax Research
Research relevant provisions, including:
* **IRC §162** – Trade or business expenses
* **IRC §199A** – Qualified business income deduction
* **IRC §179** – Election to expense certain property
* **IRC §168** – Depreciation
* **IRC §1366** – Pass-through items
* **IRC §1367** – Stock basis adjustments
* **IRC §1368** – Distributions
* **IRC §1401** – Self-employment tax

Research notes will distinguish statutory authority, Treasury Regulations, IRS guidance, and assumptions used in the model.

### C. Scenario Modelling
Build spreadsheet-based projections covering:
* Shareholder compensation alternatives
* Payroll tax calculations
* S corporation ordinary business income
* K-1 income flow-through
* QBI deduction assumptions
* Federal income tax estimates
* Comparative tax outcomes

Future extensions will include entity structure, depreciation, and retirement planning scenarios.

### D. Tax Planning Report
Prepare a simulated planning report containing:
* Business and taxpayer overview
* Current-position assumptions
* Alternative scenarios
* Estimated tax consequences
* Potential benefits and trade-offs
* Information gaps
* Risks and limitations
* Recommended next steps for further review

### E. Implementation Tracking
Develop a tracker to document:
* Proposed planning action
* Supporting information required
* Responsible person
* Target date
* Current status
* Completion evidence

### F. Tax Technology and QA
Translate tax calculations into testable requirements.

The QA workstream will include:
* Calculation test cases
* Expected results
* Independent hand calculations
* Input validation checks
* Defect documentation
* Regression testing
* Model-to-software comparison

---

## 5. Planned Deliverables

| Deliverable | Status |
| :--- | :--- |
| Fictional client profile | Planned |
| Client intake questionnaire | Planned |
| Missing-document tracker | Planned |
| S-Corp compensation model | In progress |
| Tax research and assumptions log | Planned |
| Tax strategy report | Planned |
| Client communication pack | Planned |
| Implementation tracker | Planned |
| Tax software QA test suite | Planned |
| Final project presentation | Planned |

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


## 7. Methodology and Quality Controls

Every model will follow a consistent workflow:

1. Identify the relevant facts.
2. Separate confirmed information from assumptions.
3. Identify applicable tax authority.
4. Define calculation requirements.
5. Calculate expected results independently.
6. Validate formulas and outputs.
7. Document exceptions and limitations.
8. Present findings for review.

The project emphasizes accuracy, traceability, reproducibility, and clear communication.

---

## 8. Tools and Technologies

**Planned tools:**
* **Microsoft Excel / Google Sheets** – Scenario modelling
* **Python** – Calculation validation and automated checks
* **GitHub** – Version control and documentation
* **Tax research resources** – Statutes, regulations, IRS forms, and instructions

---

## 9. Professional Scope and Disclaimer

This project is independently developed for educational, analytical, and portfolio purposes.

All business profiles, taxpayer information, and financial figures are fictional or synthetic.

The project does not represent paid tax preparation, professional tax planning, or work performed for an actual client.

Tax calculations are preliminary estimates based on stated assumptions. They are not individualized tax advice or filing recommendations. Applicable tax law and source authority will be verified as the project develops.

---

**Project Theme:** *Turning tax rules into documented, testable, and explainable planning decisions.*

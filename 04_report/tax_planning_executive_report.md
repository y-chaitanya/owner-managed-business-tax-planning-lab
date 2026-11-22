# 2026 Entity & Tax Planning Executive Report

*Simulated advisory deliverable prepared for supervising strategist review*

- **Client:** Alex Rivera (Fictional) — Rivera Consulting LLC
- **Prepared By:** Chaitanya Yarlagadda, EA (Tax Strategist I Portfolio Simulation)
- **Tax Year:** 2026 | **Filing Status:** Single | **Jurisdiction:** Federal Baseline (State sensitivity noted)
- **Status:** Draft for Lead Strategist Review — *Synthetic data only; not individualized tax advice*

---

## 1. Executive Summary

Rivera Consulting LLC projects **$150,000** in net business profit for 2026 prior to owner compensation and employer payroll taxes. Under its current **Sole Proprietorship (Schedule C)** classification, 100% of net earnings are subject to Self-Employment (SE) tax (**$21,194.33**), resulting in an estimated combined federal tax liability of **$37,115.63** (24.74% effective rate).

Evaluating an **S-Corporation election (Form 2553)** under two illustrative W-2 compensation assumptions—**$60,000 (Scenario A)** and **$80,000 (Scenario B)**—demonstrates meaningful gross payroll tax reductions, partially offset by a smaller Section 199A Qualified Business Income (QBI) deduction and approximately **$2,500** in incremental annual compliance costs.

**Preliminary Analytical Takeaway:** An S-Corporation election shows positive net economic savings under both compensation scenarios at the $150,000 profit level on a federal-only basis, **provided** the chosen W-2 salary is substantiated as reasonable under IRC §162(a)(1) and state-level S-Corp taxes do not erode the margin.

---

## 2. Side-by-Side Scenario Comparison (2026 Federal Baseline)

| Metric | Baseline: Sole Prop (Sch. C) | Scenario A: S-Corp ($60k W-2) | Scenario B: S-Corp ($80k W-2) |
| :--- | :---: | :---: | :---: |
| **Pre-Owner-Comp Business Profit** | $150,000.00 | $150,000.00 | $150,000.00 |
| **Shareholder W-2 Gross Wages** | $0.00 | $60,000.00 | $80,000.00 |
| **Employer FICA Payroll Tax (7.65%)** | $0.00 | $4,590.00 | $6,120.00 |
| **Pass-Through K-1 Ordinary Income** | $150,000.00 | $85,410.00 | $63,880.00 |
| **Total SE Tax / Combined FICA (15.3%)** | **$21,194.33** | **$9,180.00** | **$12,240.00** |
| **Above-the-Line Deduction (50% SE Tax)** | $10,597.16 | $0.00 | $0.00 |
| **Adjusted Gross Income (AGI)** | $139,402.84 | $145,410.00 | $143,880.00 |
| **Standard Deduction (2026 Single)** | $16,100.00 | $16,100.00 | $16,100.00 |
| **Preliminary QBI Deduction (§199A, 20%)** | **$27,880.57** | **$17,082.00** | **$12,776.00** |
| **Federal Taxable Income** | $95,422.27 | $112,228.00 | $115,004.00 |
| **Estimated Federal Ordinary Income Tax** | $15,921.30 | $19,618.66 | $20,229.38 |
| **Combined Federal Tax (Income + Payroll/SE)** | **$37,115.63** | **$28,798.66** | **$32,469.38** |
| **Gross Federal Tax Savings vs. Baseline** | — | **$8,316.97** | **$4,646.25** |
| **Less: Est. Incremental S-Corp Compliance** | $0.00 | ($2,500.00) | ($2,500.00) |
| **Net Federal Economic Benefit** | — | **+$5,816.97** | **+$2,146.25** |

*Note: All figures tie directly to `03_model/Alex_2026_Tax_Planning_Model.xlsx` (Tab `02_SCorp_Comparison`).*

---

## 3. Key Trade-Offs, Risks & Information Gaps

1. **Reasonable Compensation Audit Risk (IRC §162(a)(1) / Rev. Rul. 74-44):**
   * Scenario A ($60,000) yields higher net savings (+$5,816.97), but because Alex generates 100% of consulting revenue personally on a full-time basis, a $60,000 salary carries heightened IRS reclassification risk unless supported by regional market benchmarks and duty allocations. Scenario B ($80,000) offers stronger audit defensibility while still preserving positive net savings (+$2,146.25).
2. **QBI Compression Effect (IRC §199A):**
   * Because shareholder W-2 wages do not count as Qualified Business Income, shifting profit from Schedule C into W-2 wages reduces the 20% QBI deduction—partially offsetting FICA tax savings.
3. **State Conformity & Entity Taxes (Sensitivity):**
   * If Rivera Consulting operates in California, the state imposes a **1.5% S-Corporation net income tax** (minimum **$800/year** franchise tax), which would reduce Scenario B's net savings by ~$1,000–$1,200.
4. **Year-End Capital Equipment Lever (IRC §179 vs. §168(k)):**
   * Per Tab 4 of the model, a $30,000 consulting equipment purchase fully expensed under §179 or 100% bonus depreciation reduces federal ordinary income tax by ~$5,280 (at the 22% marginal bracket after QBI adjustment), though §179 requires sufficient business income and stock basis (§1366(d)).

---

## 4. Recommended Next Steps for Supervising Strategist Review

1. **Substantiate Reasonable Compensation:** Obtain Alex's weekly duty split and BLS metro-area wage benchmarks before finalizing a target W-2 salary between $70,000 and $85,000.
2. **Confirm State Nexus & Election Window:** Verify state of formation/operation and confirm eligibility for a timely **Form 2553** election (or late-election relief under Rev. Proc. 2013-30).
3. **Layer Phase 2 Retirement Modeling:** Evaluate establishing a Solo 401(k) once W-2 compensation is fixed (`SALARY, not SHARE` rule under IRC §401(c)/§415).

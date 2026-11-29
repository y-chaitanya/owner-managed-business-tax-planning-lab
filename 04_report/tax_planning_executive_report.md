# 2026 Entity and Tax Planning Executive Report

*Simulated advisory deliverable prepared for supervising strategist review*

- **Client:** Alex Rivera (fictional), Rivera Consulting LLC
- **Prepared By:** Chaitanya Yarlagadda, EA (Tax Strategist I portfolio simulation)
- **Tax Year:** 2026 | **Filing Status:** Single | **Jurisdiction:** Federal baseline (state sensitivity noted)
- **Status:** Draft for lead strategist review. *Synthetic data only; not individualized tax advice.*

---

## 1. Executive Summary

Rivera Consulting LLC projects **$150,000** in net business profit for 2026 before owner compensation and employer payroll taxes. Under its current **sole proprietorship (Schedule C)** classification, net earnings are subject to self-employment (SE) tax (**$21,194.33**), resulting in an estimated combined federal tax of **$37,607.62** (25.07% of profit).

Evaluating an **S corporation election (Form 2553)** under two illustrative W-2 compensation assumptions, **$60,000 (Scenario A)** and **$80,000 (Scenario B)**, shows meaningful payroll tax reductions, partly offset by a smaller Section 199A qualified business income (QBI) deduction and about **$2,500** in added annual compliance costs.

**Preliminary analytical takeaway:** An S corporation election shows positive net federal savings under both compensation scenarios at the $150,000 profit level, **provided** the chosen W-2 salary is substantiated as reasonable under IRC §162(a)(1) and state-level S corporation taxes do not erode the margin.

---

## 2. Side-by-Side Scenario Comparison (2026 Federal Baseline)

| Metric | Baseline: Sole Prop (Sch. C) | Scenario A: S Corp ($60k W-2) | Scenario B: S Corp ($80k W-2) |
| :--- | :---: | :---: | :---: |
| **Pre-owner-comp business profit** | $150,000.00 | $150,000.00 | $150,000.00 |
| **Shareholder W-2 wages** | $0.00 | $60,000.00 | $80,000.00 |
| **Employer FICA (7.65%)** | $0.00 | $4,590.00 | $6,120.00 |
| **S corp compliance cost (entity-level deduction)** | $0.00 | $2,500.00 | $2,500.00 |
| **Schedule C profit / K-1 ordinary income** | $150,000.00 | $82,910.00 | $61,380.00 |
| **Total SE tax / combined FICA (15.3%)** | **$21,194.33** | **$9,180.00** | **$12,240.00** |
| **Above-the-line deduction (50% of SE tax)** | $10,597.16 | $0.00 | $0.00 |
| **Adjusted gross income (AGI)** | $139,402.84 | $142,910.00 | $141,380.00 |
| **Standard deduction (2026 single)** | $16,100.00 | $16,100.00 | $16,100.00 |
| **QBI deduction (§199A, lesser of two limits)** | **$24,660.57** | **$16,582.00** | **$12,276.00** |
| **Federal taxable income** | $98,642.27 | $110,228.00 | $113,004.00 |
| **Estimated federal income tax** | $16,413.30 | $19,052.72 | $19,718.96 |
| **Combined federal tax (income + SE/FICA)** | **$37,607.62** | **$28,232.72** | **$31,958.96** |
| **Federal tax savings vs. baseline** | n/a | **$9,374.90** | **$5,648.66** |
| **Less: compliance cost (cash outflow)** | $0.00 | ($2,500.00) | ($2,500.00) |
| **Net federal economic benefit** | n/a | **+$6,874.90** | **+$3,148.66** |

*Note: All figures tie to `03_model/Alex_2026_Tax_Planning_Model.xlsx` (Tab `02_SCorp_Comparison`) and are independently verified by `05_qa/validate_model.py`. In the baseline, the QBI deduction is limited by 20% of taxable income before QBI ($24,660.57), not 20% of QBI ($27,880.57).*

---

## 3. Key Trade-Offs, Risks, and Information Gaps

1. **Reasonable compensation risk (IRC §162(a)(1) / Rev. Rul. 74-44):**
   * Scenario A ($60,000) yields higher net savings (+$6,874.90), but because Alex generates all consulting revenue personally on a full-time basis, a $60,000 salary carries higher reclassification risk unless supported by regional market benchmarks and a duty allocation. Scenario B ($80,000) is more defensible while still preserving positive net savings (+$3,148.66).
2. **QBI compression effect (IRC §199A):**
   * Shareholder W-2 wages, employer FICA, and the compliance cost all reduce K-1 income, which shrinks the 20% QBI deduction and partly offsets the payroll tax savings.
3. **State conformity and entity taxes (sensitivity):**
   * If Rivera Consulting operates in California, the state imposes a **1.5% S corporation tax** (minimum **$800** a year), about $920 to $1,240 on these K-1 amounts, and California does not allow the federal QBI deduction.
4. **Year-end capital equipment lever (IRC §179 vs. §168(k)):**
   * Per Tab 4 of the model, a $30,000 equipment purchase fully expensed under §179 or 100% bonus depreciation reduces Scenario B federal income tax by about **$5,426**, calculated from the actual brackets after the QBI adjustment (the deduction spans the 24% and 22% brackets). §179 also requires sufficient business income, and losses require stock basis (§1366(d)).

---

## 4. Recommended Next Steps for Supervising Strategist Review

1. **Substantiate reasonable compensation:** Evaluate compensation scenarios after obtaining Alex's duty and time records and comparable market compensation data (the IRS looks at the shareholder's services, responsibilities, time, and comparable pay). No final salary recommendation is made at this stage.
2. **Confirm state nexus and election window:** Verify the state of formation and operation, and confirm the timing for a **Form 2553** election (late-election relief under Rev. Proc. 2013-30 is a safety net, not a planning tool).
3. **Layer Phase 2 retirement modeling:** Evaluate a Solo 401(k) once W-2 compensation is set (`SALARY, not SHARE` rule under IRC §401(c)/§415).

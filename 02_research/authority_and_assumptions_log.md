# Primary Tax Authority & Model Assumptions Log (Tax Year 2026)

*Distinguishing statutory authority, Treasury Regulations, IRS guidance, and explicit model assumptions*

---

## 1. Controlling Primary Authority Matrix

| Tax Topic | Controlling Authority | Key Rule Applied in Model | Guidance vs. Authority Note |
| :--- | :--- | :--- | :--- |
| **Self-Employment Tax Rate & Base** | **IRC §1401(a)–(b)**; **IRC §1402(a)(12)** | 12.4% Social Security (up to wage base) + 2.9% Medicare applied to **92.35%** (`1 - 0.0765`) of Schedule C net profit. | IRC §1402(a)(12) establishes the 7.65% deduction equivalent; IRS Schedule SE instructions operationalize the `× 0.9235` multiplier. |
| **50% SE Tax Deduction (For AGI)** | **IRC §164(f)** | Allows an above-the-line deduction equal to **50% of SE tax** imposed under IRC §1401 (excluding Additional Medicare Tax). | Statutory deduction directly reducing Adjusted Gross Income (AGI) on Form 1040 Schedule 1. |
| **S-Corp Reasonable Compensation** | **IRC §162(a)(1)**; **Rev. Rul. 74-44**; **Treas. Reg. §31.3121(d)-1(b)** | Officer-shareholders performing substantial services must receive reasonable W-2 wages subject to FICA before taking non-wage distributions. | Rev. Rul. 74-44 recharacterizes dividends paid in lieu of reasonable compensation as FICA-taxable wages. |
| **FICA Payroll Taxes (W-2)** | **IRC §§ 3101, 3111** | 7.65% employee share (6.2% OASDI + 1.45% HI) + 7.65% employer share (deductible by S-Corp under IRC §162). | Employer FICA reduces S-Corp ordinary business income flowing through to Schedule K-1. |
| **S-Corp Pass-Through & Distributions** | **IRC §§ 1366, 1367, 1368** | Ordinary business income passes through pro-rata on Schedule K-1 (§1366), increases stock basis (§1367), and is taxed regardless of cash distributions. | Distributions reduce stock basis (§1367(a)(2)(A)) and are generally tax-free up to basis (§1368(b)). |
| **Qualified Business Income (QBI)** | **IRC §199A**; **Treas. Reg. §§ 1.199A-1 to -6** | Up to 20% deduction on Qualified Business Income (Schedule C net profit minus 1/2 SE tax; or S-Corp K-1 ordinary income, excluding W-2 wages). | Made permanent under 2025 legislation (OBBBA); W-2 wages paid to an S-Corp shareholder reduce QBI. |
| **Cost Recovery (Sec. 179 & Bonus)** | **IRC §179**; **IRC §168(k)** | Evaluated in Phase 2 capital asset scenario; subject to business income limits (§179) and basis tracking (§1016). | State conformity (e.g., California nonconformity to bonus depreciation and lower §179 caps) tracked separately. |

---

## 2. Explicit 2026 Model Inputs & Assumptions Log

| Parameter | Assumed Value (2026) | Source / Status | Sensitivity / Verification Note |
| :--- | :--- | :--- | :--- |
| **Filing Status** | Single | Synthetic baseline assumption | Married Filing Jointly doubles bracket widths and QBI thresholds. |
| **Pre-Owner-Comp Business Profit** | $150,000 | Synthetic baseline assumption | Assumed to be cash-basis net profit after ordinary §162 non-owner expenses. |
| **2026 OASDI (Social Security) Wage Base** | $184,500 | UWorld REG 14 (2026 statutory figure) | Verify against final SSA / IRS Publication 15 figures prior to production use. |
| **2026 Single Standard Deduction** | $16,100 | UWorld TCP 1 / REG 14 (2026 OBBBA figure) | Assumes taxpayer does not itemize deductions. |
| **S-Corp W-2 Scenarios** | $60,000 (A) / $80,000 (B) | Illustrative sensitivity inputs | **Not** a reasonable-compensation determination; see `reasonable_compensation_analysis.md`. |
| **S-Corp Incremental Compliance Cost** | $2,500 / yr (est.) | Benchmark assumption for comparison | Covers payroll service fees, Form 1120-S prep, and annual corporate filings (excludes state entity taxes). |
| **State Income & Entity Taxes** | $0 (Federal-only baseline) | Scope boundary | California imposes a 1.5% S-Corp net income tax ($800 minimum franchise tax), which materially affects net savings. |

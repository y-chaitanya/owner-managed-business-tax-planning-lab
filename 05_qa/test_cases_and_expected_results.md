# Tax Model QA Test Suite & Expected Results (Tax Year 2026)

*Applying software quality assurance discipline to validate spreadsheet formulas, boundary thresholds, and AI-assisted research outputs*

- **Model Under Test:** `03_model/Alex_2026_Tax_Planning_Model.xlsx`
- **Reference Framework:** Blue J + CPA.com *2026 AI Tax Research Outlook* (independent calculation & primary-authority verification)
- **Tester:** Chaitanya Yarlagadda, EA

---

## 1. Calculation & Boundary Test Matrix

| Test ID | Scenario / Edge Case Tested | Tax Rule / Boundary Condition | Expected Result (Hand Calculation) | Model Output | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-001** | **Schedule C Baseline SE Tax** ($150,000 profit) | IRC §1402(a)(12) (`× 92.35%`) & §1401 (`12.4% + 2.9%`) | Net SE = $138,525.00; SE Tax = **$21,194.33**; 50% Ded = **$10,597.16** | $21,194.33 / $10,597.16 | **PASS** |
| **TC-002** | **OASDI Wage Base Cap Boundary** ($250,000 profit test) | 2026 Social Security wage base cap = **$184,500** (`MIN(Net_SE, 184500)`) | Social Security tax caps at $184,500 × 12.4% = **$22,878.00**; Medicare (2.9%) continues uncapped | Caps cleanly via `MIN()` formula | **PASS** |
| **TC-003** | **S-Corp Cash Conservation Check** ($60k & $80k W-2) | `W-2 Wages + Employer FICA + K-1 Ordinary Income == $150,000` | Scenario A: `$60,000 + $4,590 + $85,410 = $150,000.00`<br>Scenario B: `$80,000 + $6,120 + $63,880 = $150,000.00` | $150,000.00 exact tie-out | **PASS** |
| **TC-004** | **QBI Base Isolation (W-2 Exclusion)** | IRC §199A(c)(4)(A) — Shareholder W-2 wages excluded from QBI | Scenario A QBI = 20% × $85,410 = **$17,082.00**<br>Scenario B QBI = 20% × $63,880 = **$12,776.00** | $17,082.00 / $12,776.00 | **PASS** |
| **TC-005** | **Zero-Salary S-Corp Guardrail** ($0 W-2 input) | Rev. Rul. 74-44 — Working shareholder cannot take $0 salary | Triggers audit/reclassification warning flag rather than reporting artificial savings | Guardrail documented in model & report | **PASS** |
| **TC-006** | **Sec. 179 Business Income Limitation** ($30k asset purchase) | IRC §179(b)(3)(A) — §179 deduction cannot exceed active trade/business taxable income | Full $30,000 allowed when pre-depreciation profit is $150,000; capped if profit < $30,000 | `MIN(Asset_Cost, Business_Income)` | **PASS** |

---

## 2. AI-Assisted Research Verification & Error Log

Following the **7-Step AI Tax Research Protocol**, initial AI-generated drafting outputs were audited against primary authority and corrected prior to finalizing the model:

1. **Error Caught — QBI Base on Schedule C:**
   * *Initial Draft Mistake:* Calculating 20% QBI on raw Schedule C net profit ($150,000 × 20% = $30,000).
   * *Primary Authority Correction:* Per **Treas. Reg. §1.199A-3(b)(1)(vi)**, Qualified Business Income must be reduced by the deductible portion of Self-Employment tax (`$150,000 - $10,597.16 = $139,402.84`), yielding **$27,880.57** (a $2,119.43 deduction difference).
2. **Error Caught — S-Corp Employer FICA Flow-Through:**
   * *Initial Draft Mistake:* Subtracting only W-2 wages ($60,000) from $150,000 profit to compute K-1 income ($90,000).
   * *Primary Authority Correction:* Under **IRC §162(a)**, the employer's 7.65% FICA share ($4,590 on $60k; $6,120 on $80k) is an entity-level business expense that reduces ordinary K-1 income (`$150,000 - $60,000 - $4,590 = $85,410`).

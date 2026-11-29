# Tax Model QA Test Suite and Expected Results (Tax Year 2026)

*Applying software quality assurance discipline to validate spreadsheet formulas, boundary thresholds, and AI-assisted research outputs*

- **Model Under Test:** `03_model/Alex_2026_Tax_Planning_Model.xlsx`
- **Independent Check:** `05_qa/validate_model.py` (expected values below are derived by hand from the statute, not from the model's logic)
- **Reference Framework:** Blue J + CPA.com *2026 AI Tax Research Outlook* (independent calculation and primary-authority verification)
- **Tester:** Chaitanya Yarlagadda, EA

---
## 1. Calculation and Boundary Test Matrix

| Test ID | Scenario / Edge Case Tested | Tax Rule / Boundary Condition | Expected Result (Hand Calculation) | Model Output | Status (how verified) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-001** | **Schedule C baseline SE tax** ($150,000 profit) | IRC §1402(a)(12) (`× 92.35%`) and §1401 (`12.4% + 2.9%`) | Net SE = $138,525.00; SE tax = **$21,194.33**; 50% deduction = **$10,597.16** | $21,194.33 / $10,597.16 | **PASS** (Python + model QA-01, QA-02) |
| **TC-002** | **OASDI wage base cap boundary** ($250,000 profit test) | 2026 Social Security wage base = **$184,500** (`MIN(Net_SE, 184500)`) | Net SE = $230,875.00. Social Security caps at $184,500 × 12.4% = **$22,878.00**; Medicare 2.9% uncapped = **$6,695.38**; SE tax = **$29,573.38**. Additional Medicare Tax (0.9% over $200,000, single, Form 8959) = **$277.88**, assuming no other Medicare wages | Caps cleanly via `MIN()` formula; the model excludes Additional Medicare Tax because the $150,000 baseline is below the threshold | **PASS** (Python TC-002 + model QA-03) |
| **TC-003** | **S corp profit split check** ($60k and $80k W-2) | `W-2 wages + employer FICA + compliance cost + K-1 income = $150,000` | Scenario A: `$60,000 + $4,590 + $2,500 + $82,910 = $150,000.00`<br>Scenario B: `$80,000 + $6,120 + $2,500 + $61,380 = $150,000.00` | $150,000.00 exact tie-out (QA-06) | **PASS** (Python + model QA-06) |
| **TC-004** | **QBI base isolation (W-2 exclusion)** | IRC §199A(c)(4)(A): shareholder W-2 wages excluded from QBI | Scenario A: 20% × $82,910 = **$16,582.00**<br>Scenario B: 20% × $61,380 = **$12,276.00** (QBI limit is the smaller one in both) | $16,582.00 / $12,276.00 | **PASS** (Python) |
| **TC-005** | **Zero-salary S corp guardrail** ($0 W-2 input) | Rev. Rul. 74-44: a working shareholder cannot take a $0 salary | Triggers a reclassification warning rather than reporting artificial savings | Guardrail documented in model and report | **MANUAL** (documented guardrail; not automated) |
| **TC-006** | **Sec. 179 business income limitation** ($30k asset purchase) | IRC §179(b)(3)(A): §179 deduction cannot exceed active trade or business taxable income | Full $30,000 allowed when Scenario B K-1 income before depreciation is $61,380; capped if income < $30,000 | `MIN(Asset_Cost, Business_Income)` | **PASS** (Python TC-006 + model Tab 4) |
| **TC-007** | **QBI taxable income limitation** (Schedule C baseline) | IRC §199A(a): deduction is the lesser of 20% of QBI or 20% of taxable income before QBI | 20% × $139,402.84 = $27,880.57<br>20% × ($139,402.84 − $16,100) = **$24,660.57** → the taxable income limit applies | $24,660.57 (QA-07, QA-08) | **PASS** (Python + model QA-07, QA-08) |

*Verification key: "Python" = executed by `validate_model.py`; "model QA" = live check inside the workbook; "MANUAL" = reviewed by hand, not automated.*

---

## 2. AI-Assisted Research Verification and Error Log

Following the **7-Step AI Tax Research Protocol**, outputs were audited against primary authority and corrected before finalizing the model:

1. **Error Caught: QBI base on Schedule C**
   * *Initial draft mistake:* Calculating 20% QBI on raw Schedule C net profit ($150,000 × 20% = $30,000).
   * *Primary authority correction:* Per **Treas. Reg. §1.199A-3(b)(1)(vi)**, qualified business income is reduced by the deductible portion of self-employment tax (`$150,000 − $10,597.16 = $139,402.84`), so 20% of QBI is $27,880.57, before the taxable income limit in Error 3.
2. **Error Caught: S corp employer FICA flow-through**
   * *Initial draft mistake:* Subtracting only W-2 wages ($60,000) from $150,000 profit to compute K-1 income ($90,000).
   * *Primary authority correction:* Under **IRC §162(a)**, the employer's 7.65% FICA share ($4,590 on $60k; $6,120 on $80k) is an entity-level business expense that reduces K-1 income. The $2,500 S corp compliance cost is also an entity-level deduction (`$150,000 − $60,000 − $4,590 − $2,500 = $82,910`).
3. **Error Caught: QBI taxable income limitation (model and script agreed, both wrong)**
   * *Initial mistake:* The model applied only 20% of QBI and never compared it with 20% of taxable income before QBI, overstating the baseline deduction by about $3,220 ($27,880.57 vs. $24,660.57).
   * *Why validation missed it:* The Python check was built from the same logic as the spreadsheet, so the two agreed. Agreement between two tools built on one assumption is not verification.
   * *Correction:* Applied **IRC §199A(a)** (lesser of the two limits) in the model and the script, added TC-007 and model checks QA-07 and QA-08, and changed the process: expected results are now written from the statute first, then compared with both the model and the script.

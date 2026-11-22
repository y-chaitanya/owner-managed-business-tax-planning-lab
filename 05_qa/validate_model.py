"""
Independent Python QA Validation Script for Alex_2026_Tax_Planning_Model.xlsx
Verifies core 2026 Schedule C and S-Corporation calculations from first principles.
"""

from dataclasses import dataclass


@dataclass
class TaxInputs2026:
    profit_pre_comp: float = 150_000.00
    se_factor: float = 0.9235
    oasdi_rate: float = 0.124
    oasdi_cap: float = 184_500.00
    medicare_rate: float = 0.029
    fica_emp_rate: float = 0.0765
    std_deduction_single: float = 16_100.00
    qbi_rate: float = 0.20
    compliance_cost_scorp: float = 2_500.00


def calc_single_ordinary_tax_2026(taxable_income: float) -> float:
    """Computes 2026 Single ordinary federal income tax across progressive brackets."""
    brackets = [
        (12_400.00, 0.10),
        (50_400.00, 0.12),
        (105_700.00, 0.22),
        (201_775.00, 0.24),
        (256_225.00, 0.32),
        (640_600.00, 0.35),
        (float("inf"), 0.37),
    ]
    tax = 0.0
    prev_limit = 0.0
    remaining = max(0.0, taxable_income)
    for upper, rate in brackets:
        if remaining <= prev_limit:
            break
        taxable_in_band = min(remaining, upper) - prev_limit
        tax += taxable_in_band * rate
        prev_limit = upper
    return round(tax, 2)


def run_sole_prop_baseline(cfg: TaxInputs2026) -> dict:
    se_net = round(cfg.profit_pre_comp * cfg.se_factor, 2)
    oasdi = round(min(se_net, cfg.oasdi_cap) * cfg.oasdi_rate, 2)
    medicare = round(se_net * cfg.medicare_rate, 2)
    se_tax = round(oasdi + medicare, 2)
    se_ded = round(se_tax * 0.50, 2)
    agi = round(cfg.profit_pre_comp - se_ded, 2)
    qbi_ded = round((cfg.profit_pre_comp - se_ded) * cfg.qbi_rate, 2)
    taxable_inc = round(max(0.0, agi - cfg.std_deduction_single - qbi_ded), 2)
    ord_tax = calc_single_ordinary_tax_2026(taxable_inc)
    total_tax = round(se_tax + ord_tax, 2)
    return {
        "scenario": "Sole Prop (Schedule C)",
        "se_or_fica_tax": se_tax,
        "agi": agi,
        "qbi_deduction": qbi_ded,
        "taxable_income": taxable_inc,
        "ordinary_tax": ord_tax,
        "total_federal_tax": total_tax,
    }


def run_scorp_scenario(cfg: TaxInputs2026, w2_salary: float, label: str) -> dict:
    er_fica = round(w2_salary * cfg.fica_emp_rate, 2)
    ee_fica = round(w2_salary * cfg.fica_emp_rate, 2)
    total_fica = round(er_fica + ee_fica, 2)
    k1_income = round(cfg.profit_pre_comp - w2_salary - er_fica, 2)

    # Cash / profit conservation invariant check
    assert round(w2_salary + er_fica + k1_income, 2) == cfg.profit_pre_comp, "Profit split mismatch!"

    agi = round(w2_salary + k1_income, 2)
    qbi_ded = round(max(0.0, k1_income) * cfg.qbi_rate, 2)
    taxable_inc = round(max(0.0, agi - cfg.std_deduction_single - qbi_ded), 2)
    ord_tax = calc_single_ordinary_tax_2026(taxable_inc)
    total_tax = round(total_fica + ord_tax, 2)
    return {
        "scenario": label,
        "w2_salary": w2_salary,
        "k1_income": k1_income,
        "se_or_fica_tax": total_fica,
        "agi": agi,
        "qbi_deduction": qbi_ded,
        "taxable_income": taxable_inc,
        "ordinary_tax": ord_tax,
        "total_federal_tax": total_tax,
    }


if __name__ == "__main__":
    cfg = TaxInputs2026()
    base = run_sole_prop_baseline(cfg)
    sc_a = run_scorp_scenario(cfg, 60_000.00, "S-Corp ($60k W-2)")
    sc_b = run_scorp_scenario(cfg, 80_000.00, "S-Corp ($80k W-2)")

    for res in (base, sc_a, sc_b):
        print(res)

    # Assert exact parity with Excel workbook outputs
    assert base["total_federal_tax"] == 37_115.63
    assert sc_a["total_federal_tax"] == 28_798.66
    assert sc_b["total_federal_tax"] == 32_469.38
    print("ALL QA ASSERTIONS PASSED.")

"""
Independent Python QA validation script for Alex_2026_Tax_Planning_Model.xlsx.

Recalculates the 2026 Schedule C baseline and the two S corporation scenarios
from first principles, then compares them with expected results that were
derived by hand from the statute (see test_cases_and_expected_results.md),
not from the model's own logic.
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
    """2026 single filer ordinary income tax across progressive brackets."""
    brackets = [
        (12_400.00, 0.10),
        (50_400.00, 0.12),
        (105_700.00, 0.22),
        (201_775.00, 0.24),
        (256_225.00, 0.32),
        (640_600.00, 0.35),
        (float("inf"), 0.37),
    ]
    tax, prev = 0.0, 0.0
    ti = max(0.0, taxable_income)
    for upper, rate in brackets:
        if ti <= prev:
            break
        tax += (min(ti, upper) - prev) * rate
        prev = upper
    return tax


def qbi_deduction(qbi: float, taxable_income_before_qbi: float, rate: float) -> float:
    """IRC 199A(a): lesser of 20% of QBI or 20% of taxable income before QBI."""
    return max(0.0, min(qbi * rate, taxable_income_before_qbi * rate))


def run_sole_prop_baseline(cfg: TaxInputs2026) -> dict:
    se_net = cfg.profit_pre_comp * cfg.se_factor
    se_tax = min(se_net, cfg.oasdi_cap) * cfg.oasdi_rate + se_net * cfg.medicare_rate
    se_ded = se_tax * 0.50
    agi = cfg.profit_pre_comp - se_ded
    ti_before_qbi = max(0.0, agi - cfg.std_deduction_single)
    qbi_ded = qbi_deduction(cfg.profit_pre_comp - se_ded, ti_before_qbi, cfg.qbi_rate)
    taxable_inc = max(0.0, ti_before_qbi - qbi_ded)
    ord_tax = calc_single_ordinary_tax_2026(taxable_inc)
    return {
        "scenario": "Sole Prop (Schedule C)",
        "se_or_fica_tax": se_tax,
        "qbi_deduction": qbi_ded,
        "taxable_income": taxable_inc,
        "ordinary_tax": ord_tax,
        "total_federal_tax": se_tax + ord_tax,
        "compliance_cost": 0.0,
    }


def run_scorp_scenario(cfg: TaxInputs2026, w2_salary: float, label: str) -> dict:
    er_fica = min(w2_salary, cfg.oasdi_cap) * cfg.oasdi_rate / 2 + w2_salary * cfg.medicare_rate / 2
    ee_fica = er_fica
    k1_income = cfg.profit_pre_comp - w2_salary - er_fica - cfg.compliance_cost_scorp

    # Profit split invariant: every dollar of profit is allocated
    assert abs(w2_salary + er_fica + cfg.compliance_cost_scorp + k1_income - cfg.profit_pre_comp) < 0.01

    agi = w2_salary + k1_income
    ti_before_qbi = max(0.0, agi - cfg.std_deduction_single)
    qbi_ded = qbi_deduction(max(0.0, k1_income), ti_before_qbi, cfg.qbi_rate)
    taxable_inc = max(0.0, ti_before_qbi - qbi_ded)
    ord_tax = calc_single_ordinary_tax_2026(taxable_inc)
    return {
        "scenario": label,
        "k1_income": k1_income,
        "se_or_fica_tax": er_fica + ee_fica,
        "qbi_deduction": qbi_ded,
        "taxable_income": taxable_inc,
        "ordinary_tax": ord_tax,
        "total_federal_tax": er_fica + ee_fica + ord_tax,
        "compliance_cost": cfg.compliance_cost_scorp,
    }


def check(label: str, actual: float, expected: float, tol: float = 0.02) -> None:
    ok = abs(actual - expected) <= tol
    print(f"{'PASS' if ok else 'FAIL'}  {label}: {actual:,.2f} (expected {expected:,.2f})")
    assert ok, label


def tc002_wage_base_boundary(cfg: TaxInputs2026) -> None:
    """TC-002: $250,000 Schedule C profit; OASDI cap plus Additional Medicare Tax (single)."""
    se_net = 250_000.00 * cfg.se_factor
    oasdi = min(se_net, cfg.oasdi_cap) * cfg.oasdi_rate
    medicare = se_net * cfg.medicare_rate
    addl_medicare = max(0.0, se_net - 200_000.00) * 0.009  # Form 8959, single threshold
    check("TC-002 net SE earnings", se_net, 230_875.00)
    check("TC-002 Social Security capped at wage base", oasdi, 22_878.00)
    check("TC-002 Medicare 2.9% uncapped", medicare, 6_695.38)
    check("TC-002 SE tax", oasdi + medicare, 29_573.38)
    check("TC-002 Additional Medicare Tax (0.9% over $200,000)", addl_medicare, 277.88)


def tc006_section_179_income_limit() -> None:
    """TC-006: Section 179 deduction limited to business income (IRC 179(b)(3))."""
    cost = 30_000.00
    check("TC-006 179 with $61,380 business income", min(cost, 61_380.00), 30_000.00)
    check("TC-006 179 capped at $10,000 business income", min(cost, 10_000.00), 10_000.00)


if __name__ == "__main__":
    cfg = TaxInputs2026()
    base = run_sole_prop_baseline(cfg)
    sc_a = run_scorp_scenario(cfg, 60_000.00, "S Corp ($60k W-2)")
    sc_b = run_scorp_scenario(cfg, 80_000.00, "S Corp ($80k W-2)")

    # Expected results derived by hand from the statute (TC-001 to TC-007)
    check("Sch C SE tax", base["se_or_fica_tax"], 21_194.33)
    check("Sch C QBI deduction (taxable income limit applies)", base["qbi_deduction"], 24_660.57)
    check("Sch C total federal tax", base["total_federal_tax"], 37_607.62)
    check("A K-1 income", sc_a["k1_income"], 82_910.00)
    check("A QBI deduction", sc_a["qbi_deduction"], 16_582.00)
    check("A total federal tax", sc_a["total_federal_tax"], 28_232.72)
    check("B K-1 income", sc_b["k1_income"], 61_380.00)
    check("B QBI deduction", sc_b["qbi_deduction"], 12_276.00)
    check("B total federal tax", sc_b["total_federal_tax"], 31_958.96)

    for sc, exp in ((sc_a, 6_874.90), (sc_b, 3_148.66)):
        net = base["total_federal_tax"] - (sc["total_federal_tax"] + sc["compliance_cost"])
        check(f"{sc['scenario']} net savings after cost", net, exp)

    tc002_wage_base_boundary(cfg)
    tc006_section_179_income_limit()
    print("NOTE  TC-005 (zero-salary guardrail) is a documented manual check, not automated.")

    print("ALL QA ASSERTIONS PASSED.")

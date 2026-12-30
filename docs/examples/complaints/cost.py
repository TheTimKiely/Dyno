"""Fictional single-period unit cost. Run from the extracted kit, separate from the exercise."""
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "project"))
from tools.ssw_flow import read, derive


def example():
    return {"support.minutes": 6000, "finance.hourly_rate": Decimal("30.00"),
            "billing.ai_cost": Decimal("90.00"), "service.resolved": 300}


def unit_cost(row):
    minutes = read("S1", "support.minutes", row)
    rate = read("S2", "finance.hourly_rate", row)
    ai = read("S3", "billing.ai_cost", row)
    resolved = read("S4", "service.resolved", row)
    if min(minutes.value, rate.value, ai.value) < 0 or resolved.value <= 0:
        raise ValueError("Review the cohort, cost adjustments and resolution count.")
    labor = derive("T1", "cost.labor", "v1", lambda m, r: m * r / 60, minutes, rate)
    total = derive("T2", "cost.in_scope", "v1", lambda a, b: a + b, labor, ai)
    return derive("F1", "cost.per_resolution", "v1",
                  lambda c, n: (c / n).quantize(Decimal("0.01"), ROUND_HALF_UP), total, resolved).value


class CostTests(unittest.TestCase):
    def test_cost(self):
        self.assertEqual(unit_cost(example()), Decimal("10.30"))

    def test_invalid_count(self):
        row = example()
        row["service.resolved"] = 0
        with self.assertRaises(ValueError):
            unit_cost(row)


if __name__ == "__main__":
    print(f"Illustrative cost per resolved complaint: USD {unit_cost(example())}")
    unittest.main()

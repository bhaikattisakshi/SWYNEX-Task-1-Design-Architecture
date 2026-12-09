import sys
from pathlib import Path
import unittest
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.process_data import validate_dataframe

class ValidationTests(unittest.TestCase):
    def test_normal_supplied_dataset(self):
        data = pd.read_csv(ROOT / "data/original/practice-data.csv")
        self.assertEqual(validate_dataframe(data), [])

    def test_empty_input_rejected(self):
        empty = pd.DataFrame(columns=["component", "environment", "requests", "storage_gb", "unit_cost"])
        self.assertIn("Input contains no records.", validate_dataframe(empty))

    def test_storage_above_demo_limit_rejected(self):
        invalid = pd.DataFrame([{
            "component": "storage", "environment": "preview",
            "requests": 100, "storage_gb": 11, "unit_cost": 20
        }])
        self.assertIn(
            "storage_gb must be between 0 and 10 for this demo.",
            validate_dataframe(invalid)
        )

if __name__ == "__main__":
    unittest.main(verbosity=2)

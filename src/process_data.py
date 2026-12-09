"""
SWYNEX Task 1 - Demo web deployment (simulated)
Processes the supplied fictional practice dataset and validates its schema.
No cloud account or production system is accessed.
"""
from pathlib import Path
import argparse
import pandas as pd

REQUIRED_COLUMNS = ["component", "environment", "requests", "storage_gb", "unit_cost"]
ALLOWED_COMPONENTS = {"compute", "network", "storage"}
ALLOWED_ENVIRONMENTS = {"local", "preview"}

def validate_dataframe(df: pd.DataFrame):
    errors = []
    if df.empty:
        return ["Input contains no records."]
    missing_columns = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing_columns:
        return [f"Missing required columns: {', '.join(missing_columns)}"]

    for col in REQUIRED_COLUMNS:
        if df[col].isna().any():
            errors.append(f"Missing value(s) in column: {col}")

    if not df["component"].dropna().isin(ALLOWED_COMPONENTS).all():
        errors.append("component must be compute, network, or storage.")
    if not df["environment"].dropna().isin(ALLOWED_ENVIRONMENTS).all():
        errors.append("environment must be local or preview.")

    for col in ["requests", "storage_gb", "unit_cost"]:
        numeric = pd.to_numeric(df[col], errors="coerce")
        if numeric.isna().any():
            errors.append(f"{col} must contain numeric values.")
        elif (numeric < 0).any():
            errors.append(f"{col} cannot be negative.")

    # The supplied practice dataset ranges from 2 to 10 GB.
    # This is a documented demo constraint, not a universal cloud limit.
    storage = pd.to_numeric(df["storage_gb"], errors="coerce")
    if storage.notna().any() and ((storage < 0) | (storage > 10)).any():
        errors.append("storage_gb must be between 0 and 10 for this demo.")

    return errors

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="data/original/practice-data.csv")
    parser.add_argument("--output", default="data/processed/processed-practice-data.csv")
    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)
    if not input_path.exists():
        raise SystemExit(f"Input file not found: {input_path}")

    data = pd.read_csv(input_path)
    errors = validate_dataframe(data)
    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)

    result = data.copy()
    result["validation_status"] = "valid"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(output_path, index=False)
    print(f"VALIDATION PASSED: {len(result)} records")
    print(f"Output written to: {output_path}")

if __name__ == "__main__":
    main()

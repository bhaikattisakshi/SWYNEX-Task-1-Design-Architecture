# SWYNEX Cloud Computing Internship — Task 1: Design Architecture

## Project
**Demo web deployment (simulated)**

This is a fictional practice exercise. It does not connect to a real client, AWS account, production network, or production data.

## Objective
Design a test architecture that clearly identifies identity, storage, and network boundaries; process the supplied practice input; and record at least three validation cases.

## Architecture
See `architecture/architecture-diagram.png` and `architecture/architecture.mmd`.

### Logical flow
1. A demo user accesses a static demo web page over HTTPS.
2. A public entry boundary exposes only the web front end.
3. A private application/processing boundary validates incoming data.
4. A restricted storage boundary holds the original input and processed output separately.
5. An identity boundary represents least-privilege roles: demo viewer, processor role, and storage administrator.
6. Logs/evidence record validation outcomes without storing credentials or personal information.

This is a logical reference design for the assignment, not a deployed AWS environment.

## Files
- `data/original/`: unchanged supplied practice files.
- `data/processed/`: processed practice CSV.
- `src/process_data.py`: Python validation and processing script.
- `validation/validation-results.csv`: completed SWYNEX validation template.
- `validation/evidence/`: text evidence notes for T01–T03.
- `docs/assumptions-and-limitations.md`: assumptions and limitations.

## Input schema
| Field | Supplied meaning / unit |
|---|---|
| component | Fictional component value |
| environment | Fictional environment value |
| requests | Requests; fictional practice value (unit not further specified) |
| storage_gb | Storage GB; fictional practice value |
| unit_cost | Unit cost; fictional practice value (currency/formula not specified) |

The source dictionary does not define a currency, time period, or cost formula. This project preserves `unit_cost` and does not calculate total cost.

## Run locally
Python 3.9+ is recommended.

```bash
python -m pip install -r requirements.txt
python src/process_data.py
python -m unittest discover -s tests -v
```

Expected terminal output:
```text
VALIDATION PASSED: 24 records
Output written to: data/processed/processed-practice-data.csv
```

## Validation
Three required cases are automated in `tests/test_validation.py` and documented:
- T01 normal supplied input.
- T02 empty input.
- T03 synthetic constraint violation (`storage_gb=11`).

The 10 GB maximum is a demo constraint selected because 10 GB is the maximum value in the supplied practice data. It is not claimed to be a cloud-provider limit.

## Reproducibility
1. Keep the original files in `data/original/`.
2. Install requirements.
3. Run the processing script from the repository root.
4. Compare the terminal output with `validation/validation-results.csv`.
5. Review the architecture diagram and assumptions.

## Security
No credentials, personal data, real accounts, or production systems are used. The architecture illustrates least-privilege access and separated network/storage boundaries.

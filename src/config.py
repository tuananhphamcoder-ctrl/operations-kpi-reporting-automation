from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_FILE = PROJECT_ROOT / "data" / "raw" / "factory_operations_2025.xlsx"
TARGETS_FILE = PROJECT_ROOT / "data" / "reference" / "kpi_targets.csv"
OUTPUT_DIR = PROJECT_ROOT / "output"

REQUIRED_COLUMNS = [
    "record_id",
    "operation_date",
    "month",
    "line_id",
    "line_name",
    "process",
    "shift",
    "planned_output",
    "actual_output",
    "defect_units",
    "downtime_minutes",
    "scheduled_minutes",
    "planned_headcount",
    "present_headcount",
    "absent_employees",
    "overtime_hours",
    "regular_hours",
    "total_labor_hours",
]

from __future__ import annotations

from src.config import (
    OUTPUT_DIR,
    RAW_DATA_FILE,
    REQUIRED_COLUMNS,
)
from src.data_loader import (
    load_operations_data,
    validate_required_columns,
)
from src.metrics import (
    add_kpi_columns,
    build_group_summary,
)
from src.report_builder import build_operations_report


def main() -> None:
    print("Loading factory operations data...")

    operations = load_operations_data(
        RAW_DATA_FILE
    )

    validate_required_columns(
        operations,
        REQUIRED_COLUMNS,
    )

    print(f"Source rows: {len(operations):,}")

    print("Calculating operations KPIs...")

    validated = add_kpi_columns(
        operations
    )

    monthly = build_group_summary(
        validated,
        ["month"],
    )

    line_summary = build_group_summary(
        validated,
        [
            "line_id",
            "line_name",
            "process",
        ],
    )

    shift_summary = build_group_summary(
        validated,
        ["shift"],
    )

    print("Creating Excel reports...")

    build_operations_report(
        validated=validated,
        monthly=monthly,
        line_summary=line_summary,
        shift_summary=shift_summary,
        output_dir=OUTPUT_DIR,
    )

    print("\nAutomation completed.")
    print(
        "Created: "
        "output/validated_operations_data.xlsx"
    )
    print(
        "Created: "
        "output/operations_kpi_report.xlsx"
    )


if __name__ == "__main__":
    main()

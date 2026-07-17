import pandas as pd
import pytest

from src.metrics import (
    add_kpi_columns,
    summarize_group,
)


def sample_data() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "planned_output": [100, 100],
            "actual_output": [90, 95],
            "defect_units": [2, 1],
            "downtime_minutes": [20, 10],
            "scheduled_minutes": [480, 480],
            "planned_headcount": [10, 10],
            "present_headcount": [9, 10],
            "absent_employees": [1, 0],
            "overtime_hours": [4, 2],
            "total_labor_hours": [76, 82],
        }
    )


def test_add_kpi_columns():
    result = add_kpi_columns(
        sample_data()
    )

    assert result.loc[0, "plan_attainment"] == pytest.approx(0.90)
    assert result.loc[0, "defect_rate"] == pytest.approx(2 / 90)
    assert result.loc[0, "absence_rate"] == pytest.approx(0.10)


def test_summarize_group():
    result = summarize_group(
        sample_data()
    )

    assert result["planned_output"] == 200
    assert result["actual_output"] == 185
    assert result["plan_attainment"] == pytest.approx(185 / 200)
    assert result["defect_rate"] == pytest.approx(3 / 185)

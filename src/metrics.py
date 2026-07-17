from __future__ import annotations

import pandas as pd


def add_kpi_columns(dataframe: pd.DataFrame) -> pd.DataFrame:
    result = dataframe.copy()

    result["plan_attainment"] = (
        result["actual_output"]
        / result["planned_output"]
    )

    result["defect_rate"] = (
        result["defect_units"]
        / result["actual_output"]
    )

    result["output_per_employee"] = (
        result["actual_output"]
        / result["present_headcount"]
    )

    result["overtime_rate"] = (
        result["overtime_hours"]
        / result["total_labor_hours"]
    )

    result["absence_rate"] = (
        result["absent_employees"]
        / result["planned_headcount"]
    )

    result["availability"] = (
        1
        - result["downtime_minutes"]
        / result["scheduled_minutes"]
    )

    return result


def summarize_group(dataframe: pd.DataFrame) -> dict[str, float]:
    planned_output = dataframe["planned_output"].sum()
    actual_output = dataframe["actual_output"].sum()
    defect_units = dataframe["defect_units"].sum()
    downtime_minutes = dataframe["downtime_minutes"].sum()
    scheduled_minutes = dataframe["scheduled_minutes"].sum()
    present_headcount = dataframe["present_headcount"].sum()
    planned_headcount = dataframe["planned_headcount"].sum()
    absent_employees = dataframe["absent_employees"].sum()
    overtime_hours = dataframe["overtime_hours"].sum()
    total_labor_hours = dataframe["total_labor_hours"].sum()

    return {
        "planned_output": planned_output,
        "actual_output": actual_output,
        "production_gap": actual_output - planned_output,
        "plan_attainment": (
            actual_output / planned_output
            if planned_output
            else 0
        ),
        "defect_units": defect_units,
        "defect_rate": (
            defect_units / actual_output
            if actual_output
            else 0
        ),
        "downtime_hours": downtime_minutes / 60,
        "availability": (
            1 - downtime_minutes / scheduled_minutes
            if scheduled_minutes
            else 0
        ),
        "present_headcount": present_headcount,
        "output_per_employee": (
            actual_output / present_headcount
            if present_headcount
            else 0
        ),
        "overtime_hours": overtime_hours,
        "overtime_rate": (
            overtime_hours / total_labor_hours
            if total_labor_hours
            else 0
        ),
        "absent_employees": absent_employees,
        "absence_rate": (
            absent_employees / planned_headcount
            if planned_headcount
            else 0
        ),
    }


def build_group_summary(
    dataframe: pd.DataFrame,
    group_columns: list[str],
) -> pd.DataFrame:
    rows: list[dict] = []

    for group_key, group in dataframe.groupby(group_columns):
        if not isinstance(group_key, tuple):
            group_key = (group_key,)

        row = {
            column: value
            for column, value in zip(
                group_columns,
                group_key,
            )
        }

        row.update(summarize_group(group))
        rows.append(row)

    return pd.DataFrame(rows)

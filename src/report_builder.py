from __future__ import annotations

from pathlib import Path

import pandas as pd
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill


HEADER_FILL = PatternFill("solid", fgColor="17365D")
HEADER_FONT = Font(color="FFFFFF", bold=True)


def style_sheet(worksheet) -> None:
    worksheet.freeze_panes = "A2"

    for cell in worksheet[1]:
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="center")

    for column_cells in worksheet.columns:
        width = min(
            max(
                len(str(cell.value or ""))
                for cell in column_cells
            ) + 2,
            32,
        )
        worksheet.column_dimensions[
            column_cells[0].column_letter
        ].width = width


def build_operations_report(
    validated: pd.DataFrame,
    monthly: pd.DataFrame,
    line_summary: pd.DataFrame,
    shift_summary: pd.DataFrame,
    output_dir: Path,
) -> None:
    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    validated.to_excel(
        output_dir / "validated_operations_data.xlsx",
        index=False,
    )

    overall = {
        "Total Planned Output": validated["planned_output"].sum(),
        "Total Actual Output": validated["actual_output"].sum(),
        "Plan Attainment": (
            validated["actual_output"].sum()
            / validated["planned_output"].sum()
        ),
        "Defect Rate": (
            validated["defect_units"].sum()
            / validated["actual_output"].sum()
        ),
        "Availability": (
            1
            - validated["downtime_minutes"].sum()
            / validated["scheduled_minutes"].sum()
        ),
        "Output per Employee": (
            validated["actual_output"].sum()
            / validated["present_headcount"].sum()
        ),
        "Overtime Rate": (
            validated["overtime_hours"].sum()
            / validated["total_labor_hours"].sum()
        ),
        "Absence Rate": (
            validated["absent_employees"].sum()
            / validated["planned_headcount"].sum()
        ),
    }

    executive = pd.DataFrame(
        {
            "KPI": list(overall.keys()),
            "Value": list(overall.values()),
        }
    )

    report_path = output_dir / "operations_kpi_report.xlsx"

    with pd.ExcelWriter(
        report_path,
        engine="openpyxl",
    ) as writer:
        executive.to_excel(
            writer,
            sheet_name="Executive Summary",
            index=False,
            startrow=3,
        )
        monthly.to_excel(
            writer,
            sheet_name="Monthly KPI",
            index=False,
        )
        line_summary.to_excel(
            writer,
            sheet_name="Line Performance",
            index=False,
        )
        shift_summary.to_excel(
            writer,
            sheet_name="Shift Performance",
            index=False,
        )
        validated.to_excel(
            writer,
            sheet_name="Validated Operations Data",
            index=False,
        )

        workbook = writer.book

        for sheet_name in [
            "Monthly KPI",
            "Line Performance",
            "Shift Performance",
            "Validated Operations Data",
        ]:
            style_sheet(workbook[sheet_name])

        summary_sheet = workbook["Executive Summary"]
        summary_sheet.merge_cells("A1:H2")
        summary_sheet["A1"] = "2025 Factory Operations KPI Report"
        summary_sheet["A1"].fill = PatternFill(
            "solid",
            fgColor="0F5B78",
        )
        summary_sheet["A1"].font = Font(
            color="FFFFFF",
            bold=True,
            size=18,
        )

        for cell in summary_sheet[4]:
            cell.fill = HEADER_FILL
            cell.font = HEADER_FONT

        monthly_sheet = workbook["Monthly KPI"]

        output_chart = LineChart()
        output_chart.title = "Monthly Planned vs Actual Output"
        output_chart.y_axis.title = "Units"
        output_chart.x_axis.title = "Month"

        output_data = Reference(
            monthly_sheet,
            min_col=2,
            max_col=3,
            min_row=1,
            max_row=monthly_sheet.max_row,
        )
        output_categories = Reference(
            monthly_sheet,
            min_col=1,
            min_row=2,
            max_row=monthly_sheet.max_row,
        )

        output_chart.add_data(
            output_data,
            titles_from_data=True,
        )
        output_chart.set_categories(
            output_categories
        )
        output_chart.height = 8
        output_chart.width = 15
        summary_sheet.add_chart(
            output_chart,
            "D4",
        )

        line_sheet = workbook["Line Performance"]

        line_chart = BarChart()
        line_chart.title = "Actual Output by Production Line"

        line_data = Reference(
            line_sheet,
            min_col=5,
            min_row=1,
            max_row=line_sheet.max_row,
        )
        line_categories = Reference(
            line_sheet,
            min_col=2,
            min_row=2,
            max_row=line_sheet.max_row,
        )

        line_chart.add_data(
            line_data,
            titles_from_data=True,
        )
        line_chart.set_categories(
            line_categories
        )
        line_chart.height = 7
        line_chart.width = 11
        summary_sheet.add_chart(
            line_chart,
            "D20",
        )

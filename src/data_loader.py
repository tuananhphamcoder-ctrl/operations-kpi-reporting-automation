from __future__ import annotations

from pathlib import Path

import pandas as pd


def load_operations_data(path: Path) -> pd.DataFrame:
    dataframe = pd.read_excel(
        path,
        sheet_name="Daily Operations",
    )

    dataframe.columns = [
        str(column).strip().lower()
        for column in dataframe.columns
    ]

    return dataframe


def validate_required_columns(
    dataframe: pd.DataFrame,
    required_columns: list[str],
) -> None:
    missing = [
        column
        for column in required_columns
        if column not in dataframe.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )

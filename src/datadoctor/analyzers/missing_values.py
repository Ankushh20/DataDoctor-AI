
"""
DataDoctor AI - Missing Values Analyzer

Detects missing values and measures their distribution
across dataset columns.
"""

import pandas as pd


def analyze_missing_values(df: pd.DataFrame) -> dict:
    """
    Analyze missing values in a DataFrame.

    Returns
    -------
    dict
        Missing-value statistics for each column.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    total_rows = len(df)
    results = []

    for column in df.columns:

        missing_count = int(df[column].isna().sum())

        missing_percentage = (
            round((missing_count / total_rows) * 100, 2)
            if total_rows > 0 else 0.0
        )

        results.append({
            "column_name": str(column),
            "missing_count": missing_count,
            "missing_percentage": missing_percentage,
            "has_missing_values": missing_count > 0,
        })

    total_missing = int(df.isna().sum().sum())

    return {
        "total_missing_values": total_missing,
        "columns_with_missing_values": sum(
            item["has_missing_values"] for item in results
        ),
        "missing_value_percentage": (
            round(
                (total_missing / (total_rows * len(df.columns))) * 100,
                2
            )
            if total_rows > 0 and len(df.columns) > 0
            else 0.0
        ),
        "column_analysis": results,
    }

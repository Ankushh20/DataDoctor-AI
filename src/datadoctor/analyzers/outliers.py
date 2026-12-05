
"""
DataDoctor AI - Outlier Detection Engine

Detects potential outliers in numerical columns
using the Interquartile Range (IQR) method.
"""

import pandas as pd


def analyze_outliers(df: pd.DataFrame) -> dict:
    """
    Detect potential outliers in numerical columns.

    Uses the standard 1.5 * IQR rule.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    results = []

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns

    for column in numeric_columns:

        series = df[column].dropna()

        if series.empty:
            continue

        q1 = float(series.quantile(0.25))
        q3 = float(series.quantile(0.75))

        iqr = q3 - q1

        lower_bound = q1 - (1.5 * iqr)
        upper_bound = q3 + (1.5 * iqr)

        outlier_mask = (
            (df[column] < lower_bound) |
            (df[column] > upper_bound)
        ).fillna(False)

        outlier_values = df.loc[outlier_mask, column]

        outlier_count = int(len(outlier_values))

        outlier_percentage = round(
            (outlier_count / len(series)) * 100, 2
        )

        results.append({
            "column_name": str(column),
            "q1": q1,
            "q3": q3,
            "iqr": float(iqr),
            "lower_bound": float(lower_bound),
            "upper_bound": float(upper_bound),
            "outlier_count": outlier_count,
            "outlier_percentage": outlier_percentage,
            "outlier_values": outlier_values.tolist(),
        })

    return {
        "numeric_columns_analyzed": len(numeric_columns),
        "columns_with_outliers": sum(
            item["outlier_count"] > 0 for item in results
        ),
        "column_analysis": results,
    }

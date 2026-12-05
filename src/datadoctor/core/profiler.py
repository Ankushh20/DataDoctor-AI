
"""
DataDoctor AI - Dataset Profiler

Responsible for generating structural and statistical
summaries of uploaded datasets.
"""

from typing import Any

import pandas as pd


def profile_dataframe(df: pd.DataFrame) -> dict[str, Any]:
    """
    Generate a comprehensive profile of a pandas DataFrame.

    Parameters
    ----------
    df : pd.DataFrame
        Dataset to analyze.

    Returns
    -------
    dict
        Dataset overview and column-level statistics.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    column_profiles = []

    for column in df.columns:

        series = df[column]

        missing_count = int(series.isna().sum())

        column_info = {
            "column_name": str(column),
            "data_type": str(series.dtype),
            "missing_count": missing_count,
            "missing_percentage": round(
                (missing_count / len(df)) * 100, 2
            ) if len(df) > 0 else 0.0,
            "unique_values": int(series.nunique()),
        }

        if pd.api.types.is_numeric_dtype(series):

            column_info["statistics"] = {
                "mean": float(series.mean())
                if pd.notna(series.mean()) else None,

                "median": float(series.median())
                if pd.notna(series.median()) else None,

                "minimum": float(series.min())
                if pd.notna(series.min()) else None,

                "maximum": float(series.max())
                if pd.notna(series.max()) else None,

                "standard_deviation": float(series.std())
                if pd.notna(series.std()) else None,
            }

        else:
            column_info["statistics"] = None

        column_profiles.append(column_info)

    dataset_profile = {
        "dataset_overview": {
            "total_rows": int(df.shape[0]),
            "total_columns": int(df.shape[1]),
            "duplicate_rows": int(df.duplicated().sum()),
            "memory_usage_bytes": int(
                df.memory_usage(deep=True).sum()
            ),
        },

        "column_profiles": column_profiles,
    }

    return dataset_profile

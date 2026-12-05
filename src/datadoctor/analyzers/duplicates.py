
"""
DataDoctor AI - Duplicate Detection Engine

Identifies duplicate records and measures
duplicate distribution within a dataset.
"""

import pandas as pd


def analyze_duplicates(df: pd.DataFrame) -> dict:
    """
    Analyze duplicate records in a DataFrame.

    Returns
    -------
    dict
        Duplicate statistics and affected row indexes.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    total_rows = len(df)

    duplicate_mask = df.duplicated(keep="first")

    duplicate_count = int(duplicate_mask.sum())

    duplicate_percentage = (
        round((duplicate_count / total_rows) * 100, 2)
        if total_rows > 0 else 0.0
    )

    duplicate_indexes = [
        int(index) if isinstance(index, int) else str(index)
        for index in df.index[duplicate_mask]
    ]

    return {
        "total_rows": total_rows,
        "duplicate_count": duplicate_count,
        "duplicate_percentage": duplicate_percentage,
        "unique_rows": total_rows - duplicate_count,
        "has_duplicates": duplicate_count > 0,
        "duplicate_indexes": duplicate_indexes,
    }

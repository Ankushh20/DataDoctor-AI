
"""
DataDoctor AI - Correlation Analysis Engine

Identifies relationships between numerical features
using Pearson or Spearman correlation.
"""

import pandas as pd


def analyze_correlation(
    df: pd.DataFrame,
    method: str = "pearson",
    threshold: float = 0.80
) -> dict:
    """
    Analyze correlations between numerical columns.

    Parameters
    ----------
    df : pd.DataFrame
        Dataset to analyze.

    method : str
        Correlation method: pearson or spearman.

    threshold : float
        Absolute correlation threshold for flagging
        highly correlated feature pairs.

    Returns
    -------
    dict
        Correlation matrix and highly correlated pairs.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if method not in {"pearson", "spearman"}:
        raise ValueError(
            "Method must be 'pearson' or 'spearman'."
        )

    if not isinstance(threshold, (int, float)):
        raise TypeError("Threshold must be numeric.")

    if not 0 <= threshold <= 1:
        raise ValueError("Threshold must be between 0 and 1.")

    numeric_df = df.select_dtypes(include="number")

    if numeric_df.shape[1] < 2:
        return {
            "method": method,
            "threshold": threshold,
            "numeric_columns_analyzed": numeric_df.shape[1],
            "correlation_matrix": {},
            "highly_correlated_pairs": [],
        }

    correlation_matrix = numeric_df.corr(method=method)

    highly_correlated_pairs = []

    columns = correlation_matrix.columns.tolist()

    for i in range(len(columns)):

        for j in range(i + 1, len(columns)):

            correlation = correlation_matrix.iloc[i, j]

            if pd.isna(correlation):
                continue

            if abs(correlation) >= threshold:

                highly_correlated_pairs.append({
                    "feature_1": str(columns[i]),
                    "feature_2": str(columns[j]),
                    "correlation": round(float(correlation), 4),
                    "relationship": (
                        "positive" if correlation > 0 else "negative"
                    ),
                })

    return {
        "method": method,
        "threshold": threshold,
        "numeric_columns_analyzed": len(columns),
        "correlation_matrix": correlation_matrix.round(4).to_dict(),
        "highly_correlated_pairs": highly_correlated_pairs,
    }

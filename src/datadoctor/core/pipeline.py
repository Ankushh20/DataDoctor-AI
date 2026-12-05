
import pandas as pd

from datadoctor.core.profiler import profile_dataframe
from datadoctor.core.quality_score import calculate_quality_score

from datadoctor.analyzers.missing_values import analyze_missing_values
from datadoctor.analyzers.duplicates import analyze_duplicates
from datadoctor.analyzers.outliers import analyze_outliers
from datadoctor.analyzers.correlation import analyze_correlation
from datadoctor.analyzers.recommendations import generate_recommendations


def analyze_dataset(
    df: pd.DataFrame,
    correlation_method: str = "pearson",
    correlation_threshold: float = 0.80,
) -> dict:
    """
    Run all DataDoctor AI analyses on a DataFrame.

    Returns a complete report containing:
    - Dataset profile
    - Missing value analysis
    - Duplicate analysis
    - Outlier analysis
    - Correlation analysis
    - Recommendations
    - Overall quality score
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    # 1. Dataset profiling
    profile_report = profile_dataframe(df)

    # 2. Individual analyses
    missing_report = analyze_missing_values(df)
    duplicate_report = analyze_duplicates(df)
    outlier_report = analyze_outliers(df)

    correlation_report = analyze_correlation(
        df,
        method=correlation_method,
        threshold=correlation_threshold,
    )

    # 3. Generate recommendations
    recommendation_report = generate_recommendations(
        missing_report=missing_report,
        duplicate_report=duplicate_report,
        outlier_report=outlier_report,
        correlation_report=correlation_report,
    )

    # 4. Calculate overall quality score
    quality_report = calculate_quality_score(
        missing_report=missing_report,
        duplicate_report=duplicate_report,
        outlier_report=outlier_report,
        correlation_report=correlation_report,
    )

    # 5. Combine everything into one report
    complete_report = {
        "dataset_profile": profile_report,
        "missing_values": missing_report,
        "duplicates": duplicate_report,
        "outliers": outlier_report,
        "correlation": correlation_report,
        "recommendations": recommendation_report,
        "quality_score": quality_report,
    }

    return complete_report

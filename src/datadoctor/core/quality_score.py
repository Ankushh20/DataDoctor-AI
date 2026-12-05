
"""
DataDoctor AI - Data Quality Scoring Engine

Calculates a transparent, weighted dataset quality score.
"""


def calculate_quality_score(
    missing_report: dict,
    duplicate_report: dict,
    outlier_report: dict,
    correlation_report: dict,
) -> dict:
    """
    Calculate a weighted data quality score.

    Scores are heuristic indicators, not statistical
    guarantees of dataset quality.
    """

    reports = {
        "missing_report": missing_report,
        "duplicate_report": duplicate_report,
        "outlier_report": outlier_report,
        "correlation_report": correlation_report,
    }

    for name, report in reports.items():
        if not isinstance(report, dict):
            raise TypeError(f"{name} must be a dictionary.")

    weights = {
        "missing_values": 0.30,
        "duplicates": 0.25,
        "outliers": 0.20,
        "correlation": 0.25,
    }

    # 1. Missing values score
    missing_percentage = missing_report.get(
        "missing_value_percentage", 0
    )

    missing_score = max(0, 100 - missing_percentage)

    # 2. Duplicate score
    total_rows = duplicate_report.get("total_rows", 0)
    duplicate_count = duplicate_report.get("duplicate_count", 0)

    duplicate_percentage = (
        (duplicate_count / total_rows) * 100
        if total_rows > 0 else 0
    )

    duplicate_score = max(0, 100 - duplicate_percentage)

    # 3. Outlier score
    total_outliers = sum(
        item.get("outlier_count", 0)
        for item in outlier_report.get("column_analysis", [])
    )

    total_outlier_percentage = sum(
        item.get("outlier_percentage", 0)
        for item in outlier_report.get("column_analysis", [])
    )

    analyzed_columns = len(
        outlier_report.get("column_analysis", [])
    )

    average_outlier_percentage = (
        total_outlier_percentage / analyzed_columns
        if analyzed_columns > 0 else 0
    )

    outlier_score = max(
        0, 100 - average_outlier_percentage
    )

    # 4. Correlation score
    correlation_pairs = correlation_report.get(
        "highly_correlated_pairs", []
    )

    correlation_score = max(
        0, 100 - (len(correlation_pairs) * 10)
    )

    # 5. Weighted overall score
    component_scores = {
        "missing_values": round(missing_score, 2),
        "duplicates": round(duplicate_score, 2),
        "outliers": round(outlier_score, 2),
        "correlation": round(correlation_score, 2),
    }

    overall_score = sum(
        component_scores[name] * weights[name]
        for name in weights
    )

    overall_score = round(overall_score, 2)

    if overall_score >= 90:
        quality_label = "Excellent"
    elif overall_score >= 75:
        quality_label = "Good"
    elif overall_score >= 50:
        quality_label = "Needs Improvement"
    else:
        quality_label = "Poor"

    return {
        "overall_score": overall_score,
        "quality_label": quality_label,
        "component_scores": component_scores,
        "weights": weights,
        "total_outliers": total_outliers,
        "scoring_note": (
            "Heuristic quality indicator. Correlation and "
            "outliers require contextual interpretation."
        ),
    }


"""
DataDoctor AI - Intelligent Recommendation Engine

Converts data-quality analysis results into
actionable recommendations using rule-based logic.
"""
from typing import Optional

def generate_recommendations(
    missing_report: Optional[dict] = None,
    duplicate_report: Optional[dict] = None,
    outlier_report: Optional[dict] = None,
    correlation_report: Optional[dict] = None,
) -> dict:
    """
    Generate actionable recommendations from analyzer reports.

    This version uses transparent, rule-based recommendations.
    It does not automatically modify the original dataset.
    """

    reports = {
        "missing_report": missing_report,
        "duplicate_report": duplicate_report,
        "outlier_report": outlier_report,
        "correlation_report": correlation_report,
    }

    for report_name, report in reports.items():
        if report is not None and not isinstance(report, dict):
            raise TypeError(f"{report_name} must be a dictionary.")

    recommendations = []

    # 1. Missing value recommendations
    if missing_report is not None:

        for column in missing_report.get("column_analysis", []):

            count = column.get("missing_count", 0)
            percentage = column.get("missing_percentage", 0)

            if count > 0:

                if percentage >= 40:
                    priority = "high"
                    action = (
                        "Investigate why values are missing. "
                        "Consider whether the column is useful before "
                        "choosing an imputation strategy."
                    )

                elif percentage >= 10:
                    priority = "medium"
                    action = (
                        "Inspect the missingness pattern and consider "
                        "suitable imputation methods."
                    )

                else:
                    priority = "low"
                    action = (
                        "Review the missing records and consider "
                        "appropriate imputation based on the data."
                    )

                recommendations.append({
                    "category": "Missing Values",
                    "priority": priority,
                    "title": f"Investigate missing values in {column['column_name']}",
                    "description": (
                        f"{count} values are missing "
                        f"({percentage}% of the column)."
                    ),
                    "recommended_action": action,
                })

    # 2. Duplicate recommendations
    if duplicate_report is not None:

        duplicate_count = duplicate_report.get("duplicate_count", 0)

        if duplicate_count > 0:

            recommendations.append({
                "category": "Duplicate Records",
                "priority": "medium",
                "title": "Review duplicate records",
                "description": (
                    f"{duplicate_count} duplicate rows were detected."
                ),
                "recommended_action": (
                    "Verify whether these records represent accidental "
                    "duplicates or legitimate repeated observations "
                    "before removing anything."
                ),
            })

    # 3. Outlier recommendations
    if outlier_report is not None:

        for column in outlier_report.get("column_analysis", []):

            count = column.get("outlier_count", 0)

            if count > 0:

                recommendations.append({
                    "category": "Outliers",
                    "priority": "medium",
                    "title": (
                        f"Investigate outliers in {column['column_name']}"
                    ),
                    "description": (
                        f"{count} potential outliers were detected."
                    ),
                    "recommended_action": (
                        "Inspect the flagged values and determine "
                        "whether they are valid observations, data "
                        "entry errors, or unusual events."
                    ),
                })

    # 4. Correlation recommendations
    if correlation_report is not None:

        for pair in correlation_report.get(
            "highly_correlated_pairs", []
        ):

            recommendations.append({
                "category": "Feature Correlation",
                "priority": "low",
                "title": (
                    f"Review correlation between "
                    f"{pair['feature_1']} and {pair['feature_2']}"
                ),
                "description": (
                    f"Correlation detected: {pair['correlation']}."
                ),
                "recommended_action": (
                    "Investigate whether both features provide "
                    "useful information. Consider multicollinearity "
                    "during model selection. Do not remove features "
                    "based on correlation alone."
                ),
            })

    # 5. Sort recommendations by priority
    priority_order = {
        "high": 1,
        "medium": 2,
        "low": 3,
    }

    recommendations.sort(
        key=lambda item: priority_order[item["priority"]]
    )

    priority_summary = {
        "high": 0,
        "medium": 0,
        "low": 0,
    }

    for recommendation in recommendations:
        priority_summary[recommendation["priority"]] += 1

    return {
        "total_recommendations": len(recommendations),
        "priority_summary": priority_summary,
        "recommendations": recommendations,
    }

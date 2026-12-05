
import pytest

from datadoctor.analyzers.recommendations import (
    generate_recommendations
)


def test_missing_value_recommendation():

    missing_report = {
        "column_analysis": [
            {
                "column_name": "Salary",
                "missing_count": 50,
                "missing_percentage": 50.0
            }
        ]
    }

    result = generate_recommendations(
        missing_report=missing_report
    )

    assert result["total_recommendations"] == 1
    assert result["recommendations"][0]["priority"] == "high"


def test_duplicate_recommendation():

    duplicate_report = {
        "duplicate_count": 10
    }

    result = generate_recommendations(
        duplicate_report=duplicate_report
    )

    assert result["total_recommendations"] == 1
    assert result["recommendations"][0]["category"] == "Duplicate Records"


def test_outlier_recommendation():

    outlier_report = {
        "column_analysis": [
            {
                "column_name": "Age",
                "outlier_count": 3
            }
        ]
    }

    result = generate_recommendations(
        outlier_report=outlier_report
    )

    assert result["total_recommendations"] == 1


def test_correlation_recommendation():

    correlation_report = {
        "highly_correlated_pairs": [
            {
                "feature_1": "Age",
                "feature_2": "Salary",
                "correlation": 0.95
            }
        ]
    }

    result = generate_recommendations(
        correlation_report=correlation_report
    )

    assert result["total_recommendations"] == 1
    assert result["recommendations"][0]["category"] == "Feature Correlation"


def test_recommendation_priority_order():

    missing_report = {
        "column_analysis": [
            {
                "column_name": "Age",
                "missing_count": 50,
                "missing_percentage": 50
            },
            {
                "column_name": "City",
                "missing_count": 2,
                "missing_percentage": 2
            }
        ]
    }

    result = generate_recommendations(
        missing_report=missing_report
    )

    priorities = [
        item["priority"]
        for item in result["recommendations"]
    ]

    assert priorities == ["high", "low"]


def test_empty_reports():

    result = generate_recommendations()

    assert result["total_recommendations"] == 0
    assert result["priority_summary"]["high"] == 0


def test_invalid_input():

    with pytest.raises(TypeError):
        generate_recommendations(
            missing_report="invalid"
        )


import pytest

from datadoctor.core.quality_score import calculate_quality_score


def create_reports():
    return {
        "missing_report": {
            "missing_value_percentage": 10
        },
        "duplicate_report": {
            "total_rows": 100,
            "duplicate_count": 5
        },
        "outlier_report": {
            "column_analysis": [
                {
                    "outlier_count": 2,
                    "outlier_percentage": 10
                }
            ]
        },
        "correlation_report": {
            "highly_correlated_pairs": [
                {
                    "feature_1": "Age",
                    "feature_2": "Salary"
                }
            ]
        }
    }


def test_quality_score():

    reports = create_reports()

    result = calculate_quality_score(**reports)

    assert result["overall_score"] == 91.25
    assert result["quality_label"] == "Excellent"


def test_component_scores():

    result = calculate_quality_score(**create_reports())

    assert result["component_scores"]["missing_values"] == 90
    assert result["component_scores"]["duplicates"] == 95
    assert result["component_scores"]["outliers"] == 90
    assert result["component_scores"]["correlation"] == 90


def test_perfect_quality_score():

    reports = {
        "missing_report": {"missing_value_percentage": 0},
        "duplicate_report": {
            "total_rows": 100,
            "duplicate_count": 0
        },
        "outlier_report": {"column_analysis": []},
        "correlation_report": {"highly_correlated_pairs": []}
    }

    result = calculate_quality_score(**reports)

    assert result["overall_score"] == 100
    assert result["quality_label"] == "Excellent"


def test_invalid_report():

    reports = create_reports()
    reports["missing_report"] = "invalid"

    with pytest.raises(TypeError):
        calculate_quality_score(**reports)


import pandas as pd
import pytest

from datadoctor.core.pipeline import analyze_dataset


def create_sample_dataframe():
    return pd.DataFrame({
        "age": [22, 25, 28, 30, 35, 40, 45, 50],
        "salary": [25000, 30000, 35000, 40000, 45000, 50000, 55000, 60000],
        "experience": [1, 2, 3, 4, 5, 6, 7, 8],
        "department": [
            "IT", "HR", "IT", "Sales",
            "HR", "IT", "Sales", "IT"
        ],
    })


def test_pipeline_returns_all_reports():
    df = create_sample_dataframe()

    result = analyze_dataset(df)

    expected_keys = {
        "dataset_profile",
        "missing_values",
        "duplicates",
        "outliers",
        "correlation",
        "recommendations",
        "quality_score",
    }

    assert set(result.keys()) == expected_keys


def test_pipeline_returns_quality_score():
    df = create_sample_dataframe()

    result = analyze_dataset(df)

    assert "overall_score" in result["quality_score"]
    assert "quality_label" in result["quality_score"]


def test_pipeline_handles_missing_values():
    df = create_sample_dataframe()
    df.loc[0, "age"] = None

    result = analyze_dataset(df)

    assert result["missing_values"]["total_missing_values"] == 1


def test_pipeline_handles_empty_dataframe():
    df = pd.DataFrame()

    result = analyze_dataset(df)

    assert isinstance(result, dict)
    assert "quality_score" in result


def test_pipeline_rejects_invalid_input():
    with pytest.raises(TypeError):
        analyze_dataset([1, 2, 3])

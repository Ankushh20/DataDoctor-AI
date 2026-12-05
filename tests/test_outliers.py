
import pandas as pd
import pytest

from datadoctor.analyzers.outliers import analyze_outliers


def test_outlier_detection():

    df = pd.DataFrame({
        "Salary": [
            20000, 22000, 25000,
            27000, 30000, 250000
        ]
    })

    result = analyze_outliers(df)

    salary_result = result["column_analysis"][0]

    assert salary_result["outlier_count"] == 1
    assert salary_result["outlier_values"] == [250000]


def test_no_outliers():

    df = pd.DataFrame({
        "Age": [20, 21, 22, 23, 24]
    })

    result = analyze_outliers(df)

    assert result["column_analysis"][0]["outlier_count"] == 0


def test_multiple_numeric_columns():

    df = pd.DataFrame({
        "Age": [20, 21, 22, 23, 100],
        "Salary": [20000, 21000, 22000, 23000, 200000]
    })

    result = analyze_outliers(df)

    assert result["numeric_columns_analyzed"] == 2


def test_missing_values():

    df = pd.DataFrame({
        "Age": [20, 21, None, 22, 23]
    })

    result = analyze_outliers(df)

    assert result["numeric_columns_analyzed"] == 1


def test_no_numeric_columns():

    df = pd.DataFrame({
        "Name": ["Amit", "Rahul", "Priya"]
    })

    result = analyze_outliers(df)

    assert result["numeric_columns_analyzed"] == 0
    assert result["column_analysis"] == []


def test_invalid_input():

    with pytest.raises(TypeError):
        analyze_outliers("invalid data")

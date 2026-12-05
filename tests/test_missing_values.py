
import pandas as pd
import pytest

from datadoctor.analyzers.missing_values import (
    analyze_missing_values
)


def test_missing_values_detection():

    df = pd.DataFrame({
        "Name": ["Rahul", "Priya", "Amit", "Sneha"],
        "Age": [22, None, 25, None],
        "Salary": [25000, 30000, None, 40000],
    })

    result = analyze_missing_values(df)

    assert result["total_missing_values"] == 3
    assert result["columns_with_missing_values"] == 2


def test_missing_percentage():

    df = pd.DataFrame({
        "Age": [22, None, 25, None]
    })

    result = analyze_missing_values(df)

    age_result = result["column_analysis"][0]

    assert age_result["missing_percentage"] == 50.0


def test_no_missing_values():

    df = pd.DataFrame({
        "Age": [20, 25, 30]
    })

    result = analyze_missing_values(df)

    assert result["total_missing_values"] == 0


def test_empty_dataframe():

    df = pd.DataFrame(columns=["Name", "Age"])

    result = analyze_missing_values(df)

    assert result["total_missing_values"] == 0


def test_invalid_input():

    with pytest.raises(TypeError):
        analyze_missing_values("invalid data")

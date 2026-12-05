
import pandas as pd
import pytest

from datadoctor.core.profiler import profile_dataframe


def test_dataset_overview():

    df = pd.DataFrame({
        "Name": ["Amit", "Rahul", "Priya"],
        "Age": [22, 25, 30],
        "Salary": [20000, 30000, 40000],
    })

    result = profile_dataframe(df)

    assert result["dataset_overview"]["total_rows"] == 3
    assert result["dataset_overview"]["total_columns"] == 3


def test_missing_values():

    df = pd.DataFrame({
        "Age": [22, None, 30, None]
    })

    result = profile_dataframe(df)

    age_profile = result["column_profiles"][0]

    assert age_profile["missing_count"] == 2
    assert age_profile["missing_percentage"] == 50.0


def test_duplicate_rows():

    df = pd.DataFrame({
        "Name": ["Amit", "Rahul", "Amit"],
        "Age": [22, 25, 22]
    })

    result = profile_dataframe(df)

    assert result["dataset_overview"]["duplicate_rows"] == 1


def test_invalid_input():

    with pytest.raises(TypeError):
        profile_dataframe("This is not a DataFrame")


import pandas as pd
import pytest

from datadoctor.analyzers.duplicates import analyze_duplicates


def test_duplicate_detection():

    df = pd.DataFrame({
        "Name": ["Rahul", "Priya", "Rahul", "Amit", "Priya"],
        "Age": [22, 24, 22, 25, 24],
    })

    result = analyze_duplicates(df)

    assert result["duplicate_count"] == 2
    assert result["unique_rows"] == 3
    assert result["has_duplicates"] is True


def test_duplicate_percentage():

    df = pd.DataFrame({
        "Name": ["A", "B", "A", "C"]
    })

    result = analyze_duplicates(df)

    assert result["duplicate_percentage"] == 25.0


def test_no_duplicates():

    df = pd.DataFrame({
        "Name": ["A", "B", "C"]
    })

    result = analyze_duplicates(df)

    assert result["duplicate_count"] == 0
    assert result["has_duplicates"] is False


def test_empty_dataframe():

    df = pd.DataFrame(columns=["Name", "Age"])

    result = analyze_duplicates(df)

    assert result["duplicate_count"] == 0
    assert result["duplicate_percentage"] == 0.0


def test_invalid_input():

    with pytest.raises(TypeError):
        analyze_duplicates("invalid data")

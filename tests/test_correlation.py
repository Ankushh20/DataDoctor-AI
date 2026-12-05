
import pandas as pd
import pytest

from datadoctor.analyzers.correlation import analyze_correlation


def test_positive_correlation():

    df = pd.DataFrame({
        "Hours": [1, 2, 3, 4, 5],
        "Scores": [10, 20, 30, 40, 50],
    })

    result = analyze_correlation(df)

    assert len(result["highly_correlated_pairs"]) == 1
    assert result["highly_correlated_pairs"][0]["correlation"] == 1.0
    assert result["highly_correlated_pairs"][0]["relationship"] == "positive"


def test_negative_correlation():

    df = pd.DataFrame({
        "Hours": [1, 2, 3, 4, 5],
        "Errors": [50, 40, 30, 20, 10],
    })

    result = analyze_correlation(df)

    pair = result["highly_correlated_pairs"][0]

    assert pair["correlation"] == -1.0
    assert pair["relationship"] == "negative"


def test_no_high_correlation():

    df = pd.DataFrame({
        "A": [1, 2, 3, 4, 5],
        "B": [2, 5, 1, 4, 3],
    })

    result = analyze_correlation(df, threshold=0.95)

    assert result["highly_correlated_pairs"] == []


def test_spearman_method():

    df = pd.DataFrame({
        "A": [1, 2, 3, 4, 5],
        "B": [10, 20, 30, 40, 50],
    })

    result = analyze_correlation(df, method="spearman")

    assert result["method"] == "spearman"
    assert len(result["highly_correlated_pairs"]) == 1


def test_non_numeric_columns():

    df = pd.DataFrame({
        "Name": ["A", "B", "C"],
        "City": ["Nagpur", "Mumbai", "Pune"],
    })

    result = analyze_correlation(df)

    assert result["numeric_columns_analyzed"] == 0


def test_invalid_method():

    df = pd.DataFrame({
        "A": [1, 2, 3],
        "B": [3, 2, 1],
    })

    with pytest.raises(ValueError):
        analyze_correlation(df, method="invalid")


def test_invalid_threshold():

    df = pd.DataFrame({
        "A": [1, 2, 3],
        "B": [3, 2, 1],
    })

    with pytest.raises(ValueError):
        analyze_correlation(df, threshold=1.5)


def test_invalid_input():

    with pytest.raises(TypeError):
        analyze_correlation("invalid data")

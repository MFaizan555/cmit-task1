import sys
from pathlib import Path

import pandas as pd
from pandas.api.types import is_integer_dtype, is_string_dtype

# Project root ko Python path mein add karo
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from clean_data import clean_dataframe

# Original CSV ka path
DATA_FILE = PROJECT_ROOT / "data" / "sample.csv"


def get_clean_data():
    df = pd.read_csv(
        DATA_FILE,
        dtype={
            "author_id": "string",
            "response_tweet_id": "string",
            "in_response_to_tweet_id": "Int64",
        },
    )
    return clean_dataframe(df)


# Test 1: HTML entities decode honi chahiye
def test_html_entities_are_decoded():
    df = get_clean_data()
    all_text = " ".join(df["text"].dropna())

    assert "&amp;" not in all_text
    assert "&gt;" not in all_text


# Test 2: Date ISO format mein aur day/month order sahi hona chahiye
def test_date_format_is_correct():
    df = get_clean_data()

    assert df.loc[0, "created_at"] == "2017-10-11T06:55:44Z"


# Test 3: Original rows delete nahi honi chahiye
def test_no_rows_are_deleted():
    df = get_clean_data()

    assert len(df) == 93


# Test 4: Missing relationship values preserve honi chahiye
def test_missing_relationship_ids_are_preserved():
    df = get_clean_data()

    assert df["response_tweet_id"].isna().sum() == 28
    assert df["in_response_to_tweet_id"].isna().sum() == 25


# Test 5: Author IDs string honi chahiye
def test_author_ids_are_strings():
    df = get_clean_data()

    assert is_string_dtype(df["author_id"])


# Test 6: Reply IDs nullable integers honi chahiye
def test_reply_ids_are_nullable_integers():
    df = get_clean_data()

    assert is_integer_dtype(df["in_response_to_tweet_id"].dtype)
    assert str(df["in_response_to_tweet_id"].dtype) == "Int64"


# Test 7: Multiple response IDs preserve honi chahiye
def test_multiple_response_ids_are_preserved():
    df = get_clean_data()

    assert "119236" in df["response_tweet_id"].values


# Test 8: Extra spaces remove honi chahiye
def test_extra_spaces_are_removed():
    df = pd.DataFrame({
        "tweet_id": ["1"],
        "author_id": ["user1"],
        "inbound": [True],
        "created_at": ["Wed Oct 11 06:55:44 +0000 2017"],
        "text": ["  I need    help with my order  "],
        "response_tweet_id": [None],
        "in_response_to_tweet_id": [None],
    })

    cleaned_df = clean_dataframe(df)

    assert cleaned_df.loc[0, "text"] == "I need help with my order"
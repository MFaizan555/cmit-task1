
import html
from pathlib import Path

import pandas as pd


def clean_dataframe(df):
    """
    Clean customer support conversation data.
    """

    df = df.copy()

    # Rule 1: Decode HTML entities in messages
    df["text"] = df["text"].map(
        lambda value: html.unescape(value)
        if pd.notna(value) else value
    )
    
    # Task 7: Normalize extra spaces
    df["text"] = df["text"].map(
    lambda value: " ".join(value.split()) if pd.notna(value) else value
    )

    # Rule 2: Convert dates into UTC ISO format
    dates = pd.to_datetime(
        df["created_at"],
        format="%a %b %d %H:%M:%S %z %Y",
        #format="%a %d %b %H:%M:%S %z %Y", #Incorrect format in the original data, so we need to adjust it
        utc=True,
        errors="raise"
    )

    df["created_at"] = dates.dt.strftime(
        "%Y-%m-%dT%H:%M:%SZ"
    )

    # Rule 3: Preserve mixed customer/company IDs as strings
    df["author_id"] = df["author_id"].astype("string")

    # Rule 4: Preserve response IDs as strings
    # because one field can contain multiple IDs
    df["response_tweet_id"] = df["response_tweet_id"].astype("string")

    # Rule 5: Convert reply IDs to nullable integers
    df["in_response_to_tweet_id"] = (
        pd.to_numeric(
            df["in_response_to_tweet_id"],
            errors="raise"
        ).astype("Int64")
    )

    return df


def main():
    base_dir = Path(__file__).resolve().parent

    input_file = base_dir / "data" / "sample.csv"
    output_file = base_dir / "data" / "clean.csv"

    # Read original dataset
    df = pd.read_csv(
        input_file,
        dtype={
            "author_id": "string",
            "response_tweet_id": "string",
            "in_response_to_tweet_id": "Int64"
        }
    )

    print("Original rows:", len(df))

    # Clean dataset
    clean_df = clean_dataframe(df)

    # Save cleaned dataset
    clean_df.to_csv(output_file, index=False)

    print("Cleaned rows:", len(clean_df))
    print("Cleaned file saved:", output_file)
    print("Cleaning completed successfully!")


if __name__ == "__main__":
    main()

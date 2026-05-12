import glob
import json
import os

import pandas as pd

from cleaning.transformations import (
    clean_price,
    clean_discount,
    clean_rating,
    clean_review_count,
    standardize_brand
)


RAW_DATA_PATH = "data/raw/*.json"

OUTPUT_PATH = "data/cleaned/cleaned_products.csv"


def load_raw_data():

    all_data = []

    files = glob.glob(RAW_DATA_PATH)

    for file_path in files:

        with open(file_path, "r", encoding="utf-8") as file:

            data = json.load(file)

            all_data.extend(data)

    return pd.DataFrame(all_data)


def clean_data(df):

    df = df.copy()

    # Remove duplicates
    df.drop_duplicates(
        subset=["product_url"],
        inplace=True
    )

    # Clean prices
    df["current_price"] = df["current_price"].apply(
        clean_price
    )

    df["original_price"] = df["original_price"].apply(
        clean_price
    )

    # Clean discount
    df["discount_percentage"] = (
        df["discount_percentage"].apply(
            clean_discount
        )
    )

    # Clean ratings
    df["rating"] = df["rating"].apply(
        clean_rating
    )

    # Clean review counts
    df["review_count"] = df["review_count"].apply(
        clean_review_count
    )

    # Standardize brand names
    df["brand"] = df["brand"].apply(
        standardize_brand
    )

    # Fill missing product names
    df["product_name"] = df[
        "product_name"
    ].fillna("Unknown Product")

    # Standardize timestamps
    df["scraped_at"] = pd.to_datetime(
        df["scraped_at"],
        errors="coerce"
    )

    return df


def save_clean_data(df):

    os.makedirs(
        "data/cleaned",
        exist_ok=True
    )

    df.to_csv(
        OUTPUT_PATH,
        index=False
    )

    print(
        f"Cleaned data saved to {OUTPUT_PATH}"
    )


def run_cleaning_pipeline():

    print("Loading raw data...")

    raw_df = load_raw_data()

    print(
        f"Loaded {len(raw_df)} records"
    )

    cleaned_df = clean_data(raw_df)

    print(
        f"Cleaned dataset contains "
        f"{len(cleaned_df)} records"
    )

    save_clean_data(cleaned_df)

    return cleaned_df


if __name__ == "__main__":

    run_cleaning_pipeline()
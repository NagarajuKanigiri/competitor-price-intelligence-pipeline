import pandas as pd

from database.db import (
    SessionLocal
)

from database.queries import (
    insert_product
)


CLEANED_DATA_PATH = (
    "data/cleaned/cleaned_products.csv"
)


def load_cleaned_data():

    return pd.read_csv(
        CLEANED_DATA_PATH
    )


def insert_data_into_db(df):

    db = SessionLocal()

    inserted_count = 0
    updated_count = 0

    try:

        for _, row in df.iterrows():

            product_data = row.to_dict()

            result = insert_product(
                db,
                product_data
            )

            if result == "inserted":
                inserted_count += 1

            elif result == "updated":
                updated_count += 1

        print(
            f"Inserted: {inserted_count}"
        )

        print(
            f"Updated: {updated_count}"
        )

    finally:

        db.close()


def run_database_pipeline():

    print(
        "Loading cleaned CSV..."
    )

    df = load_cleaned_data()

    print(
        f"Loaded {len(df)} rows"
    )

    insert_data_into_db(df)

    print(
        "Database pipeline completed"
    )


if __name__ == "__main__":

    run_database_pipeline()
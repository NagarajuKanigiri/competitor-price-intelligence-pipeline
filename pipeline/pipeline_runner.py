from scraper.scraper import main as run_scraper

from cleaning.clean_data import (
    run_cleaning_pipeline
)

from database.load_data import (
    run_database_pipeline
)


def run_pipeline():

    print(
        "\n========== PIPELINE STARTED ==========\n"
    )

    # Step 1 — Scrape latest data
    run_scraper()

    # Step 2 — Clean data
    run_cleaning_pipeline()

    # Step 3 — Load into PostgreSQL
    run_database_pipeline()

    print(
        "\n========== PIPELINE COMPLETED ==========\n"
    )


if __name__ == "__main__":

    run_pipeline()
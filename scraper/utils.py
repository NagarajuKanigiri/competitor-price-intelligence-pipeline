import json
import logging
import os
import time

from datetime import datetime


LOG_DIR = "logs"

os.makedirs(LOG_DIR, exist_ok=True)

logging.basicConfig(
    filename=f"{LOG_DIR}/scraper.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def log_info(message: str):
    logging.info(message)
    print(f"[INFO] {message}")


def log_error(message: str):
    logging.error(message)
    print(f"[ERROR] {message}")


def save_raw_data(data, category):

    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")

    output_path = f"data/raw/{category}_{timestamp}.json"

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    log_info(f"Raw data saved to {output_path}")


def delay(seconds):
    time.sleep(seconds)
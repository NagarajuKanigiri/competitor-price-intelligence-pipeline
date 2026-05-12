import pandas as pd


def clean_price(value):

    if pd.isna(value):
        return None

    try:
        return float(value)
    except (ValueError, TypeError):
        return None


def clean_discount(value):

    if pd.isna(value):
        return 0

    if isinstance(value, str):

        cleaned = (
            value.replace("%", "")
            .replace("off", "")
            .strip()
        )

        try:
            return float(cleaned)
        except ValueError:
            return 0

    return 0


def clean_rating(value):

    if pd.isna(value):
        return None

    try:
        return float(value)
    except (ValueError, TypeError):
        return None


def clean_review_count(value):

    if pd.isna(value):
        return 0

    if isinstance(value, str):

        digits = "".join(
            char for char in value
            if char.isdigit()
        )

        try:
            return int(digits)
        except ValueError:
            return 0

    return 0


def standardize_brand(brand):

    if pd.isna(brand):
        return "Unknown"

    return str(brand).strip().title()
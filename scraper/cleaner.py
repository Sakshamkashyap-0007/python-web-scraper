import pandas as pd
import logging

logger = logging.getLogger("scraper.cleaner")


def clean_data(records):
    """
    Clean and validate scraped data.
    Args:
        records (list[dict]): Raw scraped data.
    Returns:
        pd.DataFrame: Cleaned data.
    """
    df = pd.DataFrame(records)
    # Remove duplicates
    df = df.drop_duplicates()
    # Normalize text fields
    for col in ["title", "location", "company"]:
        if col in df:
            df[col] = df[col].fillna("").str.strip().str.lower()
    # Handle nulls
    df = df.fillna("")
    # Convert price/salary to numeric
    if "price" in df:
        df["price"] = df["price"].str.replace(r"[^\d.]", "", regex=True)
        df["price"] = pd.to_numeric(df["price"], errors="coerce")
    return df

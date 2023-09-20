import pandas as pd
from scripts.utils_logging import get_logger
logger = get_logger(__name__)

def transform_bets():
    df = pd.read_csv("data_bets_raw.csv")
    df["bet_amount"] = df["bet_amount"].astype(float)
    df["created_at"] = pd.to_datetime(df["created_at"])
    df["user_id"] = df["user_id"].astype(str).str.strip()
    df.drop_duplicates(subset=["bet_id"], inplace=True)
    df.to_csv("data_bets_clean.csv", index=False)
    logger.info("Transformed %d rows into data_bets_clean.csv", len(df))
    return df

if __name__ == "__main__":
    transform_bets()

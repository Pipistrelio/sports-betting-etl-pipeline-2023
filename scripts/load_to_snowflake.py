import os, pandas as pd
from scripts.utils_logging import get_logger
logger = get_logger(__name__)

def _snowflake_creds_present():
    return all(os.getenv(k) for k in ["SNOWFLAKE_USER","SNOWFLAKE_PASS","SNOWFLAKE_ACCOUNT"])

def load_bets_to_snowflake():
    df = pd.read_csv("data_bets_clean.csv")

    if not _snowflake_creds_present():
        os.makedirs("out", exist_ok=True)
        out = "out/bets_loaded.csv"
        df.to_csv(out, index=False)
        logger.info("Snowflake creds not set; wrote %d rows to %s", len(df), out)
        return

    import snowflake.connector
    conn = snowflake.connector.connect(
        user=os.getenv("SNOWFLAKE_USER"),
        password=os.getenv("SNOWFLAKE_PASS"),
        account=os.getenv("SNOWFLAKE_ACCOUNT"),
        warehouse=os.getenv("SNOWFLAKE_WAREHOUSE", "ANALYTICS_WH"),
        database=os.getenv("SNOWFLAKE_DATABASE", "SPORTS_DB"),
        schema=os.getenv("SNOWFLAKE_SCHEMA", "PUBLIC"),
    )
    cs = conn.cursor()
    try:
        for _, r in df.iterrows():
            cs.execute(
                "INSERT INTO BETS (BET_ID, USER_ID, EVENT_ID, BET_AMOUNT, CREATED_AT) VALUES (%s,%s,%s,%s,%s)",
                (r["bet_id"], r["user_id"], r["event_id"], float(r["bet_amount"]), str(r["created_at"]))
            )
        conn.commit()
        logger.info("Loaded %d rows into Snowflake BETS", len(df))
    finally:
        cs.close(); conn.close()

if __name__ == "__main__":
    load_bets_to_snowflake()


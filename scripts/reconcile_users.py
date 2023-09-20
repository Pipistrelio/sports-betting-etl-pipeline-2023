import os, pandas as pd
from scripts.utils_logging import get_logger
logger = get_logger(__name__)

def reconcile_users():
    base = os.path.join(os.path.dirname(__file__), "..", "sample_data")
    legacy = pd.read_csv(os.path.join(base, "legacy_users.csv"))
    new = pd.read_csv(os.path.join(base, "new_users.csv"))
    merged = pd.merge(legacy, new, how="outer", on="email", suffixes=("_legacy", "_new"))
    merged.drop_duplicates(subset=["email"], inplace=True)
    merged.to_csv("merged_users.csv", index=False)
    logger.info("Merged to %d unique emails", len(merged))
    return merged

if __name__ == "__main__":
    reconcile_users()

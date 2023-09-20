import os, json, pandas as pd
from scripts.utils_logging import get_logger

logger = get_logger(__name__)

def extract_bets():
    """
    Если BETS_API_URL не задан, читаем локальный sample JSON,
    чтобы репозиторий запускался офлайн.
    """
    sample = os.path.join(os.path.dirname(__file__), "..", "sample_data", "bets.json")
    api_url = os.getenv("BETS_API_URL")

    if not api_url:
        with open(sample, "r") as f:
            data = json.load(f)
        df = pd.DataFrame(data["bets"])
        logger.info("Loaded %d bets from sample_data/bets.json", len(df))
    else:
        import requests
        r = requests.get(api_url, timeout=20)
        r.raise_for_status()
        df = pd.DataFrame(r.json()["bets"])
        logger.info("Loaded %d bets from API %s", len(df), api_url)

    df.to_csv("data_bets_raw.csv", index=False)
    return df

if __name__ == "__main__":
    extract_bets()

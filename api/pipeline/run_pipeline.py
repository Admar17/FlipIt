# api/pipeline/run_pipeline.py

import sys
import time
import logging
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from db.database import init_db, log_pipeline_run, get_connection
from pipeline.fetch_ebay import fetch_all_ebay_data
from pipeline.fetch_prices import fetch_all_prices
from pipeline.calculate_str import calculate_and_store_signals

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)


def load_cards() -> list:
    with get_connection() as conn:
        rows = conn.execute("SELECT id, name FROM cards").fetchall()
    return [dict(r) for r in rows]


def daily_job():
    start = time.time()
    logging.info("Pipeline starting")
    init_db()

    try:
        cards      = load_cards()
        logging.info(f"Loaded {len(cards)} cards")

        ebay_data  = fetch_all_ebay_data(cards)
        logging.info(f"eBay data: {len(ebay_data)} cards fetched")

        price_data = fetch_all_prices(cards)
        logging.info(f"Price data: {len(price_data)} cards fetched")

        processed  = calculate_and_store_signals(ebay_data, price_data)
        duration   = round(time.time() - start, 1)

        log_pipeline_run(processed, errors=0, duration=duration, status="success")
        logging.info(f"Pipeline complete — {processed} cards in {duration}s")

    except Exception as e:
        duration = round(time.time() - start, 1)
        log_pipeline_run(0, errors=1, duration=duration, status="failed", notes=str(e))
        logging.error(f"Pipeline failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    daily_job()

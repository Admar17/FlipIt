# api/pipeline/fetch_prices.py

import os
import time
import logging
import requests
from typing import Optional

PRICE_API_KEY  = os.environ.get("POKEMONPRICETRACKER_API_KEY", "")
PRICE_BASE_URL = os.environ.get("POKEMONPRICETRACKER_BASE_URL",
                                "https://api.pokemonpricetracker.com/v1")
SLEEP_BETWEEN_CALLS = 0.5   # DO NOT REMOVE


def fetch_card_price(card_id: str) -> Optional[dict]:
    """
    Fetch current NM price and 7d change for one card.
    Returns dict with price_usd and price_7d_change, or None on failure.
    """
    try:
        r = requests.get(
            f"{PRICE_BASE_URL}/cards",
            params={"id": card_id, "condition": "NM"},
            headers={"Authorization": f"Bearer {PRICE_API_KEY}"},
            timeout=10
        )
        r.raise_for_status()
        data = r.json()
        time.sleep(SLEEP_BETWEEN_CALLS)   # DO NOT REMOVE
        return {
            "price_usd":       float(data.get("current_price", 0)),
            "price_7d_change": float(data.get("7_day_change", 0))
        }
    except Exception as e:
        logging.error(f"Price fetch failed for {card_id}: {e}")
        return None


def fetch_all_prices(cards: list) -> dict:
    """
    cards: list of dicts with 'id' key
    Returns dict keyed by card_id
    """
    results = {}
    for card in cards:
        data = fetch_card_price(card["id"])
        if data:
            results[card["id"]] = data
        else:
            logging.warning(f"Skipping price for {card['id']}")
    return results

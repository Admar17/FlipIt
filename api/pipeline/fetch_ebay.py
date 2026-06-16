# api/pipeline/fetch_ebay.py

import os
import time
import logging
import requests
from typing import Optional

EBAY_APP_ID    = os.environ.get("EBAY_APP_ID", "")
FINDING_API_URL = "https://svcs.ebay.com/services/search/FindingService/v1"
SLEEP_BETWEEN_CALLS = 0.5   # DO NOT REMOVE — rate limit compliance

logging.basicConfig(level=logging.INFO)


def _ebay_params(operation: str, keywords: str, sold_only: bool = False) -> dict:
    params = {
        "OPERATION-NAME":        operation,
        "SERVICE-VERSION":       "1.0.0",
        "SECURITY-APPNAME":      EBAY_APP_ID,
        "RESPONSE-DATA-FORMAT":  "JSON",
        "keywords":              keywords,
        "paginationInput.entriesPerPage": "50",
        "itemFilter(0).name":    "MinPrice",
        "itemFilter(0).value":   "5",
        "itemFilter(0).paramName":  "Currency",
        "itemFilter(0).paramValue": "USD",
        "sortOrder":             "EndTimeSoonest"
    }
    if sold_only:
        params["itemFilter(1).name"]  = "SoldItemsOnly"
        params["itemFilter(1).value"] = "true"
    return params


def fetch_card_ebay_data(card_name: str, card_id: str) -> Optional[dict]:
    """
    Fetch active listing count and 7-day sold listing count for one card.
    Returns dict with active_count and sold_count, or None on failure.
    """
    keywords = f"{card_name} pokemon card NM"

    try:
        # Active listings
        r_active = requests.get(
            FINDING_API_URL,
            params=_ebay_params("findItemsAdvanced", keywords, sold_only=False),
            timeout=10
        )
        r_active.raise_for_status()
        active_data = r_active.json()
        active_count = int(
            active_data
            .get("findItemsAdvancedResponse", [{}])[0]
            .get("paginationOutput", [{}])[0]
            .get("totalEntries", [0])[0]
        )

        time.sleep(SLEEP_BETWEEN_CALLS)   # DO NOT REMOVE

        # Sold listings (completed)
        r_sold = requests.get(
            FINDING_API_URL,
            params=_ebay_params("findCompletedItems", keywords, sold_only=True),
            timeout=10
        )
        r_sold.raise_for_status()
        sold_data = r_sold.json()
        sold_count = int(
            sold_data
            .get("findCompletedItemsResponse", [{}])[0]
            .get("paginationOutput", [{}])[0]
            .get("totalEntries", [0])[0]
        )

        time.sleep(SLEEP_BETWEEN_CALLS)   # DO NOT REMOVE

        return {"active_count": active_count, "sold_count": sold_count}

    except Exception as e:
        logging.error(f"eBay fetch failed for {card_id} ({card_name}): {e}")
        return None


def fetch_all_ebay_data(cards: list) -> dict:
    """
    Fetch eBay data for all cards.
    cards: list of dicts with 'id' and 'name' keys
    Returns dict keyed by card_id
    """
    results = {}
    for card in cards:
        data = fetch_card_ebay_data(card["name"], card["id"])
        if data:
            results[card["id"]] = data
        else:
            logging.warning(f"Skipping {card['id']} — eBay fetch returned None")
    return results

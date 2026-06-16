# api/pipeline/calculate_str.py

import logging
from datetime import date, timedelta
from typing import Optional
from db.database import get_connection
from utils.signals import assign_signal


def calculate_str(sold: int, active: int) -> float:
    total = sold + active
    return sold / total if total > 0 else 0.0


def get_yesterday_str(card_id: str) -> Optional[float]:
    yesterday = (date.today() - timedelta(days=1)).isoformat()
    with get_connection() as conn:
        row = conn.execute("""
            SELECT str_7d FROM card_snapshots
            WHERE card_id = ? AND snapshot_date = ?
        """, [card_id, yesterday]).fetchone()
    return float(row["str_7d"]) if row else None


def get_str_30d(card_id: str) -> Optional[float]:
    thirty_days_ago = (date.today() - timedelta(days=30)).isoformat()
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT str_7d FROM card_snapshots
            WHERE card_id = ? AND snapshot_date >= ?
            ORDER BY snapshot_date DESC
        """, [card_id, thirty_days_ago]).fetchall()
    if not rows:
        return None
    values = [float(r["str_7d"]) for r in rows if r["str_7d"] is not None]
    return sum(values) / len(values) if values else None


def calculate_and_store_signals(ebay_data: dict, price_data: dict) -> int:
    """
    Combine eBay velocity and price data, calculate STR, assign signals,
    write to card_snapshots. Returns count of cards successfully processed.
    """
    today = date.today().isoformat()
    processed = 0

    with get_connection() as conn:
        for card_id, ebay in ebay_data.items():
            price = price_data.get(card_id)
            if not price:
                logging.warning(f"No price data for {card_id}, skipping snapshot")
                continue

            sold   = ebay.get("sold_count", 0)
            active = ebay.get("active_count", 0)
            str_7d = calculate_str(sold, active)

            yesterday_str = get_yesterday_str(card_id)
            str_7d_delta  = (str_7d - yesterday_str) if yesterday_str is not None else 0.0
            str_30d       = get_str_30d(card_id)

            signal = assign_signal(str_7d_delta, price["price_7d_change"] / 100)

            try:
                conn.execute("""
                    INSERT OR IGNORE INTO card_snapshots
                    (card_id, snapshot_date, price_usd, price_7d_change,
                     active_listings, sold_listings, str_7d, str_30d,
                     str_7d_delta, signal)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, [
                    card_id, today,
                    price["price_usd"], price["price_7d_change"],
                    active, sold,
                    round(str_7d, 4),
                    round(str_30d, 4) if str_30d else None,
                    round(str_7d_delta, 4),
                    signal
                ])
                processed += 1
            except Exception as e:
                logging.error(f"DB write failed for {card_id}: {e}")

        conn.commit()

    return processed

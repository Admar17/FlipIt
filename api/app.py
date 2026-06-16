# api/app.py

import os
from flask import Flask, jsonify, request, abort
from flask_cors import CORS
from db.database import get_connection, init_db
from utils.deal_score import score_deal
from utils.negotiation import generate_script

app = Flask(__name__)

# CORS — list all allowed origins explicitly
# In production, replace with your actual Vercel domain
ALLOWED_ORIGINS = [
    "http://localhost:5173",
    "http://localhost:3000",
    os.environ.get("FRONTEND_URL", "https://your-app.vercel.app")
]
CORS(app, origins=ALLOWED_ORIGINS, supports_credentials=False)

# Initialise DB on startup
with app.app_context():
    init_db()

# ── Routes ──────────────────────────────────────────────────────────────────


@app.route("/api/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/api/cards")
def get_cards():
    """Return all cards with latest snapshot data. Optional ?signal=BUY|EXIT|HOLD filter."""
    signal_filter = request.args.get("signal", "").upper() or None

    query = """
        SELECT
            c.id, c.name, c.set_name, c.rarity, c.tier,
            s.price_usd, s.price_7d_change,
            s.active_listings, s.sold_listings,
            s.str_7d, s.str_30d, s.str_7d_delta,
            s.signal, s.snapshot_date
        FROM cards c
        JOIN card_snapshots s ON c.id = s.card_id
        WHERE s.snapshot_date = (
            SELECT MAX(snapshot_date) FROM card_snapshots WHERE card_id = c.id
        )
    """
    params = []
    if signal_filter in ("BUY", "EXIT", "HOLD"):
        query += " AND s.signal = ?"
        params.append(signal_filter)

    query += " ORDER BY s.str_7d_delta DESC"

    with get_connection() as conn:
        rows = conn.execute(query, params).fetchall()

    return jsonify([dict(r) for r in rows])


@app.route("/api/cards/<card_id>")
def get_card_detail(card_id: str):
    """Return card metadata + last 30 days of snapshot history."""
    with get_connection() as conn:
        card = conn.execute(
            "SELECT * FROM cards WHERE id = ?", [card_id]
        ).fetchone()

        if not card:
            abort(404, description=f"Card {card_id} not found")

        history = conn.execute("""
            SELECT snapshot_date, price_usd, str_7d, str_7d_delta,
                   active_listings, sold_listings, signal
            FROM card_snapshots
            WHERE card_id = ?
            ORDER BY snapshot_date DESC
            LIMIT 30
        """, [card_id]).fetchall()

    return jsonify({
        "card":    dict(card),
        "history": [dict(r) for r in history]
    })


@app.route("/api/evaluate", methods=["POST"])
def evaluate_deal():
    """
    Calculate deal score for a local card purchase.

    Request body (JSON):
        asking_price: float  (required)
        card_name:    str    (required)
        ebay_nm_price: float (optional — fetched from DB if card_id provided)
        card_id:      str    (optional)
        condition:    str    default 'NM'
        channel:      str    default 'ebay'
    """
    data = request.get_json(silent=True)
    if not data:
        abort(400, description="Request body must be JSON")

    asking_price = data.get("asking_price")
    card_name    = data.get("card_name")

    if not asking_price or not card_name:
        abort(400, description="asking_price and card_name are required")

    # Try to get eBay price from DB if card_id provided
    ebay_nm_price = data.get("ebay_nm_price")
    card_id       = data.get("card_id")

    if not ebay_nm_price and card_id:
        with get_connection() as conn:
            row = conn.execute("""
                SELECT price_usd FROM card_snapshots
                WHERE card_id = ?
                ORDER BY snapshot_date DESC LIMIT 1
            """, [card_id]).fetchone()
        if row:
            ebay_nm_price = float(row["price_usd"])

    if not ebay_nm_price:
        abort(400, description="ebay_nm_price required (or provide card_id to look up from DB)")

    condition = data.get("condition", "NM").upper()
    channel   = data.get("channel", "ebay").lower()

    result = score_deal(
        asking_price=float(asking_price),
        ebay_nm_price=float(ebay_nm_price),
        condition=condition,
        channel=channel
    )

    result["negotiation_script"] = generate_script(
        result["recommended_offer"],
        result["seller_true_net"]
    )
    result["card_name"] = card_name

    # Log evaluation
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO deal_evaluations
            (card_name, asking_price, condition, sale_channel,
             ebay_price_nm, recommended_offer, margin_pct, deal_score)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, [
            card_name, float(asking_price), condition, channel,
            float(ebay_nm_price), result["recommended_offer"],
            result["margin_pct"], result["deal_score"]
        ])
        conn.commit()

    return jsonify(result)


@app.route("/api/summary")
def get_summary():
    """Return today's signal counts and last refresh timestamp."""
    from datetime import date
    today = date.today().isoformat()

    with get_connection() as conn:
        counts = conn.execute("""
            SELECT signal, COUNT(*) as count
            FROM card_snapshots
            WHERE snapshot_date = ?
            GROUP BY signal
        """, [today]).fetchall()

        last_refresh = conn.execute("""
            SELECT MAX(created_at) as ts FROM card_snapshots
        """).fetchone()

    count_map = {r["signal"]: r["count"] for r in counts}

    return jsonify({
        "buy_count":       count_map.get("BUY", 0),
        "exit_count":      count_map.get("EXIT", 0),
        "hold_count":      count_map.get("HOLD", 0),
        "total_cards":     sum(count_map.values()),
        "last_refresh":    last_refresh["ts"] if last_refresh else None,
        "snapshot_date":   today
    })


if __name__ == "__main__":
    app.run(debug=False, port=5000)

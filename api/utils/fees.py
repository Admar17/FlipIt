# api/utils/fees.py
# DO NOT CHANGE THESE VALUES

PLATFORM_FEES = {
    "ebay": {
        "final_value_fee":    0.1290,
        "payment_processing": 0.0030,
        "shipping_estimate":  5.00,
        "label": "eBay"
    },
    "tcgplayer": {
        "final_value_fee":    0.1025,
        "payment_processing": 0.0,
        "shipping_estimate":  4.00,
        "label": "TCGPlayer"
    },
    "local": {
        "final_value_fee":    0.0,
        "payment_processing": 0.0,
        "shipping_estimate":  0.0,
        "label": "Local cash"
    }
}

CONDITION_MULTIPLIERS = {
    "NM":  1.00,
    "LP":  0.80,
    "MP":  0.60,
    "HP":  0.40,
    "DMG": 0.20
}


def true_net(sale_price: float, channel: str) -> float:
    """Calculate actual proceeds after all fees and shipping."""
    if channel not in PLATFORM_FEES:
        raise ValueError(f"Unknown channel: {channel}")
    fees = PLATFORM_FEES[channel]
    gross_fees = sale_price * (fees["final_value_fee"] + fees["payment_processing"])
    return sale_price - gross_fees - fees["shipping_estimate"]


def recommended_offer(ebay_nm_price: float, target_margin: float = 0.30) -> float:
    """
    Max offer price to achieve target margin after eBay exit fees.
    DO NOT CHANGE default target_margin = 0.30
    """
    net = true_net(ebay_nm_price, "ebay")
    return round(net * (1 - target_margin), 2)

# api/utils/signals.py
# DO NOT CHANGE THESE VALUES

BUY_STR_SPIKE_THRESHOLD   = 0.20   # STR must rise >20% WoW for BUY
EXIT_STR_DROP_THRESHOLD   = 0.15   # STR must fall >15% WoW for EXIT
BUY_REQUIRES_FLAT_PRICE   = True   # price must be flat or declining for BUY
EXIT_REQUIRES_RISING_PRICE = True  # price must be rising for EXIT


def assign_signal(str_7d_delta: float, price_7d_change: float) -> str:
    """
    Assign BUY/EXIT/HOLD signal based on STR delta and price change.

    Args:
        str_7d_delta: week-over-week change in STR (e.g. 0.25 = +25%)
        price_7d_change: week-over-week price change as decimal (e.g. 0.05 = +5%)

    Returns:
        'BUY' | 'EXIT' | 'HOLD'
    """
    price_flat_or_down = price_7d_change <= 0.02   # allow up to +2% as "flat"
    price_rising       = price_7d_change > 0.02

    if str_7d_delta >= BUY_STR_SPIKE_THRESHOLD and price_flat_or_down:
        return "BUY"
    if str_7d_delta <= -EXIT_STR_DROP_THRESHOLD and price_rising:
        return "EXIT"
    return "HOLD"

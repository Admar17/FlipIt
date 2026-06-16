# api/utils/deal_score.py
# DO NOT CHANGE score thresholds or labels

from utils.fees import true_net, recommended_offer, CONDITION_MULTIPLIERS


def score_deal(asking_price: float, ebay_nm_price: float,
               condition: str = "NM", channel: str = "ebay") -> dict:
    """
    Score a local card deal.

    Returns dict with:
        ebay_nm_price, condition_price, seller_true_net,
        your_true_net, margin_pct, recommended_offer, deal_score
    """
    condition_price  = ebay_nm_price * CONDITION_MULTIPLIERS.get(condition, 1.0)
    seller_true_net  = true_net(condition_price, "ebay")
    your_gross       = true_net(condition_price, "ebay")
    your_true_net    = your_gross - asking_price
    margin_pct       = (your_true_net / asking_price) if asking_price > 0 else 0
    rec_offer        = recommended_offer(condition_price)

    # DO NOT CHANGE these thresholds or labels
    if margin_pct < 0:
        score = "PASS"
    elif margin_pct < 0.10:
        score = "THIN"
    elif margin_pct < 0.25:
        score = "GOOD"
    else:
        score = "STRONG"

    return {
        "ebay_nm_price":      round(ebay_nm_price, 2),
        "condition_price":    round(condition_price, 2),
        "seller_true_net":    round(seller_true_net, 2),
        "your_true_net":      round(your_true_net, 2),
        "margin_pct":         round(margin_pct * 100, 1),
        "recommended_offer":  rec_offer,
        "deal_score":         score
    }

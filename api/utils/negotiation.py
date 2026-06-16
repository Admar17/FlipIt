# api/utils/negotiation.py


def generate_script(recommended_offer: float, seller_true_net: float) -> str:
    return (
        f"\"I can do ${recommended_offer:.0f} cash right now. "
        f"That's actually close to what you'd net after eBay's fees and shipping — "
        f"and you don't have to wait for a buyer or pack anything. "
        f"I'm ready to meet today.\""
    )

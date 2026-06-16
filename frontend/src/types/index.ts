// frontend/src/types/index.ts

export interface Card {
  id: string
  name: string
  set_name: string
  rarity: string
  tier: string
  price_usd: number
  price_7d_change: number
  active_listings: number
  sold_listings: number
  str_7d: number
  str_30d: number
  str_7d_delta: number
  signal: 'BUY' | 'EXIT' | 'HOLD'
  snapshot_date: string
}

export interface CardHistory {
  snapshot_date: string
  price_usd: number
  str_7d: number
  str_7d_delta: number
  active_listings: number
  sold_listings: number
  signal: 'BUY' | 'EXIT' | 'HOLD'
}

export interface CardDetail {
  card: Card
  history: CardHistory[]
}

export interface Summary {
  buy_count: number
  exit_count: number
  hold_count: number
  total_cards: number
  last_refresh: string | null
  snapshot_date: string
}

export interface EvaluatorResult {
  card_name: string
  ebay_nm_price: number
  condition_price: number
  seller_true_net: number
  your_true_net: number
  margin_pct: number
  recommended_offer: number
  deal_score: 'PASS' | 'THIN' | 'GOOD' | 'STRONG'
  negotiation_script: string
}

-- api/db/schema.sql

CREATE TABLE IF NOT EXISTS cards (
    id          TEXT PRIMARY KEY,
    name        TEXT NOT NULL,
    set_name    TEXT,
    set_code    TEXT,
    rarity      TEXT,
    tier        TEXT DEFAULT 'chase'
);

CREATE TABLE IF NOT EXISTS card_snapshots (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    card_id         TEXT NOT NULL,
    snapshot_date   DATE NOT NULL,
    price_usd       REAL,
    price_7d_change REAL,
    active_listings INTEGER,
    sold_listings   INTEGER,
    str_7d          REAL,
    str_30d         REAL,
    str_7d_delta    REAL,
    signal          TEXT CHECK(signal IN ('BUY','EXIT','HOLD')),
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (card_id) REFERENCES cards(id)
);

CREATE TABLE IF NOT EXISTS deal_evaluations (
    id                  INTEGER PRIMARY KEY AUTOINCREMENT,
    card_name           TEXT NOT NULL,
    asking_price        REAL NOT NULL,
    condition           TEXT CHECK(condition IN ('NM','LP','MP','HP','DMG')),
    sale_channel        TEXT CHECK(sale_channel IN ('ebay','tcgplayer','local')),
    ebay_price_nm       REAL,
    recommended_offer   REAL,
    margin_pct          REAL,
    deal_score          TEXT CHECK(deal_score IN ('PASS','THIN','GOOD','STRONG')),
    evaluated_at        TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS pipeline_log (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    run_date        DATE NOT NULL,
    cards_processed INTEGER DEFAULT 0,
    errors          INTEGER DEFAULT 0,
    duration_secs   REAL,
    status          TEXT CHECK(status IN ('success','partial','failed')),
    notes           TEXT,
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_snapshots_date ON card_snapshots(snapshot_date);
CREATE INDEX IF NOT EXISTS idx_snapshots_card ON card_snapshots(card_id);
CREATE UNIQUE INDEX IF NOT EXISTS idx_snap_card_date ON card_snapshots(card_id, snapshot_date);

# api/db/seed.py

import csv
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from db.database import get_connection, init_db


def seed_cards():
    init_db()
    csv_path = Path(__file__).parent.parent / "data" / "card_list.csv"
    with get_connection() as conn:
        with open(csv_path, newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                conn.execute("""
                    INSERT OR IGNORE INTO cards (id, name, set_name, set_code, rarity, tier)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, [row["id"], row["name"], row["set_name"],
                      row["set_code"], row["rarity"], row["tier"]])
        conn.commit()
    print(f"Seeded cards from {csv_path}")


if __name__ == "__main__":
    seed_cards()

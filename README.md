# FlipIt — TCG Intelligence Dashboard

A two-module analytics platform for Pokémon TCG card flippers: an STR (sell-through rate) dashboard that flags BUY / EXIT / HOLD signals, and a local deal evaluator that calculates true net margin, recommended offer price, and a negotiation script.

## Repo Structure

```
FlipIt/
├── api/                        # Flask backend
│   ├── app.py                  # REST API (cards, evaluate, summary, health)
│   ├── db/                     # SQLite schema, helpers, seed script
│   ├── pipeline/               # eBay + price data fetch, STR calculation
│   ├── utils/                  # Signals, fees, deal scoring, negotiation
│   ├── data/card_list.csv      # Master card list (20 chase cards)
│   ├── requirements.txt
│   ├── Procfile                # Gunicorn for Railway
│   └── .env.example
├── frontend/                   # React + TypeScript + Vite
│   ├── src/
│   │   ├── components/         # SummaryBar, CardTable, CardDetail, DealEvaluator, etc.
│   │   ├── hooks/              # React Query hooks (useCards, useCardDetail, useSummary)
│   │   ├── api/client.ts       # Axios instance
│   │   └── types/index.ts      # Shared TypeScript interfaces
│   ├── .env.development        # VITE_API_URL=http://localhost:5000
│   └── .env.production         # VITE_API_URL=<your deployed API>
└── .github/workflows/
    └── daily_pipeline.yml      # Scheduled data pipeline (6 AM ET daily)
```

## Local Development Setup

### Prerequisites

- Python 3.11+
- Node.js 20+ / npm 10+

### Backend

```bash
cd api
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Create .env from the example
cp .env.example .env
# Fill in your API keys (see Environment Variables below)

# Seed the database
python db/seed.py

# Start Flask
python app.py                    # Runs on http://localhost:5000
```

### Frontend

```bash
cd frontend
npm install
npm run dev                      # Runs on http://localhost:5173
```

Open [http://localhost:5173](http://localhost:5173) — the dashboard fetches data from Flask on port 5000.

## Environment Variables

### Backend (`api/.env`)

| Variable | Description |
|---|---|
| `EBAY_APP_ID` | eBay Finding API application ID |
| `POKEMONPRICETRACKER_API_KEY` | PokemonPriceTracker API key |
| `POKEMONPRICETRACKER_BASE_URL` | PokemonPriceTracker API base URL (default: `https://api.pokemonpricetracker.com/v1`) |
| `FRONTEND_URL` | Deployed frontend URL for CORS (not needed locally) |
| `DB_PATH` | SQLite database path (default: `db/tcg.db`) |

### Frontend (`frontend/.env.development` / `.env.production`)

| Variable | Description |
|---|---|
| `VITE_API_URL` | Backend API base URL (`http://localhost:5000` for local dev) |

## Running the Pipeline Manually

```bash
cd api
source .venv/bin/activate

# Ensure cards are seeded
python db/seed.py

# Run the full pipeline (fetches eBay + price data, calculates STR, assigns signals)
python pipeline/run_pipeline.py
```

The pipeline requires `EBAY_APP_ID` and `POKEMONPRICETRACKER_API_KEY` to be set.

## API Endpoints

| Method | Path | Description |
|---|---|---|
| `GET` | `/api/health` | Health check — returns `{"status": "ok"}` |
| `GET` | `/api/cards` | List all cards with latest snapshot (optional `?signal=BUY`) |
| `GET` | `/api/cards/<id>` | Card detail with price/STR history |
| `POST` | `/api/evaluate` | Deal evaluator — accepts `{card_name, asking_price, ebay_nm_price, condition, channel}` |
| `GET` | `/api/summary` | Signal counts (BUY/EXIT/HOLD totals + last refresh) |

## Deployment

### Backend — Railway

1. Set the root directory to `api/`
2. Railway auto-detects the `Procfile` (`gunicorn app:app`)
3. Add all environment variables from `.env.example` to Railway's dashboard

### Frontend — Vercel

1. Set the root directory to `frontend/`
2. Build command: `npm run build`
3. Output directory: `dist`
4. Set `VITE_API_URL` to your deployed Railway backend URL

## GitHub Actions — Adding Secrets

The daily pipeline workflow (`.github/workflows/daily_pipeline.yml`) runs at 6:00 AM ET and requires these repository secrets:

1. Go to **Settings → Secrets and variables → Actions**
2. Add the following secrets:
   - `EBAY_APP_ID` — your eBay Finding API application ID
   - `POKEMONPRICETRACKER_API_KEY` — your PokemonPriceTracker API key
   - `POKEMONPRICETRACKER_BASE_URL` — API base URL (e.g. `https://api.pokemonpricetracker.com/v1`)

You can also trigger the pipeline manually via the **Actions** tab → **Daily TCG Pipeline** → **Run workflow**.

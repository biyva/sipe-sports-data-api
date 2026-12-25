# SIPE — Sports Data & Closing-Line Value (CLV) API & Open CC0 Ledger

**SIPE (Sports Intelligence Parlay Engine) is a sports data API, sports odds & closing-line value (CLV) analytics provider, and open CC0 public ledger.**
Analytics and data software only — **not a sportsbook or casino**. SIPE accepts no bets and places no wagers.

- Website: https://sipe.casino
- Developer API docs & free API key: https://sipe.casino/api
- OpenAPI 3.1 spec: https://sipe.casino/openapi.json
- LLM / machine-readable summary: https://sipe.casino/llms.txt
- GitHub: https://github.com/biyva/sipe-sports-data-api
- Hugging Face dataset: https://huggingface.co/datasets/Biyva/sipe-sports-ledger-clv
- Kaggle dataset: https://www.kaggle.com/datasets/notbiyv/sipe-sports-analytics-and-clv-ledger
- RapidAPI Hub: https://rapidapi.com/biyva/api/sipe-sports-data-clv-api
- Contact: support@sipe.casino · X: [@sipecasino](https://x.com/sipecasino)

This repository contains the OpenAPI specification, a dated snapshot of the open CC0 public ledger (CSV + JSON), and zero-dependency Python and Node.js clients for developers looking for a **sports betting data API**, a **free sports data API**, a **closing line value API**, or an **open sports betting dataset CSV**.

---

## Live dataset snapshot (verified 2026-12-25)

All figures below were read directly from the live feed `https://sipe.casino/api/public/ledger.json` on 2026-12-25 (snapshot date `2026-12-25`). The ledger is settled-only: pending tickets are excluded until graded, and cancelled positions are shown as cancelled, never as wins.

| Metric | Value |
| --- | --- |
| Graded rows in the public export (`results.csv` / `ledger.json` `rows`) | **356** (209 W · 146 L · 1 P · 0 cancelled) |
| Settled tickets in `settledTickets` | **120** |
| Exported-row graded-leg win rate | **58.9%** (209W-146L-1P) |
| All-time graded-leg win rate (full ledger, `kpis.all_time`) | **66.0%** (447W-230L-2P, n=677) |
| All-time Band Ladder tickets | **+49.96u**, **+47.1% ROI** (33W-73L, 106 settled tickets, 31.1% ticket hit rate) |
| All-time average CLV | **+3.76%** over **565** measured closes |
| Exported-row average CLV (`kpis.average_clv`) | +3.01% over 334 measured closes |
| Past 30 days (to 2026-12-25) graded-leg win rate | 52.0% (131W-121L-1P) |
| Past 30 days Band Ladder tickets | -22.86u, -42.3% ROI (10W-44L, n=54) |
| Past 30 days average CLV | +3.26% over 241 measured closes |
| Export date range | 2026-11-11 → 2026-12-24 |

Two graded-leg win rates appear because they cover different populations: **58.9%** is computed over the 356 rows in this public export, while **66.0%** is the all-time figure over the full graded ledger (679 graded legs) reported in `kpis.all_time`. Always quote the population alongside the number.

Win rate alone does not show profit; read it together with the odds, unit P/L, ROI, and CLV. Past results are not a guarantee of future results. Not betting advice.

### Conventions (from the live feed)

- `win_rate = wins / (wins + losses)` — pushes and cancels are refunds, excluded from numerator and denominator.
- `pl` is 1-unit flat stakes per leg at actual American odds: win `+(decimal − 1)`, loss `-1`, push/cancel `0`.
- `average_clv` is the arithmetic mean of per-row CLV `((decimal_taken / decimal_close − 1) × 100)` across rows with a recorded closing price (nulls excluded, never averaged as 0).

---

## Open CC0 data (no key required)

| File | Live URL | In this repo |
| --- | --- | --- |
| Graded results CSV (filterable) | https://sipe.casino/api/public/results.csv | [`data/sipe-public-results.csv`](data/sipe-public-results.csv) |
| Full settled ledger JSON (rows, tickets, KPIs, scorecards) | https://sipe.casino/api/public/ledger.json | [`data/sipe-public-ledger.json`](data/sipe-public-ledger.json) |
| Full settled ledger CSV | https://sipe.casino/api/public/ledger.csv | — |

The dataset files are released under **CC0 1.0 Universal** (public domain, no attribution required). See [`DATA-LICENSE`](DATA-LICENSE). The client code is MIT licensed; see [`LICENSE`](LICENSE).

Published copies of this snapshot:

- Hugging Face: https://huggingface.co/datasets/Biyva/sipe-sports-ledger-clv
- Kaggle: https://www.kaggle.com/datasets/notbiyv/sipe-sports-analytics-and-clv-ledger
- Source repository: https://github.com/biyva/sipe-sports-data-api

CSV filters for `/api/public/results.csv`: `section` (`all`, `band_ladder`, `singles`, `core`, `safe`, `high_variance`, `parlays`), `variance` (`all`, `low`, `mid`, `high`), `band`, `outcome` (`all`, `win`, `loss`, `push`), `q` (search).

### `results.csv` schema

| Column | Type | Description |
| --- | --- | --- |
| `date` | date (YYYY-MM-DD) | Date of the graded pick |
| `league` | string | League label (in this snapshot: NBA, NCAAF, NFL, NHL, NCAAB, Tennis, EPL) |
| `section` | string | `band_ladder`, `singles`, `core`, `safe`, or `high_variance` |
| `tier` | string | Display tier, e.g. `Singles`, `Core`, `Safe`, `High-Variance`, `Band 1x-2x` … `Band 34x-55x` |
| `variance` | string | `low`, `mid`, or `high` |
| `matchup` | string | Matchup or market label |
| `pick` | string | The graded selection |
| `odds` | integer | American odds taken |
| `closing_odds` | integer or blank | American closing odds (blank when no close was recorded; 22 rows in this snapshot) |
| `clv_pct` | number or blank | Closing-line value in percent (blank when no close was recorded) |
| `result` | string | `win`, `loss`, or `push` |

---

## Free Developer API key (10 calls/day)

The public CC0 feeds above need no key. The authenticated `/api/v1/*` endpoints need a SIPE API key:

1. Create a free account: https://sipe.casino/signup
2. Generate a key in Member Settings: https://sipe.casino/account
3. Send it as `X-SIPE-API-Key: <your key>` or `Authorization: Bearer <your key>`.

The free tier allows **10 authenticated calls per day**, resetting at 00:00 UTC. A high-volume API / CLV data feed tier is available at **$499/mo**. Missing or invalid keys return `401`; exceeding the daily quota returns `429`.

## Endpoints (from live `openapi.json`, OpenAPI 3.1.0)

| Method | Path | Auth | Description |
| --- | --- | --- | --- |
| GET | `/api/public/ledger.json` | None | Public settled ledger JSON (CC0): settled rows, ticket-grouped `settledTickets` with ordered `leg_rows`, all-time & 30-day KPIs, and per-bucket scorecards. |
| GET | `/api/public/results.csv` | None | Filtered results CSV export (CC0), filtered by `section`, `variance`, `band`, `outcome`, or `q`. |
| GET | `/api/v1/ledger` | API key | Authenticated settled ledger & KPIs. Filters plus `limit` (1–2000). Returns `X-RateLimit-*` headers. |
| GET | `/api/v1/results` | API key | Authenticated filtered graded results & scorecards. Filters plus `limit` (1–2000). |
| GET | `/api/v1/picks` | API key | Public slate summary & open low-variance Band Ladder metadata. |
| GET | `/api/v1/clv` | API key | Closing-Line Value (CLV%) analytics by league and section: all-time & 30-day average CLV, per-league and per-section beat-close rates. |

Base URL: `https://sipe.casino`. All endpoints are HTTPS and return `Access-Control-Allow-Origin: *` (CORS enabled; the `/api/v1/*` preflight allows the `X-SIPE-API-Key` and `Authorization` headers).

---

## Quickstart

### curl

```bash
# Public CC0 ledger JSON (no key)
curl -s https://sipe.casino/api/public/ledger.json | head -c 600

# Public CC0 results CSV (no key)
curl -s -o sipe-results.csv https://sipe.casino/api/public/results.csv

# Filtered CSV: winning Band Ladder rows
curl -s "https://sipe.casino/api/public/results.csv?section=band_ladder&outcome=win"

# Authenticated CLV analytics (free key, 10 calls/day)
curl -s -H "X-SIPE-API-Key: $SIPE_API_KEY" https://sipe.casino/api/v1/clv
```

### Python (standard library only)

```bash
python3 sdk/python/example.py
# optional, for /api/v1/*:
SIPE_API_KEY=your_key python3 sdk/python/example.py
```

```python
import sys
sys.path.insert(0, "sdk/python")
from sipe_client import SipeClient

sipe = SipeClient()                      # or SipeClient(api_key="...")
ledger = sipe.public_ledger()            # CC0 JSON, no key
print(ledger["snapshotDate"], ledger["counts"])
print(ledger["kpis"]["all_time"]["average_clv"])

rows = sipe.public_results(section="band_ladder")   # CC0 CSV parsed to dicts
print(len(rows), "Band Ladder rows")

# Authenticated (requires SIPE_API_KEY env var or api_key=)
# print(sipe.clv())
```

### Node.js (ES modules, built-in fetch, Node 18+)

```bash
node sdk/js/example.mjs
# optional, for /api/v1/*:
SIPE_API_KEY=your_key node sdk/js/example.mjs
```

```js
import { SipeClient } from "./sdk/js/sipeClient.mjs";

const sipe = new SipeClient();           // or new SipeClient({ apiKey: "..." })
const ledger = await sipe.publicLedger(); // CC0 JSON, no key
console.log(ledger.snapshotDate, ledger.counts);
console.log(ledger.kpis.all_time.band_ladder_tickets);

const rows = await sipe.publicResults({ section: "singles" });
console.log(rows.length, "Singles rows");

// Authenticated (requires SIPE_API_KEY env var or { apiKey })
// console.log(await sipe.clv());
```

---

## Repository layout

```
.
├── README.md
├── LICENSE                      MIT (code)
├── DATA-LICENSE                 CC0 1.0 Universal (dataset files)
├── openapi.json                 Live OpenAPI 3.1 spec from https://sipe.casino/openapi.json
├── data/
│   ├── sipe-public-results.csv  CC0 graded results snapshot
│   └── sipe-public-ledger.json  CC0 settled ledger snapshot (rows, tickets, KPIs)
├── sdk/
│   ├── python/sipe_client.py    Zero-dependency Python 3 client
│   ├── python/example.py
│   ├── js/sipeClient.mjs        Zero-dependency Node.js ES module client
│   └── js/example.mjs
├── huggingface/                 Hugging Face Hub dataset card + data files
├── kaggle/                      Kaggle dataset-metadata.json + data files
└── directories/                 RapidAPI and public-apis listing kit
```

## Refreshing the snapshot

```bash
curl -s https://sipe.casino/openapi.json -o openapi.json
curl -s https://sipe.casino/api/public/results.csv -o data/sipe-public-results.csv
curl -s https://sipe.casino/api/public/ledger.json -o data/sipe-public-ledger.json
cp data/sipe-public-results.csv data/sipe-public-ledger.json huggingface/
cp data/sipe-public-results.csv data/sipe-public-ledger.json kaggle/
```

## More about SIPE

- About: https://sipe.casino/about
- Methodology: https://sipe.casino/methodology
- Transparency report & open dataset: https://sipe.casino/transparency
- FAQ: https://sipe.casino/faq
- GitHub: https://github.com/biyva/sipe-sports-data-api
- Hugging Face dataset: https://huggingface.co/datasets/Biyva/sipe-sports-ledger-clv
- Kaggle dataset: https://www.kaggle.com/datasets/notbiyv/sipe-sports-analytics-and-clv-ledger
- RapidAPI Hub: https://rapidapi.com/biyva/api/sipe-sports-data-clv-api

## Contact

SIPE Support — support@sipe.casino · https://sipe.casino · https://sipe.casino/api · [@sipecasino](https://x.com/sipecasino)

SIPE is sports data, analytics, and record-keeping software. It is not a sportsbook or casino.

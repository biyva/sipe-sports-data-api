---
license: cc0-1.0
task_categories:
  - tabular-classification
  - tabular-regression
tags:
  - sports
  - sports-analytics
  - closing-line-value
  - clv
  - sports-data-api
  - csv
  - odds
  - parlay
pretty_name: SIPE Public Sports Analytics & Closing-Line Value (CLV) Ledger
language:
  - en
size_categories:
  - n<1K
---

# SIPE Public Sports Analytics & Closing-Line Value (CLV) Ledger

**SIPE (Sports Intelligence Parlay Engine) is a sports data API, sports odds & closing-line value (CLV) analytics provider, and open CC0 public ledger.** It is analytics and data software — **not a sportsbook or casino**. SIPE accepts no bets and places no wagers.

- Website: https://sipe.casino
- Developer API & free API key (10 calls/day): https://sipe.casino/api
- OpenAPI 3.1 spec: https://sipe.casino/openapi.json
- Machine-readable summary: https://sipe.casino/llms.txt
- Live CC0 CSV: https://sipe.casino/api/public/results.csv
- Live CC0 JSON: https://sipe.casino/api/public/ledger.json
- Hugging Face dataset: https://huggingface.co/datasets/Biyva/sipe-sports-ledger-clv
- GitHub: https://github.com/biyva/sipe-sports-data-api
- Kaggle dataset: https://www.kaggle.com/datasets/notbiyv/sipe-sports-analytics-and-clv-ledger
- RapidAPI Hub: https://rapidapi.com/biyva/api/sipe-sports-data-clv-api
- Contact: support@sipe.casino · X: [@sipecasino](https://x.com/sipecasino)

## Dataset summary

This dataset is a dated snapshot (snapshot date **2026-12-25**) of SIPE's public settled ledger: graded sports picks with the American odds taken, the closing odds, the computed closing-line value (CLV%), and the graded result. It is settled-only: pending tickets are excluded until graded, and cancelled positions are shown as cancelled, never as wins.

| File | Description |
| --- | --- |
| `sipe-public-results.csv` | One row per graded leg (RFC 4180 CSV). |
| `sipe-public-ledger.json` | Full ledger: `rows`, ticket-grouped `settledTickets` with ordered `leg_rows`, `counts`, and `kpis` (all-time, 30-day, per-bucket scorecards, conventions). |

### Snapshot statistics (read from live `/api/public/ledger.json`, 2026-12-25)

| Metric | Value |
| --- | --- |
| Graded rows | 356 (209 W · 146 L · 1 P · 0 cancelled) |
| Settled tickets | 120 |
| Exported-row graded-leg win rate | 58.9% (209W-146L-1P) |
| All-time graded-leg win rate (`kpis.all_time`) | 66.0% (447W-230L-2P, n=677) |
| All-time Band Ladder tickets | +49.96u, +47.1% ROI (33W-73L, n=106) |
| All-time average CLV | +3.76% over 565 measured closes |
| Exported-row average CLV | +3.01% over 334 measured closes |
| Date range | 2026-11-11 → 2026-12-24 |
| Leagues in CSV | NBA (116), NCAAF (108), NFL (57), NHL (51), NCAAB (12), Tennis (10), EPL (2) |

The 58.9% figure covers the 356 exported rows; the 66.0% figure is the all-time graded-leg win rate over the full graded ledger. A win rate alone does not show profit; consider odds, unit P/L, ROI, and CLV together. Not betting advice.

## Schema: `sipe-public-results.csv`

| Column | Type | Description |
| --- | --- | --- |
| `date` | string (YYYY-MM-DD) | Date of the graded pick |
| `league` | string | League label |
| `section` | string | `band_ladder`, `singles`, `core`, `safe`, `high_variance` |
| `tier` | string | Display tier (e.g. `Singles`, `Core`, `Safe`, `High-Variance`, `Band 1x-2x` … `Band 34x-55x`) |
| `variance` | string | `low`, `mid`, `high` |
| `matchup` | string | Matchup or market label |
| `pick` | string | Graded selection |
| `odds` | int | American odds taken |
| `closing_odds` | int (nullable) | American closing odds; blank for 22 rows with no recorded close |
| `clv_pct` | float (nullable) | CLV percent; blank for 22 rows with no recorded close |
| `result` | string | `win`, `loss`, `push` (classification target) |

## Schema: `sipe-public-ledger.json`

Top level: `generator`, `license`, `snapshotDate`, `generatedAt`, `settledOnly`, `note`, `counts`, `kpis`, `rows`, `settledTickets`.

- `rows[]`: `date`, `league`, `matchup`, `pick`, `odds`, `closingOdds`, `clvPct`, `result`, `tier`.
- `settledTickets[]`: `id`, `tier`, `legs`, `decimal_odds`, `american_odds`, `status`, `pl`, `avg_clv_pct`, `created`, `created_at`, `leg_rows[]`.
- `settledTickets[].leg_rows[]`: `side`, `away_team`, `home_team`, `matchup`, `sport`, `odds`, `closing_odds`, `clv_pct`, `status`, `commence`.
- `kpis`: `graded_leg`, `singles`, `band_ladder`, `band_ladder_tickets`, `groups_roi`, `scorecards`, `window_30d`, `all_time`, `average_clv`, `conventions`.

### Conventions

- `win_rate = wins / (wins + losses)`; pushes and cancels are refunds excluded from numerator and denominator.
- `pl`: 1-unit flat stakes per leg at actual American odds.
- `average_clv`: mean of per-row CLV `((decimal_taken / decimal_close − 1) × 100)` over rows with a recorded closing price.

## Usage

```python
import pandas as pd
df = pd.read_csv("hf://datasets/Biyva/sipe-sports-ledger-clv/sipe-public-results.csv")
print(df["result"].value_counts())
print(df["clv_pct"].mean())
```

```python
# Always-fresh live feed (no key)
import pandas as pd
df = pd.read_csv("https://sipe.casino/api/public/results.csv")
```

Dataset page: https://huggingface.co/datasets/Biyva/sipe-sports-ledger-clv

## API access

Public CC0 feeds need no key. Authenticated endpoints (`/api/v1/ledger`, `/api/v1/results`, `/api/v1/picks`, `/api/v1/clv`) use a free key (10 calls/day) sent as `X-SIPE-API-Key`. See https://sipe.casino/api and https://sipe.casino/openapi.json.

## License

CC0 1.0 Universal (public domain dedication). No attribution required.

## Citation

```bibtex
@misc{sipe_public_clv_ledger_2026,
  title        = {SIPE Public Sports Analytics & Closing-Line Value (CLV) Ledger},
  author       = {{SIPE (Sports Intelligence Parlay Engine)}},
  year         = {2026},
  howpublished = {\url{https://sipe.casino/api/public/ledger.json}},
  note         = {CC0 1.0 Universal. Snapshot 2026-12-25}
}
```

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

**SIPE (Sports Intelligence Parlay Engine) is sports betting analytics and record-keeping software only.** It is a sports data API, sports odds and closing-line value (CLV) analytics provider, and open CC0 public ledger. SIPE is never a casino, sportsbook, or wagering platform. SIPE accepts no bets and places no wagers.

- Website: https://sipe.casino
- Developer API & free API key (10 calls/day): https://sipe.casino/api
- OpenAPI 3.1 spec: https://sipe.casino/openapi.json
- Machine-readable summary: https://sipe.casino/llms.txt
- Live CC0 CSV: https://sipe.casino/api/public/results.csv
- Live CC0 JSON: https://sipe.casino/api/public/ledger.json
- Pre-game SHA-256 slate hash: https://sipe.casino/api/public/slate-hash.json
- Hugging Face dataset: https://huggingface.co/datasets/Biyva/sipe-sports-ledger-clv
- GitHub: https://github.com/biyva/sipe-sports-data-api
- Kaggle dataset: https://www.kaggle.com/datasets/notbiyv/sipe-sports-analytics-and-clv-ledger
- RapidAPI Hub: https://rapidapi.com/biyva/api/sipe-sports-data-clv-api
- Contact: support@sipe.casino · X: [@sipecasino](https://x.com/sipecasino)

## Dataset summary

This dataset is a dated snapshot of SIPE's public settled ledger, fetched on **2026-12-26** from the live feed (`snapshotDate` **2026-12-25**, `generatedAt` **2026-12-26T12:43:07.960999+00:00**). Live endpoints update automatically as games settle. Each graded row includes the American odds taken, the closing odds, the computed closing-line value (CLV%), and the graded result. The ledger is settled-only: pending tickets are excluded until graded, and cancelled positions are shown as cancelled, never as wins.

| File | Description |
| --- | --- |
| `sipe-public-results.csv` | One row per graded leg placement (RFC 4180 CSV). |
| `sipe-public-ledger.json` | Full ledger: `rows`, ticket-grouped `settledTickets` with ordered `leg_rows`, `counts`, `uniquePicks`, and `kpis` (all-time, 30-day, per-bucket scorecards, conventions). |

### Snapshot statistics (read from live `/api/public/ledger.json`, 2026-12-26)

| Metric | Value |
| --- | --- |
| Total leg placements | 733 (483 W · 248 L · 2 P · 0 cancelled) |
| Unique picks | 369 (241 W · 126 L · 2 P, 65.7%) |
| Settled tickets | 386 |
| Graded-leg win rate | 66.1% (483W-248L-2P, n=731 decided) |
| Graded-leg unit P/L | +14.59u |
| Band Ladder tickets | +39.96u, +34.4% ROI (33W-83L, n=116) |
| Average CLV | +3.52% over 619 measured closes |
| Date range | 2026-08-23 → 2026-12-25 |
| Leagues in CSV | NBA (216), NCAAF (156), NFL (118), NHL (89), Tennis (87), MLB (37), NCAAB (12), WNBA (10), EPL (6), USA MLS (2) |

**Unique Picks vs. Total Leg Placements:** Band Ladder can record the same selection in several payout bands. Total Leg Placements count every graded row (733). Unique Picks deduplicate by `(date, matchup, pick)` (369). Quote the population with every win-rate or P/L figure. A win rate alone does not show profit; consider odds, unit P/L, ROI, and CLV together. Not betting advice.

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
| `closing_odds` | int (nullable) | American closing odds; blank for 114 rows with no recorded close |
| `clv_pct` | float (nullable) | CLV percent; blank for 114 rows with no recorded close |
| `result` | string | `win`, `loss`, `push` (classification target) |

## Schema: `sipe-public-ledger.json`

Top level: `generator`, `license`, `snapshotDate`, `generatedAt`, `settledOnly`, `note`, `counts`, `kpis`, `rows`, `settledTickets`, `uniquePicks`.

- `rows[]`: `date`, `league`, `matchup`, `pick`, `odds`, `closingOdds`, `clvPct`, `result`, `tier`.
- `settledTickets[]`: `id`, `tier`, `legs`, `decimal_odds`, `american_odds`, `status`, `pl`, `avg_clv_pct`, `created`, `created_at`, `leg_rows[]`.
- `settledTickets[].leg_rows[]`: `side`, `away_team`, `home_team`, `matchup`, `sport`, `odds`, `closing_odds`, `clv_pct`, `status`, `commence`.
- `kpis`: `graded_leg`, `singles`, `band_ladder`, `band_ladder_tickets`, `groups_roi`, `scorecards`, `window_30d`, `all_time`, `average_clv`, `conventions`.
- `uniquePicks`: deduplicated unique-pick rollup beside total leg placements.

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

Public CC0 feeds need no key. Authenticated endpoints (`/api/v1/ledger`, `/api/v1/results`, `/api/v1/picks`, `/api/v1/clv`) use a free key (**10 calls/day**) or the paid API / CLV Data Feed (**10,000 calls/month** with a **334 calls/day** cap), sent as `X-SIPE-API-Key`. See https://sipe.casino/api and https://sipe.casino/openapi.json.

Pre-game SHA-256 slate hashes are published at https://sipe.casino/api/public/slate-hash.json and archived at https://github.com/biyva/sipe-sports-data-api/tree/main/proofs/pregame-hashes.

## License

CC0 1.0 Universal (public domain dedication). No attribution required.

## Citation

```bibtex
@misc{sipe_public_clv_ledger_2026,
  title        = {SIPE Public Sports Analytics & Closing-Line Value (CLV) Ledger},
  author       = {{SIPE (Sports Intelligence Parlay Engine)}},
  year         = {2026},
  howpublished = {\url{https://sipe.casino/api/public/ledger.json}},
  note         = {CC0 1.0 Universal. Snapshot fetched 2026-12-26}
}
```

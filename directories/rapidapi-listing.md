# RapidAPI listing kit — SIPE Sports Data & CLV API

Prepared 2026-12-26 from the live spec at https://sipe.casino/openapi.json. Live listing: https://rapidapi.com/biyva/api/sipe-sports-data-clv-api

## Provider setup (RapidAPI Studio → Add API)

| Field | Value |
| --- | --- |
| API name / title | SIPE Sports Data & CLV API |
| Short description | Sports data, odds and closing-line value (CLV) analytics with an open CC0 public ledger. Free tier: 10 calls/day. |
| Category | Sports |
| Base URL | https://sipe.casino |
| Import | OpenAPI 3.1 — https://sipe.casino/openapi.json (or upload the repo copy `openapi.json`) |
| Website | https://sipe.casino |
| Terms of use | https://sipe.casino/terms |
| Contact email | support@sipe.casino |
| Authentication configured on RapidAPI side | RapidAPI forwards the consumer request; SIPE authenticates with `X-SIPE-API-Key` (or `Authorization: Bearer`). See "Key handling" below. |

## Long description

SIPE (Sports Intelligence Parlay Engine) is a sports data API and closing-line value (CLV) analytics provider with an open, CC0-licensed public ledger of graded results. SIPE is analytics and data software — not a sportsbook or casino — and accepts no bets.

**Open CC0 feeds (no key required)**
- `GET /api/public/ledger.json` — settled rows, ticket-grouped settled tickets with ordered legs, all-time and 30-day KPIs, per-bucket scorecards, and unique picks beside total leg placements.
- `GET /api/public/results.csv` — filterable RFC 4180 CSV of graded results (`section`, `variance`, `band`, `outcome`, `q`).
- `GET /api/public/slate-hash.json` — pre-game SHA-256 slate digest. Daily proofs are archived at https://github.com/biyva/sipe-sports-data-api/tree/main/proofs/pregame-hashes.

**Authenticated endpoints (API key)**
- `GET /api/v1/ledger` — settled ledger, KPIs, scorecards, and settled tickets.
- `GET /api/v1/results` — filtered graded results with section/variance tags and scorecards.
- `GET /api/v1/picks` — public slate summary and open low-variance Band Ladder metadata.
- `GET /api/v1/clv` — CLV% analytics by league and section, including beat-close rates.

**Snapshot (live ledger fetched 2026-12-26):** 733 total leg placements (483W-248L-2P, 66.1% graded-leg win rate, +14.59u); 369 unique picks; Band Ladder tickets +39.96u, +34.4% ROI across 116 settled tickets; average CLV +3.52% over 619 measured closes. Live endpoints update automatically as games settle. A win rate alone does not show profit; consider odds, unit P/L, ROI, and CLV together. Not betting advice.

Coverage in the current export: NBA, NCAAF, NFL, NHL, Tennis, MLB, NCAAB, WNBA, EPL, USA MLS.

Docs: https://sipe.casino/api · OpenAPI: https://sipe.casino/openapi.json · llms.txt: https://sipe.casino/llms.txt
Contact: support@sipe.casino · https://sipe.casino · X: @sipecasino

## Plans

| Plan | Price | Quota | Notes |
| --- | --- | --- | --- |
| Free / Basic | $0 | 10 requests/day | Matches SIPE's free developer key. |
| High-volume API / CLV Data Feed | $499/mo | 10,000 requests/month, capped at 334 requests/day | Matches the SIPE paid API / CLV Data Feed quota. |

## Key handling (decide before publishing)

RapidAPI calls the base URL directly and adds its own `X-RapidAPI-Key` / `X-RapidAPI-Proxy-Secret` headers; it does not hold a SIPE key for consumers. The `/api/v1/*` endpoints require a SIPE key, so pick one:
1. List only the public CC0 endpoints (`/api/public/ledger.json`, `/api/public/results.csv`) on RapidAPI, which work with no SIPE key; or
2. Ask each RapidAPI consumer to supply their own SIPE key as an `X-SIPE-API-Key` header parameter; or
3. Add server-side support on sipe.casino that accepts RapidAPI proxy traffic (requires a code change and a shared proxy secret).

## Endpoints to expose (from live openapi.json)

| Method | Path | Auth |
| --- | --- | --- |
| GET | /api/public/ledger.json | None |
| GET | /api/public/results.csv | None |
| GET | /api/public/slate-hash.json | None |
| GET | /api/v1/ledger | X-SIPE-API-Key |
| GET | /api/v1/results | X-SIPE-API-Key |
| GET | /api/v1/picks | X-SIPE-API-Key |
| GET | /api/v1/clv | X-SIPE-API-Key |

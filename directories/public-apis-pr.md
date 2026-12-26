# public-apis/public-apis listing kit — SIPE

Prepared 2026-12-25. Nothing has been submitted. Guidelines checked against https://github.com/public-apis/public-apis/blob/master/CONTRIBUTING.md and the live README on 2026-12-25.

## Target section

`### Sports & Fitness` (the list has no plain "Sports" section). Insert alphabetically between `Realtime Sports` and `Sport List & Data` (positions checked against the live README on 2026-12-25; re-check at PR time).

## Row requested in the brief

```markdown
| SIPE Sports Data & CLV | Sports analytics, model probabilities, and public CLV ledger | apiKey | Yes | Yes |
```

## Row adjusted to the current guidelines (recommended)

The current table links the API name to its documentation, wraps the Auth value in backticks, and no longer has a "Call this API" column. Description is 60 characters (limit 100).

```markdown
| [SIPE Sports Data & CLV](https://sipe.casino/api) | Sports analytics, model probabilities, and public CLV ledger | `apiKey` | Yes | Yes |
```

Verified 2026-12-25: HTTPS works; `Access-Control-Allow-Origin: *` is returned on `/api/public/ledger.json`, `/api/public/results.csv`, `/openapi.json`, and `/api/v1/*` (CORS = Yes). `/api/v1/*` requires `X-SIPE-API-Key` (Auth = `apiKey`); the public CC0 feeds need no key.

Alternative if reviewers prefer the no-key public feeds to define Auth: use `No`.

## Pull request

**PR title**

```
Add SIPE Sports Data & CLV API
```

**Commit message**

```
Add SIPE Sports Data & CLV to Sports & Fitness
```

**PR body**

```markdown
Adds SIPE Sports Data & CLV to the Sports & Fitness section.

- Docs: https://sipe.casino/api
- OpenAPI 3.1: https://sipe.casino/openapi.json
- Free tier: free API key with 10 calls/day; public CC0 JSON/CSV feeds need no key
  - https://sipe.casino/api/public/ledger.json
  - https://sipe.casino/api/public/results.csv
- HTTPS: Yes
- CORS: Yes (Access-Control-Allow-Origin: *)
- Auth: apiKey (X-SIPE-API-Key header) for /api/v1/* endpoints

SIPE is sports data, closing-line value (CLV) analytics, and open public ledger software. It is not a sportsbook or casino.
```

## Review risks

- The contributing guide says PRs that look like marketing for paid APIs are rejected. SIPE has a free tier and free CC0 feeds, so it qualifies, but keep the PR text factual and do not mention paid plans.
- One link per PR; squash to a single commit; target `master`.
- A GitHub account is required to fork and open the PR. None is authenticated on the build machine.

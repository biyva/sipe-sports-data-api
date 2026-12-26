# Pre-game slate hashes

Each daily JSON file in this directory is an independent public timestamp of that day's pre-game slate.

The `sha256` field is the SHA-256 digest of the canonical pre-game slate payload: one record per pick with `(date, sport, matchup, pick, taken_odds, logged_at)`, sorted deterministically. The digest is committed publicly to GitHub before tipoff so anyone can later recompute the hash from settled rows and verify they were not backdated.

SIPE is sports betting analytics & record-keeping software only.

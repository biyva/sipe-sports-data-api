#!/usr/bin/env python3
"""Live example for the SIPE Python client.

Runs the public CC0 feeds against https://sipe.casino with no key.
If SIPE_API_KEY is set, it also calls the authenticated /api/v1 endpoints.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sipe_client import SipeClient, SipeAPIError  # noqa: E402


def rec(d):
    return "({0}W-{1}L-{2}P)".format(d["w"], d["l"], d.get("p", 0))


def main() -> int:
    client = SipeClient()

    ledger = client.public_ledger()
    rows = client.public_results()
    k = ledger["kpis"]
    at = k["all_time"]
    bl = at["band_ladder_tickets"]

    print("SIPE public ledger snapshot:", ledger["snapshotDate"], "| license:", ledger["license"])
    print("CSV graded rows:", len(rows), "| JSON settled rows:", len(ledger["rows"]), "| settled tickets:", len(ledger["settledTickets"]))
    print("Exported rows:", ledger["counts"])
    up = ledger.get("uniquePicks") or {}
    if up:
        print("Unique picks:", up.get("count"), "| leg placements:", up.get("legPlacementsCount"), "| unique-pick win rate:", up.get("winRate"))
    print("Exported-row graded-leg win rate:", k["graded_leg"]["win_rate"], rec(k["graded_leg"]))
    print("All-time graded-leg win rate:", at["graded_leg"]["win_rate"], rec(at["graded_leg"]))
    print("All-time Band Ladder tickets:", "{0:+}u".format(bl["pl"]), bl["roi"], "ROI", "({0}W-{1}L, n={2})".format(bl["w"], bl["l"], bl["n"]))
    print("All-time average CLV:", at["average_clv"]["avg"], "over", at["average_clv"]["n"], "measured closes")

    band = client.public_results(section="band_ladder", outcome="win")
    print("Filtered CSV (section=band_ladder, outcome=win) rows:", len(band))

    spec = client.openapi()
    print("OpenAPI", spec["openapi"], "-", spec["info"]["title"], "| paths:", ", ".join(spec["paths"]))

    if os.environ.get("SIPE_API_KEY"):
        try:
            clv = client.clv()
            keys = ", ".join(list(clv)[:10]) if isinstance(clv, dict) else type(clv).__name__
            print("Authenticated /api/v1/clv OK; top-level keys:", keys)
            print("Rate limit headers:", client.last_rate_limit or "(none)")
        except SipeAPIError as e:
            print("Authenticated call failed:", e)
            return 1
    else:
        print("SIPE_API_KEY not set: skipped /api/v1/* (free key, 10 calls/day: https://sipe.casino/account)")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SipeAPIError as e:
        print("SIPE API error:", e, file=sys.stderr)
        sys.exit(1)

#!/usr/bin/env node
// Live example for the SIPE Node.js client.
// Runs the public CC0 feeds against https://sipe.casino with no key.
// If SIPE_API_KEY is set, it also calls the authenticated /api/v1 endpoints.

import { SipeClient, SipeAPIError } from "./sipeClient.mjs";

const rec = (d) => "(" + d.w + "W-" + d.l + "L-" + (d.p ?? 0) + "P)";
const signed = (n) => (n > 0 ? "+" + n : String(n));

async function main() {
  const client = new SipeClient();

  const ledger = await client.publicLedger();
  const rows = await client.publicResults();
  const k = ledger.kpis;
  const at = k.all_time;
  const bl = at.band_ladder_tickets;

  console.log("SIPE public ledger snapshot:", ledger.snapshotDate, "| license:", ledger.license);
  console.log("CSV graded rows:", rows.length, "| JSON settled rows:", ledger.rows.length, "| settled tickets:", ledger.settledTickets.length);
  console.log("Exported rows:", JSON.stringify(ledger.counts));
  if (ledger.uniquePicks) {
    console.log("Unique picks:", ledger.uniquePicks.count, "| leg placements:", ledger.uniquePicks.legPlacementsCount, "| unique-pick win rate:", ledger.uniquePicks.winRate);
  }
  console.log("Exported-row graded-leg win rate:", k.graded_leg.win_rate, rec(k.graded_leg));
  console.log("All-time graded-leg win rate:", at.graded_leg.win_rate, rec(at.graded_leg));
  console.log("All-time Band Ladder tickets:", signed(bl.pl) + "u", bl.roi, "ROI", "(" + bl.w + "W-" + bl.l + "L, n=" + bl.n + ")");
  console.log("All-time average CLV:", at.average_clv.avg, "over", at.average_clv.n, "measured closes");

  const band = await client.publicResults({ section: "band_ladder", outcome: "win" });
  console.log("Filtered CSV (section=band_ladder, outcome=win) rows:", band.length);

  const spec = await client.openapi();
  console.log("OpenAPI", spec.openapi, "-", spec.info.title, "| paths:", Object.keys(spec.paths).join(", "));

  if (process.env.SIPE_API_KEY) {
    const clv = await client.clv();
    console.log("Authenticated /api/v1/clv OK; top-level keys:", clv && typeof clv === "object" ? Object.keys(clv).slice(0, 10).join(", ") : typeof clv);
    console.log("Rate limit headers:", Object.keys(client.lastRateLimit).length ? JSON.stringify(client.lastRateLimit) : "(none)");
  } else {
    console.log("SIPE_API_KEY not set: skipped /api/v1/* (free key, 10 calls/day: https://sipe.casino/account)");
  }
}

main().catch((e) => {
  console.error(e instanceof SipeAPIError ? "SIPE API error: " + e.message : e);
  process.exit(1);
});

/**
 * Zero-dependency Node.js (ES module) client for the SIPE Sports Data &
 * Closing-Line Value (CLV) API. Requires Node 18+ for built-in fetch.
 *
 * SIPE (https://sipe.casino) is sports data, CLV analytics, and open CC0 public
 * ledger software. It is not a sportsbook or casino and accepts no bets.
 *
 * Public CC0 feeds need no key: /api/public/ledger.json, /api/public/results.csv,
 * /api/public/ledger.csv, /api/public/slate-hash.json
 * Authenticated endpoints need a free key (10 calls/day) or the paid API / CLV
 * Data Feed (10,000 calls/month, 334 calls/day cap), sent as X-SIPE-API-Key:
 *   /api/v1/ledger, /api/v1/results, /api/v1/picks, /api/v1/clv
 */

export const VERSION = "1.0.0";
export const DEFAULT_BASE_URL = "https://sipe.casino";
const FILTER_KEYS = ["section", "variance", "band", "outcome", "q", "limit"];

export class SipeAPIError extends Error {
  constructor(status, message, body = "", headers = {}) {
    super("HTTP " + status + ": " + message);
    this.name = "SipeAPIError";
    this.status = status;
    this.body = body;
    this.headers = headers;
  }
}

/** Minimal RFC 4180 CSV parser. Returns an array of objects keyed by the header row. */
export function parseCsv(text) {
  const rows = [];
  let row = [];
  let field = "";
  let quoted = false;
  const src = text.replace(/^\uFEFF/, "");
  for (let i = 0; i < src.length; i++) {
    const c = src[i];
    if (quoted) {
      if (c === '"') {
        if (src[i + 1] === '"') { field += '"'; i++; } else quoted = false;
      } else field += c;
    } else if (c === '"') quoted = true;
    else if (c === ",") { row.push(field); field = ""; }
    else if (c === "\n" || c === "\r") {
      if (c === "\r" && src[i + 1] === "\n") i++;
      row.push(field); field = "";
      if (row.length > 1 || row[0] !== "") rows.push(row);
      row = [];
    } else field += c;
  }
  if (field !== "" || row.length) { row.push(field); rows.push(row); }
  if (!rows.length) return [];
  const header = rows[0];
  return rows.slice(1).map((r) => Object.fromEntries(header.map((h, i) => [h, r[i] ?? ""])));
}

export class SipeClient {
  /**
   * @param {{apiKey?: string, baseUrl?: string, timeoutMs?: number}} [opts]
   * apiKey falls back to process.env.SIPE_API_KEY.
   */
  constructor({ apiKey, baseUrl = DEFAULT_BASE_URL, timeoutMs = 30000 } = {}) {
    this.apiKey = apiKey || (typeof process !== "undefined" && process.env.SIPE_API_KEY) || null;
    this.baseUrl = baseUrl.replace(/\/+$/, "");
    this.timeoutMs = timeoutMs;
    this.lastRateLimit = {};
  }

  async _request(path, params = {}, { auth = false, accept = "application/json" } = {}) {
    const url = new URL(this.baseUrl + path);
    for (const [k, v] of Object.entries(params || {})) {
      if (v !== undefined && v !== null && FILTER_KEYS.includes(k)) url.searchParams.set(k, String(v));
    }
    const headers = { Accept: accept, "User-Agent": "sipe-js-client/" + VERSION + " (+https://sipe.casino/api)" };
    if (auth) {
      if (!this.apiKey) {
        throw new SipeAPIError(401, "An API key is required for /api/v1 endpoints. Pass { apiKey } or set SIPE_API_KEY. Free keys: https://sipe.casino/account");
      }
      headers["X-SIPE-API-Key"] = this.apiKey;
    }
    let res;
    try {
      res = await fetch(url, { headers, signal: AbortSignal.timeout(this.timeoutMs) });
    } catch (e) {
      throw new SipeAPIError(0, "Network error: " + e.message);
    }
    const body = await res.text();
    const hdrs = Object.fromEntries(res.headers.entries());
    if (!res.ok) {
      let msg = body.trim().slice(0, 300) || res.statusText;
      try {
        const p = JSON.parse(body);
        if (p && typeof p === "object") msg = String(p.error || p.message || msg);
      } catch {}
      throw new SipeAPIError(res.status, msg, body, hdrs);
    }
    this.lastRateLimit = Object.fromEntries(Object.entries(hdrs).filter(([k]) => k.startsWith("x-ratelimit")));
    return body;
  }

  async _json(path, params, opts) {
    return JSON.parse(await this._request(path, params, opts));
  }

  // Public (no key)
  /** Full settled ledger JSON: rows, settledTickets, counts, and KPIs (CC0). */
  publicLedger() { return this._json("/api/public/ledger.json"); }
  /** Graded results as RFC 4180 CSV text (CC0). Filters: section, variance, band, outcome, q. */
  publicResultsCsv(filters = {}) { return this._request("/api/public/results.csv", filters, { accept: "text/csv" }); }
  /** Graded results CSV parsed into objects. */
  async publicResults(filters = {}) { return parseCsv(await this.publicResultsCsv(filters)); }
  /** Full settled ledger CSV text (CC0). */
  publicLedgerCsv() { return this._request("/api/public/ledger.csv", {}, { accept: "text/csv" }); }
  /** The OpenAPI 3.1 specification. */
  openapi() { return this._json("/openapi.json"); }

  // Authenticated (/api/v1)
  ledger(filters = {}) { return this._json("/api/v1/ledger", filters, { auth: true }); }
  results(filters = {}) { return this._json("/api/v1/results", filters, { auth: true }); }
  picks() { return this._json("/api/v1/picks", {}, { auth: true }); }
  clv() { return this._json("/api/v1/clv", {}, { auth: true }); }
}

export default SipeClient;

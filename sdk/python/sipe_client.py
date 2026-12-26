"""Zero-dependency Python 3 client for the SIPE Sports Data & Closing-Line Value (CLV) API.

SIPE (https://sipe.casino) is sports data, CLV analytics, and open CC0 public ledger
software. It is not a sportsbook or casino and accepts no bets.

Public CC0 feeds need no key:
    GET /api/public/ledger.json
    GET /api/public/results.csv
    GET /api/public/ledger.csv
    GET /api/public/slate-hash.json

Authenticated endpoints need a free key (10 calls/day) or the paid API / CLV
Data Feed (10,000 calls/month, 334 calls/day cap), sent as X-SIPE-API-Key:
    GET /api/v1/ledger, /api/v1/results, /api/v1/picks, /api/v1/clv

Only the Python standard library is used (urllib.request).
"""

from __future__ import annotations

import csv
import io
import json
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Iterable, Optional

__version__ = "1.0.0"
__all__ = ["SipeClient", "SipeAPIError"]

DEFAULT_BASE_URL = "https://sipe.casino"
USER_AGENT = "sipe-python-client/" + __version__ + " (+https://sipe.casino/api)"

# Query filters accepted by the results/ledger endpoints (see /openapi.json).
FILTER_KEYS = ("section", "variance", "band", "outcome", "q", "limit")


class SipeAPIError(Exception):
    """Raised when the SIPE API returns a non-2xx response."""

    def __init__(self, status: int, message: str, body: str = "", headers: Optional[Dict[str, str]] = None):
        super().__init__("HTTP {0}: {1}".format(status, message))
        self.status = status
        self.body = body
        self.headers = headers or {}


class SipeClient:
    """Small client for SIPE's public CC0 feeds and authenticated /api/v1 endpoints.

    Args:
        api_key: SIPE API key. If omitted, the SIPE_API_KEY environment variable is used.
        base_url: API origin. Defaults to https://sipe.casino.
        timeout: Per-request timeout in seconds.
    """

    def __init__(self, api_key: Optional[str] = None, base_url: str = DEFAULT_BASE_URL, timeout: float = 30.0):
        self.api_key = api_key or os.environ.get("SIPE_API_KEY") or None
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.last_rate_limit: Dict[str, str] = {}

    def _request(self, path: str, params: Optional[Dict[str, Any]] = None, auth: bool = False, accept: str = "application/json"):
        query = {k: v for k, v in (params or {}).items() if v is not None and k in FILTER_KEYS}
        url = self.base_url + path
        if query:
            url += "?" + urllib.parse.urlencode(query)
        headers = {"Accept": accept, "User-Agent": USER_AGENT}
        if auth:
            if not self.api_key:
                raise SipeAPIError(401, "An API key is required for /api/v1 endpoints. Pass api_key= or set SIPE_API_KEY. Free keys: https://sipe.casino/account")
            headers["X-SIPE-API-Key"] = self.api_key
        req = urllib.request.Request(url, headers=headers, method="GET")
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                body = resp.read().decode("utf-8")
                hdrs = {k.lower(): v for k, v in resp.headers.items()}
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace")
            hdrs = {k.lower(): v for k, v in (e.headers or {}).items()}
            msg = body.strip()[:300] or str(e.reason)
            try:
                parsed = json.loads(body)
                if isinstance(parsed, dict):
                    msg = str(parsed.get("error") or parsed.get("message") or msg)
            except ValueError:
                pass
            raise SipeAPIError(e.code, msg, body, hdrs) from None
        except urllib.error.URLError as e:
            raise SipeAPIError(0, "Network error: {0}".format(e.reason)) from None
        self.last_rate_limit = {k: v for k, v in hdrs.items() if k.startswith("x-ratelimit")}
        return body

    def _json(self, path: str, params: Optional[Dict[str, Any]] = None, auth: bool = False) -> Any:
        return json.loads(self._request(path, params, auth=auth))

    # Public (no key)
    def public_ledger(self) -> Dict[str, Any]:
        """Full settled ledger JSON: rows, settledTickets, counts, and KPIs (CC0)."""
        return self._json("/api/public/ledger.json")

    def public_results_csv(self, **filters: Any) -> str:
        """Graded results as RFC 4180 CSV text (CC0). Filters: section, variance, band, outcome, q."""
        return self._request("/api/public/results.csv", filters, accept="text/csv")

    def public_results(self, **filters: Any):
        """Graded results CSV parsed into a list of dicts (values stay strings)."""
        return list(csv.DictReader(io.StringIO(self.public_results_csv(**filters))))

    def public_ledger_csv(self) -> str:
        """Full settled ledger CSV text (CC0)."""
        return self._request("/api/public/ledger.csv", accept="text/csv")

    def openapi(self) -> Dict[str, Any]:
        """The OpenAPI 3.1 specification."""
        return self._json("/openapi.json")

    # Authenticated (/api/v1)
    def ledger(self, **filters: Any) -> Dict[str, Any]:
        """Authenticated settled ledger, KPIs, scorecards, and settledTickets."""
        return self._json("/api/v1/ledger", filters, auth=True)

    def results(self, **filters: Any) -> Dict[str, Any]:
        """Authenticated filtered graded results with section/variance tags and scorecards."""
        return self._json("/api/v1/results", filters, auth=True)

    def picks(self) -> Dict[str, Any]:
        """Authenticated public slate summary and open low-variance Band Ladder metadata."""
        return self._json("/api/v1/picks", auth=True)

    def clv(self) -> Dict[str, Any]:
        """Authenticated Closing-Line Value (CLV%) analytics by league and section."""
        return self._json("/api/v1/clv", auth=True)

"""A tiny client for the PokeInvest Data API. Standard library only.

    export POKEINVEST_API_KEY=...        # free key: https://www.pokeinvest.io/data-api/free
"""
import json
import os
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://www.pokeinvest.io"


class ApiError(Exception):
    pass


def _get(path, params=None, key=True):
    url = BASE + path
    if params:
        url += "?" + urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
    headers = {"User-Agent": "pokeinvest-examples/1.0"}
    if key:
        api_key = os.environ.get("POKEINVEST_API_KEY")
        if not api_key:
            raise ApiError("Set POKEINVEST_API_KEY. A free key: https://www.pokeinvest.io/data-api/free")
        headers["X-API-Key"] = api_key
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        try:
            body = json.loads(body).get("error", body)
        except ValueError:
            body = body[:200]
        raise ApiError(f"{e.code}: {body}") from None


def search(query, limit=8):
    """Find cards by name, set or number. No key needed."""
    return _get("/api/search", {"q": query, "limit": limit}, key=False)["cards"]


def prices(card):
    """Ungraded price and one price per grade. `card` is an ID such as pi_4561 or base1-4."""
    return _get(f"/api/prices/{card}")


def population(card):
    """PSA population at every grade, with the gem rate."""
    return _get(f"/api/population/{card}")


def price_history(card, grade=None):
    """Weekly price per grade, back to 2022. grade: "PSA 10", "CGC 9.5", "RAW"..."""
    return _get(f"/api/price-history/{card}", {"grade": grade})


def population_history(card):
    """PSA population over time."""
    return _get(f"/api/population-history/{card}")


def sales(card, grade=None, days=90):
    """The completed sales behind a price, newest first."""
    return _get(f"/api/sales/{card}", {"grade": grade, "days": days})

#!/usr/bin/env python3
"""Fetch fresh GitHub data for every product's alternatives and auto-discover new ones.

Writes data/repos.json. Stdlib only. Uses GITHUB_TOKEN if set (GitHub Actions provides it).
If the API is unreachable, the previous data/repos.json is kept so the site still builds.
"""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRODUCTS = json.loads((ROOT / "config/products.json").read_text())["products"]
OUT = ROOT / "data/repos.json"
API = "https://api.github.com"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
DISCOVER_PER_PRODUCT = 4
DISCOVER_MIN_STARS = 500


def get(path, params=None):
    url = API + path + ("?" + urllib.parse.urlencode(params) if params else "")
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "oss-alternatives-site",
        **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}),
    })
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code in (403, 429) and attempt < 2:
                time.sleep(30)
                continue
            raise
        except urllib.error.URLError:
            if attempt < 2:
                time.sleep(5)
                continue
            raise


def slim(r):
    lic = (r.get("license") or {}).get("spdx_id")
    return {
        "full_name": r["full_name"],
        "html_url": r["html_url"],
        "homepage": r.get("homepage") or "",
        "description": r.get("description") or "",
        "stars": r.get("stargazers_count", 0),
        "forks": r.get("forks_count", 0),
        "open_issues": r.get("open_issues_count", 0),
        "language": r.get("language") or "",
        "license": lic if lic and lic != "NOASSERTION" else "",
        "pushed_at": r.get("pushed_at") or "",
        "archived": bool(r.get("archived")),
        "topics": r.get("topics", [])[:8],
    }


def discover(product, known):
    """Find repos whose description says they're an alternative to this product."""
    name = product["name"].split(" / ")[0]
    q = f'"alternative to {name}" in:description stars:>={DISCOVER_MIN_STARS} archived:false'
    res = get("/search/repositories", {"q": q, "sort": "stars", "order": "desc", "per_page": 10}) or {}
    found = []
    for r in res.get("items", []):
        if r["full_name"].lower() in known or r.get("fork"):
            continue
        found.append(slim(r) | {"discovered": True})
        if len(found) >= DISCOVER_PER_PRODUCT:
            break
    time.sleep(2.5)  # search API: 30 req/min authenticated
    return found


def main():
    previous = json.loads(OUT.read_text()) if OUT.exists() else {"products": {}}
    out = {"fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "products": {}}
    errors = 0
    for p in PRODUCTS:
        repos = []
        for full in p["repos"]:
            try:
                r = get(f"/repos/{full}")
            except Exception as e:  # keep going; fall back to old data below
                print(f"warn: {full}: {e}", file=sys.stderr)
                errors += 1
                r = None
            if r:
                repos.append(slim(r))
            else:
                old = next((x for x in previous["products"].get(p["slug"], []) if x["full_name"] == full), None)
                if old:
                    repos.append(old)
                else:
                    print(f"warn: {full} not found", file=sys.stderr)
        try:
            repos += discover(p, {r["full_name"].lower() for r in repos})
        except Exception as e:
            print(f"warn: discovery for {p['slug']}: {e}", file=sys.stderr)
            repos += [x for x in previous["products"].get(p["slug"], []) if x.get("discovered")]
        out["products"][p["slug"]] = repos
        print(f"{p['slug']}: {len(repos)} repos")

    total = sum(len(v) for v in out["products"].values())
    if total == 0:
        print("error: fetched nothing; keeping previous data", file=sys.stderr)
        return 0 if OUT.exists() else 1
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1, sort_keys=True))
    print(f"wrote {total} repos ({errors} errors)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

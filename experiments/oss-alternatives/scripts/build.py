#!/usr/bin/env python3
"""Build the static site into ./public from config/ + data/repos.json. Stdlib only.

Env: SITE_URL (e.g. https://you.github.io/money-lab) for canonical links + sitemap.
"""
import html
import json
import math
import os
import shutil
from datetime import datetime, timezone
from pathlib import Path

import tools

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public"
SITE = json.loads((ROOT / "config/site.json").read_text())
PRODUCTS = json.loads((ROOT / "config/products.json").read_text())["products"]
DATA_FILE = ROOT / "data/repos.json"
DATA = json.loads(DATA_FILE.read_text()) if DATA_FILE.exists() else {"products": {}}
BASE = os.environ.get("SITE_URL", "").rstrip("/")
NOW = datetime.now(timezone.utc)
YEAR = NOW.year
e = html.escape


def days_since(iso):
    if not iso:
        return None
    return (NOW - datetime.fromisoformat(iso.replace("Z", "+00:00"))).days


def score(r):
    """0-100: popularity (log stars) + activity + license. Archived repos sink."""
    if "stars" not in r:
        return 0
    pop = min(math.log10(r["stars"] + 1) / 5, 1) * 60          # 100k stars = full marks
    d = days_since(r.get("pushed_at"))
    act = 30 if d is not None and d <= 30 else 20 if d is not None and d <= 180 else 5 if d is not None and d <= 365 else 0
    lic = 10 if r.get("license") else 0
    s = pop + act + lic
    return round(s * (0.3 if r.get("archived") else 1))


def fmt_num(n):
    return f"{n/1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)


def fmt_age(iso):
    d = days_since(iso)
    if d is None:
        return "—"
    return "today" if d == 0 else f"{d} day{'s' * (d != 1)} ago" if d < 60 else f"{d // 30} months ago"


def repos_for(p):
    fetched = {r["full_name"].lower(): r for r in DATA["products"].get(p["slug"], [])}
    repos = list(fetched.values()) or [{"full_name": f, "html_url": f"https://github.com/{f}"} for f in p["repos"]]
    for r in repos:
        r["score"] = score(r)
    return sorted(repos, key=lambda r: (-r["score"], r["full_name"].lower()))


def hosting_box():
    items = [a for a in SITE["hosting_affiliates"] if a["url"]]
    if not items:
        return ""
    lis = "".join(
        f'<li><a href="{e(a["url"])}" rel="sponsored nofollow noopener" target="_blank">{e(a["name"])}</a> · {e(a["blurb"])}</li>'
        for a in items)
    return f'<aside class="host"><h2>Where to host it</h2><p>All of these run happily on a small VPS (2 GB RAM is plenty to start).</p><ul>{lis}</ul></aside>'


def page(title, desc, path, body, jsonld=None):
    canon = f"{BASE}{path}" if BASE else path
    ld = f'<script type="application/ld+json">{json.dumps(jsonld)}</script>' if jsonld else ""
    root = os.path.relpath("/", path if path.endswith("/") else os.path.dirname(path)).replace(os.sep, "/")
    root = "" if root == "." else root + "/"
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{e(canon)}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<link rel="stylesheet" href="{root}style.css">{ld}</head><body>
<header><a class="logo" href="{root}">{e(SITE["site_name"])}</a><span>{e(SITE["tagline"])}</span></header>
<main>{body}</main>
<footer><p>Data from the GitHub API, refreshed daily · last update {NOW:%Y-%m-%d}.</p>
<p class="disc">Some links on this site are affiliate links: if you sign up through them we may earn a commission at no extra cost to you. Rankings are computed automatically from public data and are never paid for.</p></footer>
</body></html>"""


def product_page(p):
    repos = repos_for(p)
    has_data = any("stars" in r for r in repos)
    top = repos[0]["full_name"].split("/")[1] if repos else ""
    rows, cards = [], []
    for i, r in enumerate(repos, 1):
        name = r["full_name"].split("/")[1]
        aff = SITE["repo_affiliates"].get(r["full_name"])
        rows.append(f"<tr><td>{i}</td><td><a href='#{e(name.lower())}'>{e(name)}</a></td>"
                    f"<td>{fmt_num(r['stars']) if 'stars' in r else '—'}</td><td>{e(r.get('license') or '—')}</td>"
                    f"<td>{fmt_age(r.get('pushed_at'))}</td><td><b>{r['score'] if has_data else '—'}</b></td></tr>")
        links = [f'<a href="{e(r["html_url"])}" rel="noopener" target="_blank">GitHub</a>']
        if r.get("homepage"):
            links.append(f'<a href="{e(r["homepage"])}" rel="noopener" target="_blank">Website</a>')
        if aff:
            links.append(f'<a href="{e(aff)}" rel="sponsored nofollow noopener" target="_blank">Try the hosted version</a>')
        badges = "".join(f"<span class='tag'>{e(t)}</span>" for t in r.get("topics", [])[:5])
        warn = "<p class='warn'>⚠️ This project is archived and no longer maintained.</p>" if r.get("archived") else ""
        new = " <span class='new'>auto-discovered</span>" if r.get("discovered") else ""
        cards.append(f"""<section class="card" id="{e(name.lower())}"><h3>{i}. {e(name)}{new}</h3>
<p>{e(r.get('description') or 'Open-source alternative to ' + p['name'] + '.')}</p>{warn}
<p class="meta">{e(r.get('language') or '')} {('· ' + e(r['license'])) if r.get('license') else ''}</p>
<p>{badges}</p><p class="links">{' · '.join(links)}</p></section>""")

    title = f"{len(repos)} Best Free & Open-Source {p['name']} Alternatives ({YEAR})"
    desc = (f"Self-hosted, open-source alternatives to {p['name']}, ranked by popularity and activity. "
            f"Avoid {p['pain']}.")[:300]
    faq = [
        (f"What is the best open-source alternative to {p['name']}?",
         f"Based on GitHub popularity, recent activity and licensing, {top} currently ranks highest. The ranking is recalculated daily."),
        (f"Are these {p['name']} alternatives really free?",
         "Yes: the software is open source and free to self-host. You only pay for the server you run it on, often $5–10/month. Some also offer a paid hosted version."),
        ("How is the ranking calculated?",
         "Score = popularity (GitHub stars, log scale, 60 pts) + activity (last commit, 30 pts) + an OSI-style license (10 pts). Archived projects are heavily penalised."),
    ]
    faq_html = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq)
    jsonld = [
        {"@context": "https://schema.org", "@type": "ItemList", "name": title,
         "itemListElement": [{"@type": "ListItem", "position": i, "url": r["html_url"], "name": r["full_name"].split("/")[1]}
                             for i, r in enumerate(repos, 1)]},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
    ]
    body = f"""<p class="crumb"><a href="../../">Home</a> › {e(p['category'])}</p>
<h1>{e(title)}</h1>
<p class="lead">Tired of {e(p['pain'])}? These open-source projects do the same job, and you can run them yourself for the cost of a small server.</p>
<table><thead><tr><th>#</th><th>Project</th><th>Stars</th><th>License</th><th>Last commit</th><th>Score</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table>
{hosting_box()}
{''.join(cards)}
<h2>FAQ</h2>{faq_html}"""
    return title, page(title, desc, f"/alternatives/{p['slug']}/", body, jsonld)


def index_page(entries):
    by_cat = sorted(entries, key=lambda x: x[0]["category"])
    lis = "".join(f"<li><a href='alternatives/{p['slug']}/'><b>{e(p['name'])}</b> alternatives</a>"
                  f"<span>{e(p['category'])} · {n} projects</span></li>" for p, n in by_cat)
    body = f"""<h1>Stop paying for software you can run yourself</h1>
<p class="lead">Free, open-source replacements for {len(entries)} popular paid tools, ranked automatically every day from live GitHub data.</p>
<ul class="grid">{lis}</ul>{hosting_box()}
<p class="card" style="padding:14px 18px">💰 New: <a href="tools/"><b>free money calculators</b></a>: budget, savings, debt payoff, compound interest and loan repayments.</p>"""
    return page(f"{SITE['site_name']}: Open-Source Alternatives to Paid Software ({YEAR})",
                f"Find free, self-hosted, open-source alternatives to {', '.join(p['name'] for p, _ in entries[:6])} and more. Updated daily.",
                "/", body)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "alternatives").mkdir(parents=True)
    for f in (ROOT / "static").iterdir():  # style.css, site verification files, pins/ images
        if f.is_file():
            shutil.copy(f, OUT / f.name)
        elif f.is_dir():
            shutil.copytree(f, OUT / f.name)
    entries, urls = [], ["/"]
    for p in PRODUCTS:
        d = OUT / "alternatives" / p["slug"]
        d.mkdir()
        _, html_doc = product_page(p)
        (d / "index.html").write_text(html_doc)
        entries.append((p, len(repos_for(p))))
        urls.append(f"/alternatives/{p['slug']}/")
    (OUT / "tools").mkdir()
    (OUT / "tools" / "index.html").write_text(page("Free Money Calculators: Budget, Savings & Debt Payoff",
        "Free budget, savings goal and debt payoff calculators. Private, instant, no sign-up.", "/tools/", tools.index_body()))
    urls.append("/tools/")
    for make in tools.PAGES:
        title, desc, slug, body, ld = make()
        (OUT / "tools" / slug).mkdir(parents=True)
        (OUT / "tools" / slug / "index.html").write_text(page(title, desc, f"/tools/{slug}/", body, ld))
        urls.append(f"/tools/{slug}/")
    (OUT / "index.html").write_text(index_page(entries))
    (OUT / "404.html").write_text(page("Not found", "Page not found", "/", f"<h1>Page not found</h1><p><a href='{(BASE or '') + '/'}'>Go home</a></p>"))
    if BASE:
        sm = "".join(f"<url><loc>{e(BASE + u)}</loc><lastmod>{NOW:%Y-%m-%d}</lastmod></url>" for u in urls)
        (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
        (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    else:
        (OUT / "robots.txt").write_text("User-agent: *\nAllow: /\n")
    (OUT / ".nojekyll").write_text("")
    print(f"built {len(urls)} pages into {OUT}")


if __name__ == "__main__":
    main()

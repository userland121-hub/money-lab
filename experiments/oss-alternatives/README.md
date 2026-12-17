# Experiment: SelfHostFree (open-source alternatives site)

**Branch:** `exp/oss-alternatives-site` · **Start:** 2026-12-17 · **Budget:** $0 · ~1 h of human setup

A site that runs itself. Every day GitHub Actions:
1. `scripts/fetch.py` pulls live stats (stars, license, last commit) for every listed project from the GitHub API,
   and **auto-discovers new projects** whose description says "alternative to <product>"
2. `scripts/build.py` re-ranks them and regenerates every page (SEO titles, FAQ + ItemList structured data, sitemap)
3. The site is deployed to GitHub Pages (free hosting)

Money comes from **hosting referral links** (people who self-host need a server) and optional
per-project affiliate links. Every page includes an affiliate disclosure, and links are marked `rel="sponsored"`.

## Hypothesis
If the site publishes 20+ daily-updated "X alternatives" pages, it will get ≥ 1,000 search visits/month
within 6 months and ≥ 1 hosting referral signup/month.

## Success metric
- Scale (add 50+ more products, a custom domain): ≥ 1,000 visits/month or first referral by month 6
- Kill: < 100 visits/month at month 6

## Your one-time setup (only you can do this)
1. Push this repo to GitHub → **Settings → Pages → Source: GitHub Actions**
2. **Actions → "oss-alternatives site" → Run workflow** (afterwards it runs by itself daily)
3. Add the site to **Google Search Console** and submit `<site>/sitemap.xml`
4. Sign up for referral programs (DigitalOcean, Hetzner, Vultr, Linode) and paste the links into
   `config/site.json` → `hosting_affiliates[].url`. Providers with an empty URL are hidden.
5. Payouts go to *your* PayPal/bank via those programs.

## Grow it (optional, no code needed)
- Add products to `config/products.json`: each one becomes a new page automatically.

## Run locally
```bash
GITHUB_TOKEN=$(gh auth token) python3 scripts/fetch.py
SITE_URL=http://localhost:8000 python3 scripts/build.py && python3 -m http.server -d public
```

## Log
| Date | Action | Result |
|------|--------|--------|
| 2026-12-17 | Built generator, 20 product pages, daily workflow | Not yet deployed |

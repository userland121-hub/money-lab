# Money Lab: notes for Claude

The owner is not technical and wants money-making work done for them. Explain in plain words, give
copy-paste steps for anything only they can do (accounts, payouts, posting), and be honest about how long
income takes. Never ask them to paste passwords, API keys or bank details into chat.

## Tools available: pick the best one for the job

| Need | Use | Notes |
|------|-----|-------|
| Questions about this repo / how things connect | **graphify** skill (`/graphify .`, then `graphify query`) | Installed in every cloud chat by the environment setup script |
| Running commands with less output | **rtk** (automatic hook; `rtk gain` shows savings) | Installed in every cloud chat |
| Web search, research, current facts | **Perplexity** MCP → Firecrawl search → `web-fetch` agent | Perplexity/Firecrawl need `PERPLEXITY_API_KEY` / `FIRECRAWL_API_KEY`; many sites are blocked by the cloud network |
| Reading one web page | Firecrawl `firecrawl_scrape`, else `web-fetch` agent | |
| Browser automation, screenshots, testing pages | **Playwright** MCP, or the preinstalled Playwright in Node | Use for checking pages and rendering images |
| Analytics | **PostHog** MCP | Needs `POSTHOG_API_KEY`; host blocked in the cloud network |
| Connecting apps (Gmail, Slack, …) | **Composio** MCP | Needs `COMPOSIO_MCP_URL` |
| Spreadsheets | `xlsx` skill (openpyxl + recalc check) | Always run the recalc check; verify numbers independently |
| Pages to share | `claude-artifacts` tools | |

MCP servers are configured in `.mcp.json`. If one fails to connect, say so and use the next option.

## Live projects (check these before starting something new)

1. **SelfHostFree site**: `experiments/oss-alternatives/`. Auto-built daily by GitHub Actions and published to
   GitHub Pages from `main` at https://userland121-hub.github.io/money-lab/ (verified in Google Search Console).
   - 61 "alternatives" pages: add products in `config/products.json` (verify repos exist with `git ls-remote`).
   - Money: Vultr referral link in `config/site.json`.
   - Free calculators + "answer pages" (credit-card payoff by balance, how to save $X) in `scripts/tools.py` (`/tools/…`), all linking to the Payhip templates. Numbers are computed at build time; check new ones against a closed-form formula.
   - Pin images for Pinterest live in `static/pins/`.
   - To publish: commit, merge into `main`, push; watch the "oss-alternatives site" workflow run.
2. **Spreadsheet templates sold on Payhip**: `experiments/etsy-templates/` (name is historical; sold on Payhip, not Etsy).
   - Budget https://payhip.com/b/gVMPp · Savings https://payhip.com/b/H1IO7 · Debt https://payhip.com/b/12pcv · Bundle https://payhip.com/b/wJY79
   - `build_templates.py` rebuilds the .xlsx files (not committed: the repo is public, so never commit paid files).
   - `PINTEREST.md`, `make_pin_schedule.py` → `pinterest-30-days.csv` for Pinterest bulk scheduling.
3. **Other**: owner has a Revolut referral link (share only with people they know). Ideas are in `ideas/`, results go in `tracking/`.

## Rules
- The repo is **public**: no paid product files, secrets or personal details in commits.
- Read any install script before running it; pin versions.
- Follow `GIT_WORKFLOW.md`.

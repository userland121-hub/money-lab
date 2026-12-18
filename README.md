# Money Lab 💰

A personal lab for **finding, testing, and scaling ways to make money**.

The rule: every idea gets tested cheaply and quickly, measured honestly, then either
**scaled**, **iterated**, or **killed**.

## Pipeline

```
 💡 Idea  ──►  🔍 Research  ──►  🧪 Experiment  ──►  📊 Review  ──►  🚀 Scale / 🪦 Kill
 ideas/        ideas/            experiments/         tracking/
```

| Stage | Where | Exit criteria |
|-------|-------|---------------|
| Idea | `ideas/<name>.md` (from `templates/idea.md`) | Scored ≥ 15/25 |
| Experiment | `experiments/<name>/` (from `templates/experiment.md`) | Ran for the planned time/budget |
| Review | `tracking/income-log.csv` + experiment results | Decision: scale / iterate / kill |

## Layout

```
ideas/         one markdown file per idea, scored
experiments/   one folder per active/finished experiment (code, notes, results)
templates/     idea + experiment templates
tracking/      income & expense log, ideas board
GIT_WORKFLOW.md  how branches, commits, and releases work here
```

## Idea categories to explore

- **Services / freelancing**: fastest cash, trades time for money
- **Digital products**: templates, ebooks, courses, presets
- **Software**: micro-SaaS, browser extensions, APIs, bots
- **Content**: newsletter, YouTube, blog + affiliates/ads
- **Commerce**: print-on-demand, reselling, dropshipping
- **Automation-for-hire**: scrapers, integrations, AI workflows for small businesses

## Quick start

```bash
cp templates/idea.md ideas/my-idea.md          # capture an idea
git switch -c idea/my-idea                     # work on it on a branch (see GIT_WORKFLOW.md)
```

## MCP servers (Claude Code)

`.mcp.json` sets up these MCP servers for this project: Perplexity, Firecrawl, PostHog, Playwright and Composio.
Before you start Claude Code, set these variables in your shell:

| Variable | Where to get it |
|---|---|
| `PERPLEXITY_API_KEY` | perplexity.ai → Settings → API |
| `FIRECRAWL_API_KEY` | firecrawl.dev → Dashboard → API Keys |
| `POSTHOG_API_KEY` | PostHog → Settings → Personal API keys (MCP Server preset) |
| `COMPOSIO_MCP_URL` | Composio dashboard → MCP → your server URL |

Playwright needs no key. Run `/mcp` inside Claude Code to approve the servers and check their status.

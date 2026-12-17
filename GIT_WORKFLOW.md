# Git Workflow: GitHub Flow (adapted for experiments)

**Why this model:** this is a solo, fast-moving project made of many small,
independent bets. Git Flow (develop/release/hotfix branches) is too heavy for that.
**GitHub Flow** keeps one always-good `main` plus short-lived branches, one per idea or
experiment, which fits "try many things cheaply".

## Branches

| Branch | Purpose | Lifetime |
|--------|---------|----------|
| `main` | Source of truth. Always clean: ideas logged, live projects working. | Forever |
| `idea/<name>` | Researching and scoring a new idea | Hours to days |
| `exp/<name>` | Building and running an experiment (MVP, landing page, test) | Days to weeks |
| `fix/<desc>` | Fixing something on a live money-maker | Hours |
| `chore/<desc>` | Tracking updates, templates, repo housekeeping | Hours |

Rules:
1. **Never commit directly to `main`.** Branch, then merge.
2. Keep branches short-lived. If an experiment runs long, merge progress to `main` regularly.
3. **Killed ideas still get merged**: the write-up of *why it failed* is valuable data.
   Mark them `Status: killed` instead of deleting the branch's work.

## Lifecycle

```bash
git switch main && git pull
git switch -c exp/etsy-planner-templates
# ...work...
git add -A && git commit -m "exp(etsy-planner): add 3 template mockups"
git push -u origin exp/etsy-planner-templates
# open a PR -> self-review with the checklist -> squash-merge -> delete branch
```

## Commit messages (Conventional Commits)

```
<type>(<scope>): <summary>
```

Types: `idea`, `exp`, `feat`, `fix`, `track` (income/expense logs), `docs`, `chore`

Examples:
- `idea(newsletter): score AI-tools newsletter 18/25`
- `exp(micro-saas): launch landing page + waitlist`
- `track: log November income ($240)`
- `docs(etsy): post-mortem, killed (CAC too high)`

## Tags = milestones

Tag `main` when something meaningful happens, so you can look back at the timeline:

```bash
git tag -a first-dollar -m "First $1 earned (etsy templates)"
git tag -a v2026.12 -m "December review"
```

## Monthly review

On the 1st of each month, on a `chore/review-YYYY-MM` branch:
1. Update `tracking/income-log.csv`
2. Decide scale / iterate / kill for every active experiment
3. Merge and tag `vYYYY.MM`

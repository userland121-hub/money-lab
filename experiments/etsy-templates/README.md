# Experiment: Spreadsheet templates (sold on Payhip)

**Start:** 2026-12-18 · **Budget:** ~US$1 in listing fees (plus any one-time shop setup fee Etsy charges) · ~1 h of human setup

## What's here
- `files/` (not in git, because this repo is public; rebuild with `python3 build_templates.py`): the 3 products (Excel; also open in Google Sheets, Numbers and LibreOffice). Every number is a live formula; buyers type only in the light-yellow cells.
- `listing-images/` (not in git): 7 product photos at 2000×1600 (Etsy's recommended size).
- `LISTINGS.md`: titles, 13 tags, descriptions and prices for each listing, ready to paste.
- `build_templates.py`: regenerates `files/` (`python3 build_templates.py`).

## Hypothesis
If 4 listings (3 templates + a bundle) are live on Etsy, at least 1 sale will happen within 30 days.

## Success metric
- Scale if: ≥ 1 sale in 30 days → add more templates (wedding budget, travel budget, sinking funds, small-business tracker)
- Iterate if: views but no sales → change photos/price, run a 25% sale
- Kill if: < 50 views in 30 days

## Your one-time setup
1. Open a shop at etsy.com/sell (name, bank details, ID check).
2. For each listing in `LISTINGS.md`: add photos, paste title, tags and description, set price, upload the file(s).
3. Log every sale in `tracking/income-log.csv`.

## Log
| Date | Action | Result |
|------|--------|--------|
| 2026-12-18 | Built 3 templates, photos and listings | Ready to list |
| 2026-12-18 | Chose Payhip (free, no listing fees) over Etsy. All 4 products live (first: https://payhip.com/b/gVMPp); 4 Pinterest pins posted | Waiting for first sale |

#!/usr/bin/env python3
"""Write pinterest-30-days.csv: one pin a day for 30 days, for Pinterest's bulk "Create Pins" CSV upload.
Images are served from the GitHub Pages site (experiments/oss-alternatives/static/pins/)."""
import csv
from datetime import date, timedelta
from pathlib import Path

SITE = "https://userland121-hub.github.io/money-lab"
BOARD = "Budget Templates & Money Tips"
LINK = {"budget": "https://payhip.com/b/gVMPp", "savings": "https://payhip.com/b/H1IO7",
        "debt": "https://payhip.com/b/12pcv", "bundle": "https://payhip.com/b/wJY79"}
CALC = {"budget": f"{SITE}/tools/budget-calculator/", "savings": f"{SITE}/tools/savings-goal-calculator/",
        "debt": f"{SITE}/tools/debt-payoff-calculator/"}
KW = {"budget": "budget template, budget planner, budget spreadsheet, monthly budget, personal finance",
      "savings": "savings tracker, savings goals, emergency fund, savings challenge, money tips",
      "debt": "debt payoff, debt snowball, debt free, debt avalanche, pay off credit card",
      "bundle": "budget bundle, budget template, new year budget, money goals, financial planner"}
PINS = [  # (image, product, title, description, use calculator link?)
 ("bundle-1", "bundle", "Budget Bundle 2027: Budget Planner + Savings Tracker + Debt Payoff", "Take control of your money in 2027 with 3 easy spreadsheet templates for Excel and Google Sheets. Instant download.", False),
 ("budget-1", "budget", "Monthly Budget Planner Spreadsheet (Excel & Google Sheets)", "Stop wondering where your money goes. Plan vs actual for every category, savings rate and a full-year overview, all calculated for you.", False),
 ("debt-1", "debt", "Debt Payoff Planner: Find Your Debt-Free Date", "Enter your debts and see which to pay first, when each is paid off and the total interest. Snowball or avalanche method.", False),
 ("savings-1", "savings", "Savings Goal Tracker: How Much to Save Each Month", "Track up to 10 savings goals with progress bars and a monthly target for each. Excel and Google Sheets.", False),
 ("debt-2", "debt", "Free Debt Payoff Calculator: Snowball vs Avalanche", "Compare both debt payoff methods with your real numbers. Free, no sign-up, nothing saved.", True),
 ("budget-2", "budget", "How to Finally Stick to a Budget in 2027", "A simple monthly budget spreadsheet that does the maths for you. Type your numbers, the totals and charts update themselves.", False),
 ("savings-2", "savings", "Build Your Emergency Fund in 12 Months", "Know exactly how much to put aside each month to build your emergency fund on time. Savings tracker for Excel and Google Sheets.", False),
 ("bundle-2", "bundle", "Budget, Save and Pay Off Debt in One Place", "3 easy money spreadsheets: monthly budget planner, savings goal tracker and debt payoff planner.", False),
 ("budget-3", "budget", "See Your Whole Year of Spending at a Glance", "Year totals, monthly averages and spending by category, filled in automatically from your monthly budgets.", False),
 ("savings-3", "savings", "Free Savings Goal Calculator: How Much to Save Per Month", "Enter your goal and deadline, see what to save per month, fortnight and week. Free, nothing saved.", True),
 ("debt-3", "debt", "Pay Off Credit Cards Faster with a Debt Payoff Plan", "A debt payoff spreadsheet that rolls every paid-off payment into the next debt automatically.", False),
 ("bundle-3", "bundle", "Your 2027 Money Plan, Done for You", "Budget planner + savings tracker + debt payoff planner. New Year money reset in 3 spreadsheets.", False),
 ("budget-1", "budget", "Free Budget Calculator with the 50/30/20 Rule", "See what's left over each month, your savings rate, and how you compare to the 50/30/20 rule. Free and private.", True),
 ("debt-2", "debt", "Debt Snowball vs Avalanche: Which Pays Off Debt Faster?", "See both methods side by side with your own debts. Debt payoff planner for Excel and Google Sheets.", False),
 ("savings-3", "savings", "Save $5,000 in 2027: Savings Goal Tracker", "A savings challenge tracker that tells you what to save each month to hit your goal.", False),
]
rows = []
start = date.today() + timedelta(days=1)
for i in range(30):
    img, prod, title, desc, calc = PINS[i % len(PINS)]
    link = CALC[prod] if calc and prod in CALC else LINK[prod]
    tags = " ".join("#" + k.strip().replace(" ", "") for k in KW[prod].split(",")[:4])
    rows.append({"Title": title[:100], "Media URL": f"{SITE}/pins/{img}.png", "Pinterest board": BOARD, "Thumbnail": "",
                 "Description": f"{desc} {tags}"[:500], "Link": link,
                 "Publish date": f"{start + timedelta(days=i):%Y-%m-%d}T08:00:00", "Keywords": KW[prod]})
out = Path(__file__).resolve().parent / "pinterest-30-days.csv"
with out.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
print("wrote", out, len(rows), "pins", rows[0]["Publish date"], "→", rows[-1]["Publish date"])

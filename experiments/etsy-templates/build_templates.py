#!/usr/bin/env python3
"""Build the three sellable spreadsheet templates into ./files/.

Run: python3 build_templates.py
Every number a buyer sees is a live formula; inputs are the light-yellow cells.
Numbers use no currency symbol so the templates work with any currency.
"""
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.formatting.rule import CellIsRule, DataBarRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation

OUT = Path(__file__).resolve().parent / "files"
OUT.mkdir(exist_ok=True)

# ---------- style ----------
FONT = "Arial"
DARK = "2F5D50"      # deep green
SAGE = "E3EDE8"      # light sage
INPUT = "FFF6D5"     # soft yellow = cells you fill in
GREY = "6B7280"
MONEY = '#,##0.00;-#,##0.00;"–"'
PCT = "0.0%"
thin = Side(style="thin", color="D1D5DB")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)


def f(bold=False, size=10, color="111827", italic=False):
    return Font(name=FONT, bold=bold, size=size, color=color, italic=italic)


def fill(c):
    return PatternFill("solid", start_color=c, end_color=c)


def title(ws, text, sub=None, width_to="F"):
    ws["B2"] = text
    ws["B2"].font = f(True, 18, DARK)
    if sub:
        ws["B3"] = sub
        ws["B3"].font = f(size=9, color=GREY, italic=True)
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 2


def header(ws, row, col, labels):
    for i, lab in enumerate(labels):
        c = ws.cell(row=row, column=col + i, value=lab)
        c.font = f(True, 10, "FFFFFF")
        c.fill = fill(DARK)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BOX
    ws.row_dimensions[row].height = 30


def cell(ws, ref, value=None, fmt=None, inp=False, bold=False, bg=None, align=None):
    c = ws[ref]
    if value is not None:
        c.value = value
    c.font = f(bold, color="1F3A8A" if inp else "111827")
    c.border = BOX
    if inp:
        c.fill = fill(INPUT)
    elif bg:
        c.fill = fill(bg)
    if fmt:
        c.number_format = fmt
    if align:
        c.alignment = Alignment(horizontal=align)
    return c


def legend(ws, row, col=2):
    ws.cell(row=row, column=col, value="").fill = fill(INPUT)
    ws.cell(row=row, column=col).border = BOX
    ws.cell(row=row, column=col + 1, value="← light-yellow cells: type here. Everything else calculates itself.").font = f(size=9, color=GREY)


def fix_chart(ch):
    ch.roundedCorners = False
    ch.y_axis.number_format = "#,##0"
    if ch.legend is not None:
        ch.legend.overlay = False
        ch.legend.position = "b"
    if ch.title is not None:
        ch.title.overlay = False
    for ax in (ch.x_axis, ch.y_axis):
        ax.delete = False


def how_to(wb, heading, steps):
    ws = wb.active
    ws.title = "Start here"
    title(ws, heading, "Works in Microsoft Excel, Google Sheets, Apple Numbers and LibreOffice. Any currency.")
    ws.column_dimensions["B"].width = 4
    ws.column_dimensions["C"].width = 95
    r = 5
    for i, s in enumerate(steps, 1):
        ws.cell(row=r, column=2, value=i).font = f(True, 12, DARK)
        c = ws.cell(row=r, column=3, value=s)
        c.font = f(size=11)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.row_dimensions[r].height = 32
        r += 1
    r += 1
    ws.cell(row=r, column=2).fill = fill(INPUT)
    ws.cell(row=r, column=2).border = BOX
    ws.cell(row=r, column=3, value="Light-yellow cells are yours to fill in. Leave the other cells alone: they hold the formulas.").font = f(size=10, color=GREY)
    ws.cell(row=r + 1, column=3, value="Google Sheets: upload the file to Google Drive, then open it with Google Sheets.").font = f(size=10, color=GREY)
    ws.cell(row=r + 2, column=3, value="For personal use only. Please don't resell or share this file.").font = f(size=10, color=GREY)
    return ws


# =====================================================================
# 1. Monthly budget planner (12 months + yearly overview)
# =====================================================================
MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
CATS = ["Rent / mortgage", "Electricity & gas", "Water", "Internet & phone", "Groceries",
        "Eating out & takeaway", "Transport & fuel", "Car costs", "Insurance", "Health & medical",
        "Debt repayments", "Subscriptions", "Personal care", "Clothing", "Fun & entertainment",
        "Gifts", "Kids / pets", "Savings", "Emergency fund", "Other"]
INC_H = 11
INC_ROWS = range(12, 18)      # 6 income lines
INC_TOT = 18
EXP_H = 21
EXP_ROWS = range(22, 42)      # 20 categories
EXP_TOT = 42
EX_INCOME = [("Paycheck 1", 2400, 2400), ("Paycheck 2", 2400, 2400), ("Side income", 300, 220)]
EX_EXP = [1600, 120, 40, 90, 600, 150, 180, 100, 120, 60, 200, 45, 50, 60, 120, 40, 0, 400, 200, 50]
EX_ACT = [1600, 134, 38, 90, 655, 212, 171, 0, 120, 25, 200, 52, 40, 89, 160, 30, 0, 400, 200, 35]


def month_sheet(wb, m, example):
    ws = wb.create_sheet(m)
    title(ws, f"{m} budget", "Example numbers are filled in for January. Replace them with yours." if example else None)
    for col, w in zip("BCDEF", (30, 14, 14, 15, 3)):
        ws.column_dimensions[col].width = w
    # summary
    header(ws, 5, 2, ["Summary", "Planned", "Actual"])
    rows = [("Income", f"=C{INC_TOT}", f"=D{INC_TOT}", MONEY),
            ("Spending", f"=C{EXP_TOT}", f"=D{EXP_TOT}", MONEY),
            ("Left over", "=C6-C7", "=D6-D7", MONEY),
            ("Savings rate (left over ÷ income)", "=IF(C6>0,C8/C6,0)", "=IF(D6>0,D8/D6,0)", PCT)]
    for i, (lab, p, a, fm) in enumerate(rows, 6):
        cell(ws, f"B{i}", lab, bold=True, bg=SAGE)
        cell(ws, f"C{i}", p, fm, bold=True)
        cell(ws, f"D{i}", a, fm, bold=True)
    ws.conditional_formatting.add("C8:D8", CellIsRule(operator="lessThan", formula=["0"], font=Font(name=FONT, bold=True, color="B91C1C")))
    # income
    header(ws, INC_H, 2, ["Income source", "Planned", "Actual"])
    defaults = ["Paycheck 1", "Paycheck 2", "Side income", "Other income", "", ""]
    for k, r in enumerate(INC_ROWS):
        cell(ws, f"B{r}", defaults[k], inp=True)
        p = a = None
        if example and k < len(EX_INCOME):
            _, p, a = EX_INCOME[k]
        cell(ws, f"C{r}", p, MONEY, inp=True)
        cell(ws, f"D{r}", a, MONEY, inp=True)
    cell(ws, f"B{INC_TOT}", "Total income", bold=True, bg=SAGE)
    cell(ws, f"C{INC_TOT}", f"=SUM(C{INC_ROWS[0]}:C{INC_ROWS[-1]})", MONEY, bold=True, bg=SAGE)
    cell(ws, f"D{INC_TOT}", f"=SUM(D{INC_ROWS[0]}:D{INC_ROWS[-1]})", MONEY, bold=True, bg=SAGE)
    # expenses
    header(ws, EXP_H, 2, ["Spending category", "Planned", "Actual", "Under (+) / over (–)"])
    for k, r in enumerate(EXP_ROWS):
        cell(ws, f"B{r}", f'=IF(Setup!$B${6 + k}="","",Setup!$B${6 + k})')
        cell(ws, f"C{r}", EX_EXP[k] if example else None, MONEY, inp=True)
        cell(ws, f"D{r}", EX_ACT[k] if example else None, MONEY, inp=True)
        cell(ws, f"E{r}", f"=C{r}-D{r}", MONEY)
    ws.conditional_formatting.add(f"E{EXP_ROWS[0]}:E{EXP_TOT}", CellIsRule(operator="lessThan", formula=["0"], font=Font(name=FONT, color="B91C1C", bold=True)))
    cell(ws, f"B{EXP_TOT}", "Total spending", bold=True, bg=SAGE)
    for col in "CDE":
        cell(ws, f"{col}{EXP_TOT}", f"=SUM({col}{EXP_ROWS[0]}:{col}{EXP_ROWS[-1]})" if col != "E" else f"=C{EXP_TOT}-D{EXP_TOT}", MONEY, bold=True, bg=SAGE)
    ws["B44"] = "Notes"
    ws["B44"].font = f(True, 10, DARK)
    ws.merge_cells("B45:E48")
    cell(ws, "B45", inp=True).alignment = Alignment(wrap_text=True, vertical="top")
    legend(ws, 50)
    # chart
    ch = BarChart()
    ch.type = "bar"
    ch.title = "Planned vs actual spending"
    ch.add_data(Reference(ws, min_col=3, max_col=4, min_row=EXP_H, max_row=EXP_ROWS[-1]), titles_from_data=True)
    ch.set_categories(Reference(ws, min_col=2, min_row=EXP_ROWS[0], max_row=EXP_ROWS[-1]))
    ch.x_axis.scaling.orientation = "maxMin"
    ch.height, ch.width = 14, 16
    ch.series[0].graphicalProperties.solidFill = "A7C4B5"
    ch.series[1].graphicalProperties.solidFill = DARK
    fix_chart(ch)
    ws.add_chart(ch, "H5")
    ws.freeze_panes = "A5"


def build_budget():
    wb = Workbook()
    how_to(wb, "Monthly Budget Planner", [
        "Go to the Setup tab and type your spending categories (or keep the ones already there). They copy into every month automatically.",
        "Each month has its own tab. At the start of the month, type how much you PLAN to earn and spend in the light-yellow cells.",
        "During the month, type what you ACTUALLY earned and spent. Red numbers show where you went over.",
        "The Summary at the top of each month shows what's left over and your savings rate.",
        "The Year overview tab adds up every month for you: totals, averages and a chart of the whole year.",
        "January has example numbers so you can see how it works. Delete them and type your own.",
    ])
    s = wb.create_sheet("Setup")
    title(s, "Setup", "Type your spending categories. Leave a row blank if you don't need it.")
    s.column_dimensions["B"].width = 34
    header(s, 5, 2, ["Spending categories (up to 20)"])
    for i, c in enumerate(CATS):
        cell(s, f"B{6 + i}", c, inp=True)
    legend(s, 28)
    for i, m in enumerate(MONTHS):
        month_sheet(wb, m, example=(i == 0))
    # overview
    o = wb.create_sheet("Year overview", 2)
    title(o, "Year overview", "Everything here fills in by itself from the month tabs.")
    widths = {"B": 36, "C": 13, "D": 13, "E": 13, "F": 13, "G": 13, "H": 12}
    for k, v in widths.items():
        o.column_dimensions[k].width = v
    header(o, 5, 2, ["Month", "Income planned", "Income actual", "Spending planned", "Spending actual", "Left over", "Savings rate"])
    for i, m in enumerate(MONTHS):
        r = 6 + i
        cell(o, f"B{r}", m, bg=SAGE)
        cell(o, f"C{r}", f"={m}!C6", MONEY)
        cell(o, f"D{r}", f"={m}!D6", MONEY)
        cell(o, f"E{r}", f"={m}!C7", MONEY)
        cell(o, f"F{r}", f"={m}!D7", MONEY)
        cell(o, f"G{r}", f"=D{r}-F{r}", MONEY)
        cell(o, f"H{r}", f"=IF(D{r}>0,G{r}/D{r},0)", PCT)
    cell(o, "B18", "Year total", bold=True, bg=SAGE)
    for col in "CDEFG":
        cell(o, f"{col}18", f"=SUM({col}6:{col}17)", MONEY, bold=True, bg=SAGE)
    cell(o, "H18", "=IF(D18>0,G18/D18,0)", PCT, bold=True, bg=SAGE)
    cell(o, "B19", "Monthly average (months with income)", bold=True, bg=SAGE)
    for col in "CDEFG":
        cell(o, f"{col}19", f'=IF(COUNTIF(D6:D17,">0")=0,0,{col}18/COUNTIF(D6:D17,">0"))', MONEY, bold=True, bg=SAGE)
    o.conditional_formatting.add("G6:G19", CellIsRule(operator="lessThan", formula=["0"], font=Font(name=FONT, color="B91C1C", bold=True)))
    # category x month actual
    o["B22"] = "Actual spending by category"
    o["B22"].font = f(True, 12, DARK)
    header(o, 23, 2, ["Category"] + [m[:3] for m in MONTHS] + ["Year total", "Avg / month"])
    for k in range(20):
        r = 24 + k
        src = EXP_ROWS[0] + k
        cell(o, f"B{r}", f'=IF(Setup!$B${6 + k}="","",Setup!$B${6 + k})', bg=SAGE)
        for j, m in enumerate(MONTHS):
            cell(o, f"{L(3 + j)}{r}", f"={m}!D{src}", MONEY)
        cell(o, f"O{r}", f"=SUM(C{r}:N{r})", MONEY, bold=True)
        cell(o, f"P{r}", f'=IF(COUNTIF($D$6:$D$17,">0")=0,0,O{r}/COUNTIF($D$6:$D$17,">0"))', MONEY)
    for j in range(3, 17):
        o.column_dimensions[L(j)].width = max(o.column_dimensions[L(j)].width or 0, 11)
    cell(o, "B44", "Total", bold=True, bg=SAGE)
    for j in range(3, 17):
        cl = L(j)
        cell(o, f"{cl}44", f"=SUM({cl}24:{cl}43)", MONEY, bold=True, bg=SAGE)
    ch = BarChart()
    ch.title = "Income vs spending by month"
    ch.add_data(Reference(o, min_col=4, max_col=4, min_row=5, max_row=17), titles_from_data=True)
    ch.add_data(Reference(o, min_col=6, max_col=6, min_row=5, max_row=17), titles_from_data=True)
    ch.set_categories(Reference(o, min_col=2, min_row=6, max_row=17))
    ch.series[0].graphicalProperties.solidFill = "A7C4B5"
    ch.series[1].graphicalProperties.solidFill = DARK
    ch.height, ch.width = 9, 18
    fix_chart(ch)
    o.add_chart(ch, "J4")
    o.freeze_panes = "C6"
    p = OUT / "Monthly-Budget-Planner.xlsx"
    wb.save(p)
    return p


# =====================================================================
# 2. Savings goal tracker
# =====================================================================
G0, GN = 6, 15          # 10 goals
D0, DN = 5, 504         # 500 deposit rows


def build_savings():
    wb = Workbook()
    how_to(wb, "Savings Goal Tracker", [
        "On the Goals tab, type up to 10 things you're saving for, how much each costs, and the date you want it by.",
        "If you've already saved some money for a goal, type it in 'Already saved'.",
        "Every time you put money aside, add a row on the Deposits tab: the date, pick the goal from the drop-down, and the amount.",
        "Taking money out? Type it as a negative number, like -50.",
        "The Goals tab shows your progress bar, what's left, and exactly how much to save each month to hit your date.",
        "Three example goals and deposits are filled in so you can see how it works. Delete them and add your own.",
    ])
    g = wb.create_sheet("Goals")
    title(g, "My savings goals", "Example goals are filled in. Replace them with yours.")
    for col, w in zip("BCDEFGHIJK", (26, 13, 13, 14, 13, 13, 12, 11, 14, 14)):
        g.column_dimensions[col].width = w
    header(g, 5, 2, ["Goal", "Target", "Already saved", "Target date", "Saved so far", "Still to save",
                     "Progress", "Months left", "Save per month", "Status"])
    ex = [("Emergency fund", 5000, 1200, date(2027, 12, 31)),
          ("Holiday", 2500, 0, date(2027, 9, 30)),
          ("New phone", 1200, 300, date(2027, 5, 31))]
    for k, r in enumerate(range(G0, GN + 1)):
        e = ex[k] if k < len(ex) else (None, None, None, None)
        cell(g, f"B{r}", e[0], inp=True)
        cell(g, f"C{r}", e[1], MONEY, inp=True)
        cell(g, f"D{r}", e[2], MONEY, inp=True)
        cell(g, f"E{r}", e[3], "d mmm yyyy", inp=True)
        cell(g, f"F{r}", f'=IF(B{r}="","",N(D{r})+SUMIFS(Deposits!$D${D0}:$D${DN},Deposits!$C${D0}:$C${DN},B{r}))', MONEY)
        cell(g, f"G{r}", f'=IF(B{r}="","",MAX(0,N(C{r})-F{r}))', MONEY)
        cell(g, f"H{r}", f'=IF(OR(B{r}="",N(C{r})<=0),"",MIN(1,F{r}/C{r}))', PCT)
        cell(g, f"I{r}", f'=IF(OR(B{r}="",E{r}=""),"",MAX(1,(YEAR(E{r})-YEAR(TODAY()))*12+MONTH(E{r})-MONTH(TODAY())))', "0", align="center")
        cell(g, f"J{r}", f'=IF(OR(B{r}="",E{r}=""),"",G{r}/I{r})', MONEY)
        cell(g, f"K{r}", f'=IF(B{r}="","",IF(N(H{r})>=1,"Reached!",IF(E{r}="","Add a date",IF(E{r}<TODAY(),"Date passed","On the way"))))', align="center")
    g.conditional_formatting.add(f"H{G0}:H{GN}", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="5B9A82"))
    g.conditional_formatting.add(f"K{G0}:K{GN}", CellIsRule(operator="equal", formula=['"Reached!"'], font=Font(name=FONT, bold=True, color="15803D")))
    g.conditional_formatting.add(f"K{G0}:K{GN}", CellIsRule(operator="equal", formula=['"Date passed"'], font=Font(name=FONT, bold=True, color="B91C1C")))
    t = GN + 1
    cell(g, f"B{t}", "All goals", bold=True, bg=SAGE)
    for col in "CDFGJ":
        cell(g, f"{col}{t}", f"=SUM({col}{G0}:{col}{GN})", MONEY, bold=True, bg=SAGE)
    cell(g, f"H{t}", f"=IF(C{t}>0,MIN(1,F{t}/C{t}),0)", PCT, bold=True, bg=SAGE)
    for col in "EIK":
        cell(g, f"{col}{t}", bg=SAGE)
    legend(g, t + 2)
    ch = BarChart()
    ch.type = "bar"
    ch.title = "Saved so far vs target"
    ch.add_data(Reference(g, min_col=6, max_col=6, min_row=5, max_row=GN), titles_from_data=True)
    ch.add_data(Reference(g, min_col=3, max_col=3, min_row=5, max_row=GN), titles_from_data=True)
    ch.set_categories(Reference(g, min_col=2, min_row=G0, max_row=GN))
    ch.x_axis.scaling.orientation = "maxMin"
    ch.series[0].graphicalProperties.solidFill = DARK
    ch.series[1].graphicalProperties.solidFill = "C9DCD2"
    ch.height, ch.width = 10, 18
    fix_chart(ch)
    g.add_chart(ch, "B20")
    g.freeze_panes = "C6"

    d = wb.create_sheet("Deposits")
    title(d, "Deposits", "Add a row every time you save. Negative amounts are withdrawals.")
    for col, w in zip("BCDE", (14, 26, 13, 36)):
        d.column_dimensions[col].width = w
    header(d, 4, 2, ["Date", "Goal (pick from list)", "Amount", "Note"])
    dv = DataValidation(type="list", formula1=f"=Goals!$B${G0}:$B${GN}", allow_blank=True)
    dv.error = "Pick a goal from the list (add new goals on the Goals tab)."
    dv.errorTitle = "Unknown goal"
    d.add_data_validation(dv)
    exd = [(date(2026, 12, 1), "Emergency fund", 200, "Payday"),
           (date(2026, 12, 1), "Holiday", 150, ""),
           (date(2026, 12, 15), "New phone", 100, "Sold old headphones")]
    for k, r in enumerate(range(D0, DN + 1)):
        e = exd[k] if k < len(exd) else (None, None, None, None)
        cell(d, f"B{r}", e[0], "d mmm yyyy", inp=True)
        cell(d, f"C{r}", e[1], inp=True)
        cell(d, f"D{r}", e[2], MONEY, inp=True)
        cell(d, f"E{r}", e[3] or None, inp=True)
    dv.add(f"C{D0}:C{DN}")
    d.freeze_panes = "B5"
    p = OUT / "Savings-Goal-Tracker.xlsx"
    wb.save(p)
    return p


# =====================================================================
# 3. Debt payoff planner (snowball / avalanche)
# =====================================================================
ND = 8                  # debts
R0, RN = 9, 248         # 240 months of schedule
BLK = {"start": 3, "int": 3 + ND, "min": 3 + 2 * ND, "extra": 3 + 3 * ND, "end": 3 + 4 * ND, "need": 3 + 5 * ND}
C_POOL = 3 + 6 * ND     # extra money available that month
C_PAID = C_POOL + 1
C_INT = C_POOL + 2
C_BAL = C_POOL + 3
DR0 = 12                # first debt row on Debts sheet


def build_debt():
    wb = Workbook()
    how_to(wb, "Debt Payoff Planner", [
        "On the Debts tab, list each debt: its name, what you owe now, the yearly interest rate (APR) and the minimum monthly payment.",
        "Type any EXTRA money you can put toward debt each month, even a small amount makes a big difference.",
        "Pick a method. Snowball pays the smallest balance first (quick wins, great motivation). Avalanche pays the highest interest first (saves the most money).",
        "The planner tells you which debt to attack first, when each one is paid off, your debt-free date and how much interest you'll pay.",
        "When a debt is paid off, its minimum payment automatically rolls over to the next one. The Payment plan tab shows every month.",
        "Four example debts are filled in so you can see how it works. Replace them with your own.",
    ])
    s = wb.create_sheet("Debts")
    title(s, "My debt payoff plan", "Example debts are filled in. Replace them with yours.")
    for col, w in zip("BCDEFGHI", (34, 14, 12, 14, 10, 14, 14, 14)):
        s.column_dimensions[col].width = w
    cell(s, "B5", "Start month", bold=True, bg=SAGE)
    cell(s, "C5", date(2027, 1, 1), "mmm yyyy", inp=True)
    cell(s, "B6", "Extra payment each month", bold=True, bg=SAGE)
    cell(s, "C6", 150, MONEY, inp=True)
    cell(s, "B7", "Method", bold=True, bg=SAGE)
    cell(s, "C7", "Snowball", inp=True, align="center")
    dv = DataValidation(type="list", formula1='"Snowball,Avalanche"', allow_blank=False)
    s.add_data_validation(dv)
    dv.add("C7")
    cell(s, "B8", "Total paid toward debt each month", bold=True, bg=SAGE)
    cell(s, "C8", f"=SUM(E{DR0}:E{DR0 + ND - 1})+N(C6)", MONEY, bold=True)
    s["D7"] = "← Snowball or Avalanche"
    s["D7"].font = f(size=9, color=GREY)

    header(s, 11, 2, ["Debt", "Balance now", "Interest rate (APR)", "Minimum payment", "Pay-off order",
                      "Paid off in (months)", "Paid off by", "Interest you'll pay"])
    ex = [("Credit card", 3200, 0.1999, 96), ("Car loan", 8500, 0.075, 260),
          ("Personal loan", 2100, 0.129, 90), ("Buy now, pay later", 600, 0, 75)]
    end_l = lambda j: L(BLK["end"] + j)
    int_l = lambda j: L(BLK["int"] + j)
    for j in range(ND):
        r = DR0 + j
        e = ex[j] if j < len(ex) else (None, None, None, None)
        cell(s, f"B{r}", e[0], inp=True)
        cell(s, f"C{r}", e[1], MONEY, inp=True)
        cell(s, f"D{r}", e[2], "0.00%", inp=True)
        cell(s, f"E{r}", e[3], MONEY, inp=True)
        # hidden sort key: smallest balance first, or highest APR first
        s[f"K{r}"] = f'=IF(N(C{r})>0,IF($C$7="Avalanche",-N(D{r}),N(C{r})),"")'
        cell(s, f"F{r}", f'=IF(N(C{r})>0,1+COUNTIF($K${DR0}:$K${DR0 + ND - 1},"<"&K{r})+COUNTIF($K${DR0}:K{r},K{r})-1,"")', "0", bold=True, align="center")
        rng = f"'Payment plan'!{end_l(j)}{R0}:{end_l(j)}{RN}"
        cell(s, f"G{r}", f'=IF(N(C{r})<=0,"",IF(\'Payment plan\'!{end_l(j)}{RN}>0.005,"20+ years",COUNTIF({rng},">0.005")+1))', "0", align="center")
        cell(s, f"H{r}", f'=IF(ISNUMBER(G{r}),EDATE($C$5,G{r}-1),"")', "mmm yyyy", align="center")
        cell(s, f"I{r}", f"=IF(N(C{r})<=0,\"\",SUM('Payment plan'!{int_l(j)}{R0}:{int_l(j)}{RN}))", MONEY)
    s.column_dimensions["K"].hidden = True
    t = DR0 + ND
    cell(s, f"B{t}", "Total", bold=True, bg=SAGE)
    cell(s, f"C{t}", f"=SUM(C{DR0}:C{t - 1})", MONEY, bold=True, bg=SAGE)
    cell(s, f"D{t}", bg=SAGE)
    cell(s, f"E{t}", f"=SUM(E{DR0}:E{t - 1})", MONEY, bold=True, bg=SAGE)
    for col in "FGH":
        cell(s, f"{col}{t}", bg=SAGE)
    cell(s, f"I{t}", f"=SUM(I{DR0}:I{t - 1})", MONEY, bold=True, bg=SAGE)
    s.conditional_formatting.add(f"F{DR0}:F{t - 1}", CellIsRule(operator="equal", formula=["1"], fill=fill("BBF7D0")))
    s.conditional_formatting.add(f"G{DR0}:G{t - 1}", CellIsRule(operator="equal", formula=['"20+ years"'], font=Font(name=FONT, bold=True, color="B91C1C")))

    # results box
    bal = f"'Payment plan'!{L(C_BAL)}"
    cell(s, "F5", "Debt-free in", bold=True, bg=SAGE)
    cell(s, "H5", f'=IF(C{t}<=0,"",IF({bal}{RN}>0.005,"20+ years",COUNTIF({bal}{R0}:{bal}{RN},">0.005")+1))', '0" months"', bold=True, align="center")
    cell(s, "F6", "Debt-free date", bold=True, bg=SAGE)
    cell(s, "H6", f'=IF(ISNUMBER(H5),EDATE(C5,H5-1),"")', "mmm yyyy", bold=True, align="center")
    cell(s, "F7", "Total interest", bold=True, bg=SAGE)
    cell(s, "H7", f"=I{t}", MONEY, bold=True)
    cell(s, "F8", "Attack first", bold=True, bg=SAGE)
    cell(s, "H8", f'=IFERROR(INDEX(B{DR0}:B{t - 1},MATCH(1,F{DR0}:F{t - 1},0)),"")', bold=True, align="center")
    for r in range(5, 9):
        s.merge_cells(f"F{r}:G{r}")
        s.merge_cells(f"H{r}:I{r}")
    s["B21"] = f'=IF(C8<SUMPRODUCT(C{DR0}:C{t - 1},D{DR0}:D{t - 1})/12,"⚠ Your payments don\'t cover the interest. Raise the extra payment.","")'
    s["B21"].font = f(True, 10, "B91C1C")
    legend(s, 23)
    ch = LineChart()
    ch.title = "Total debt over the first 5 years"

    # schedule
    p = wb.create_sheet("Payment plan")
    title(p, "Month-by-month payment plan", "Fills in automatically. No need to type anything here.")
    p.column_dimensions["B"].width = 11
    names = [f"=IF(Debts!$B${DR0 + j}=\"\",\"Debt {j + 1}\",Debts!$B${DR0 + j})" for j in range(ND)]
    labels = {"start": "Balance at start", "int": "Interest added", "min": "Minimum paid", "extra": "Extra paid",
              "end": "Balance at end", "need": "(helper) could still pay"}
    for key, c0 in BLK.items():
        p.merge_cells(start_row=6, start_column=c0, end_row=6, end_column=c0 + ND - 1)
        hc = p.cell(row=6, column=c0, value=labels[key])
        hc.font = f(True, 10, "FFFFFF")
        hc.fill = fill(DARK if key != "need" else GREY)
        hc.alignment = Alignment(horizontal="center")
        for j in range(ND):
            c = p.cell(row=8, column=c0 + j, value=names[j])
            c.font = f(True, 9, DARK)
            c.fill = fill(SAGE)
            c.alignment = Alignment(horizontal="center", wrap_text=True)
            c.border = BOX
            p.column_dimensions[L(c0 + j)].width = 11
    # pay-off order row above the helper block
    for j in range(ND):
        c = p.cell(row=7, column=BLK["need"] + j, value=f'=IF(Debts!$F${DR0 + j}="",99,Debts!$F${DR0 + j})')
        c.font = f(size=8, color=GREY)
    for c0, lab in ((C_POOL, "Extra money"), (C_PAID, "Paid this month"), (C_INT, "Interest this month"), (C_BAL, "Total debt left")):
        hc = p.cell(row=8, column=c0, value=lab)
        hc.font = f(True, 9, "FFFFFF")
        hc.fill = fill(DARK)
        hc.alignment = Alignment(horizontal="center", wrap_text=True)
        p.column_dimensions[L(c0)].width = 13
    p.cell(row=8, column=2, value="Month").font = f(True, 9, "FFFFFF")
    p.cell(row=8, column=2).fill = fill(DARK)
    p.row_dimensions[8].height = 28
    need_rng = lambda r: f"${L(BLK['need'])}{r}:${L(BLK['need'] + ND - 1)}{r}"
    rank_rng = f"${L(BLK['need'])}$7:${L(BLK['need'] + ND - 1)}$7"
    for r in range(R0, RN + 1):
        p.cell(row=r, column=2, value=f"=EDATE(Debts!$C$5,{r - R0})").number_format = "mmm yyyy"
        for j in range(ND):
            dr = DR0 + j
            S, I, M, E, N_, X = (L(BLK[k] + j) for k in ("start", "int", "min", "end", "need", "extra"))
            p[f"{S}{r}"] = f"=N(Debts!$C${dr})" if r == R0 else f"={E}{r - 1}"
            p[f"{I}{r}"] = f"={S}{r}*N(Debts!$D${dr})/12"
            p[f"{M}{r}"] = f"=MIN(N(Debts!$E${dr}),{S}{r}+{I}{r})"
            p[f"{N_}{r}"] = f"={S}{r}+{I}{r}-{M}{r}"
            p[f"{X}{r}"] = f"=MIN({N_}{r},MAX(0,${L(C_POOL)}{r}-SUMPRODUCT(({rank_rng}<{N_}$7)*({need_rng(r)}))))"
            p[f"{E}{r}"] = f"={S}{r}+{I}{r}-{M}{r}-{X}{r}"
        mins = f"{L(BLK['min'])}{r}:{L(BLK['min'] + ND - 1)}{r}"
        extras = f"{L(BLK['extra'])}{r}:{L(BLK['extra'] + ND - 1)}{r}"
        ints = f"{L(BLK['int'])}{r}:{L(BLK['int'] + ND - 1)}{r}"
        ends = f"{L(BLK['end'])}{r}:{L(BLK['end'] + ND - 1)}{r}"
        p[f"{L(C_POOL)}{r}"] = f"=Debts!$C$8-SUM({mins})"
        p[f"{L(C_PAID)}{r}"] = f"=SUM({mins})+SUM({extras})"
        p[f"{L(C_INT)}{r}"] = f"=SUM({ints})"
        p[f"{L(C_BAL)}{r}"] = f"=SUM({ends})"
        for c in range(3, C_BAL + 1):
            cc = p.cell(row=r, column=c)
            cc.number_format = MONEY
            cc.font = f(size=9)
        p.cell(row=r, column=2).font = f(size=9)
    # hide the helper block
    for j in range(ND):
        p.column_dimensions[L(BLK["need"] + j)].hidden = True
    p.freeze_panes = p.cell(row=R0, column=3)

    ch.add_data(Reference(p, min_col=C_BAL, max_col=C_BAL, min_row=8, max_row=R0 + 59), titles_from_data=True)
    ch.set_categories(Reference(p, min_col=2, min_row=R0, max_row=R0 + 59))
    ch.series[0].graphicalProperties.line.solidFill = DARK
    ch.series[0].graphicalProperties.line.width = 28000
    ch.series[0].smooth = False
    ch.height, ch.width = 9, 22
    ch.legend = None
    ch.x_axis.number_format = "mmm yyyy"
    ch.x_axis.tickLblSkip = 6
    fix_chart(ch)
    s.add_chart(ch, "B25")
    out = OUT / "Debt-Payoff-Planner.xlsx"
    wb.save(out)
    return out


if __name__ == "__main__":
    for b in (build_budget, build_savings, build_debt):
        print("built", b())

"""Free money calculator pages (debt payoff, savings goal, budget) with links to the paid templates."""
import json
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = json.loads((ROOT / "config/tools.json").read_text())["templates"]

CSS = """<style>
.calc{background:var(--card);border-radius:12px;padding:18px 20px;margin:20px 0}
.calc label{display:block;font-size:14px;color:var(--muted);margin:10px 0 4px}
.calc input,.calc select{width:100%;padding:10px;font-size:16px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--fg)}
.row{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px}
.debtrow{display:grid;grid-template-columns:2fr 1.3fr 1fr 1.2fr;gap:8px;margin-bottom:8px}
.debtrow input{padding:8px;font-size:15px}
.res{border-top:1px solid var(--line);margin-top:16px;padding-top:6px}
.big{font-size:28px;font-weight:700;margin:6px 0}
.cta{border:2px solid #2F5D50;border-radius:12px;padding:6px 20px 14px;margin:26px 0}
.btn{display:inline-block;background:#2F5D50;color:#fff!important;text-decoration:none;font-weight:700;padding:12px 22px;border-radius:999px;margin:6px 10px 0 0}
.btn.alt{background:transparent;color:#2F5D50!important;border:2px solid #2F5D50}
.small{font-size:13px;color:var(--muted)}
</style>"""

FMT = "const f=n=>isFinite(n)?n.toLocaleString(undefined,{minimumFractionDigits:2,maximumFractionDigits:2}):'–';"


def cta(key, pitch):
    t, b = T[key], T["bundle"]
    return f"""<aside class="cta"><h2>Want the full spreadsheet?</h2><p>{e(pitch)}</p>
<a class="btn" href="{e(t['url'])}" rel="noopener" target="_blank">Get the {e(t['name'])} ({e(t['price'])})</a>
<a class="btn alt" href="{e(b['url'])}" rel="noopener" target="_blank">All 3 templates ({e(b['price'])})</a>
<p class="small">Instant download · Excel, Google Sheets &amp; Numbers · any currency</p></aside>"""


def faq_block(faq):
    html_ = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq)
    ld = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    return f"<h2>FAQ</h2>{html_}", ld


def app_ld(name, desc):
    return {"@context": "https://schema.org", "@type": "WebApplication", "name": name, "description": desc,
            "applicationCategory": "FinanceApplication", "operatingSystem": "Any",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}


DISCLAIMER = '<p class="small">Estimates for planning only, not financial advice. Interest is calculated monthly; your lender\'s figures may differ slightly.</p>'


def debt():
    rows = "".join(
        f'<div class="debtrow"><input placeholder="Debt name" value="{n}"><input type="number" inputmode="decimal" placeholder="Balance" value="{b}">'
        f'<input type="number" inputmode="decimal" placeholder="APR %" value="{a}"><input type="number" inputmode="decimal" placeholder="Min payment" value="{m}"></div>'
        for n, b, a, m in [("Credit card", 3200, 19.99, 96), ("Car loan", 8500, 7.5, 260), ("Personal loan", 2100, 12.9, 90), ("", "", "", ""), ("", "", "", "")])
    body = f"""{CSS}<p class="crumb"><a href="../../">Home</a> › Money tools</p>
<h1>Debt Payoff Calculator: Snowball vs Avalanche</h1>
<p class="lead">Enter your debts and any extra you can pay each month. See your debt-free date, total interest, and which method gets you there faster.</p>
<div class="calc"><div class="debtrow small"><span>Debt</span><span>Balance</span><span>APR %</span><span>Min / month</span></div>
<div id="debts">{rows}</div>
<label for="extra">Extra payment each month</label><input id="extra" type="number" inputmode="decimal" value="150">
<div class="res" id="out"></div></div>
{DISCLAIMER}
{cta('debt', 'The Debt Payoff Planner spreadsheet does all of this for up to 8 debts, with a payoff date for every debt, a month-by-month payment plan and a chart of your debt going down. Track it as you pay.')}
<h2>Snowball or avalanche: which is better?</h2>
<p><b>Snowball</b> pays the smallest balance first. You clear whole debts sooner, which keeps many people motivated. <b>Avalanche</b> pays the highest interest rate first, which always costs the same or less in interest. In both, you keep paying every minimum, and when a debt is paid off its payment rolls into the next one.</p>
"""
    js = """<script>""" + FMT + """
function sim(ds,extra,method){let b=ds.map(d=>d.bal),order=ds.map((d,i)=>i).sort((x,y)=>method=='s'?(ds[x].bal-ds[y].bal||x-y):(ds[y].apr-ds[x].apr||x-y));
const budget=ds.reduce((s,d)=>s+d.min,0)+extra;let m=0,int=0,paid=ds.map(()=>null);
while(b.some(x=>x>0.005)&&m<600){m++;const due=b.map((x,i)=>x*(1+ds[i].apr/1200));int+=due.reduce((s,x,i)=>s+x-b[i],0);
const mins=due.map((x,i)=>Math.min(ds[i].min,x));let pool=budget-mins.reduce((s,x)=>s+x,0);b=due.map((x,i)=>x-mins[i]);
for(const i of order){const x=Math.min(b[i],Math.max(0,pool));b[i]-=x;pool-=x}b.forEach((x,i)=>{if(paid[i]===null&&x<=0.005)paid[i]=m})}
return{m,int,paid,ok:m<600,first:ds[order[0]].name}}
function when(m){const d=new Date();d.setMonth(d.getMonth()+m);return d.toLocaleDateString(undefined,{month:'long',year:'numeric'})}
function run(){const ds=[...document.querySelectorAll('#debts .debtrow')].map((r,i)=>{const v=r.querySelectorAll('input');return{name:v[0].value||('Debt '+(i+1)),bal:+v[1].value||0,apr:+v[2].value||0,min:+v[3].value||0}}).filter(d=>d.bal>0);
const extra=+document.getElementById('extra').value||0,o=document.getElementById('out');
if(!ds.length){o.innerHTML='<p>Enter at least one debt.</p>';return}
const s=sim(ds,extra,'s'),a=sim(ds,extra,'a');
if(!s.ok){o.innerHTML='<p class="warn">Your payments don\\'t cover the interest, so this would take 50+ years. Try a bigger extra payment.</p>';return}
const best=a.int<s.int-0.5?'Avalanche':'Snowball';
o.innerHTML=`<p>You'll be debt-free in</p><p class="big">${Math.min(s.m,a.m)} months (${when(Math.min(s.m,a.m))})</p>
<table><thead><tr><th>Method</th><th>Debt-free</th><th>Total interest</th><th>Pay first</th></tr></thead><tbody>
<tr><td>Snowball</td><td>${s.m} months</td><td>${f(s.int)}</td><td>${s.first}</td></tr>
<tr><td>Avalanche</td><td>${a.m} months</td><td>${f(a.int)}</td><td>${a.first}</td></tr></tbody></table>
<p><b>${best}</b> ${best=='Avalanche'?'saves you '+f(s.int-a.int)+' in interest.':'costs the same here and clears your first debt sooner.'}</p>`}
document.querySelectorAll('.calc input').forEach(x=>x.addEventListener('input',run));run();
</script>"""
    faq = [("How does the debt snowball method work?", "List your debts from smallest to largest balance. Pay the minimum on all of them and put every extra dollar on the smallest. When it's paid off, roll its payment into the next smallest."),
           ("How does the debt avalanche method work?", "Order your debts by interest rate, highest first. Pay minimums on all and put the extra on the highest-rate debt. It usually saves the most interest."),
           ("How can I get out of debt faster?", "Even a small extra payment each month makes a big difference, because it cuts the interest you pay. Try changing the extra payment above to see how many months it saves.")]
    fb, fld = faq_block(faq)
    return ("Debt Payoff Calculator: Snowball vs Avalanche (Free)",
            "Free debt payoff calculator. Compare snowball vs avalanche, find your debt-free date and total interest in seconds.",
            "debt-payoff-calculator", body + js + fb, [app_ld("Debt Payoff Calculator", "Snowball vs avalanche debt payoff calculator"), fld])


def savings():
    body = f"""{CSS}<p class="crumb"><a href="../../">Home</a> › Money tools</p>
<h1>Savings Goal Calculator: How Much to Save Each Month</h1>
<p class="lead">Enter what you're saving for and when you need it. See exactly how much to put aside each month, week and payday.</p>
<div class="calc"><div class="row">
<div><label for="t">Savings goal</label><input id="t" type="number" inputmode="decimal" value="5000"></div>
<div><label for="h">Already saved</label><input id="h" type="number" inputmode="decimal" value="500"></div>
<div><label for="m">Months to reach it</label><input id="m" type="number" inputmode="numeric" value="12"></div>
<div><label for="r">Interest rate % (optional)</label><input id="r" type="number" inputmode="decimal" value="0"></div></div>
<div class="res" id="out"></div></div>
{cta('savings', 'The Savings Goal Tracker spreadsheet tracks up to 10 goals at once, with progress bars, a deposit log and a "save per month" target that updates as you go.')}
"""
    js = """<script>""" + FMT + """
function run(){const t=+v('t'),h=+v('h'),m=Math.max(1,Math.round(+v('m'))),r=(+v('r')||0)/1200,o=document.getElementById('out');
const need=Math.max(0,t-h*Math.pow(1+r,m));const pm=r>0?need*r/(Math.pow(1+r,m)-1):need/m;
if(t<=h){o.innerHTML='<p class="big">You\\'ve already reached it! 🎉</p>';return}
o.innerHTML=`<p>Save this much each month</p><p class="big">${f(pm)}</p>
<table><tbody><tr><td>Per week</td><td><b>${f(pm*12/52)}</b></td></tr><tr><td>Per fortnight</td><td><b>${f(pm*12/26)}</b></td></tr>
<tr><td>Per day</td><td><b>${f(pm*12/365)}</b></td></tr><tr><td>Still to save</td><td><b>${f(t-h)}</b></td></tr></tbody></table>`}
function v(id){return document.getElementById(id).value}
document.querySelectorAll('.calc input').forEach(x=>x.addEventListener('input',run));run();
</script>"""
    faq = [("How much should I have in an emergency fund?", "A common rule of thumb is 3 to 6 months of essential expenses. Start with a smaller first goal, like one month, so you see progress quickly."),
           ("How do I save money faster?", "Automate it: set up a transfer to a separate savings account on payday, before you can spend it. Even small weekly amounts add up."),
           ("Should I save or pay off debt first?", "Many people build a small emergency fund first, then focus on high-interest debt like credit cards, then save for bigger goals.")]
    fb, fld = faq_block(faq)
    return ("Savings Goal Calculator: How Much to Save Per Month (Free)",
            "Free savings goal calculator. Find out how much to save each month, week or fortnight to reach your goal on time.",
            "savings-goal-calculator", body + js + fb, [app_ld("Savings Goal Calculator", "Monthly savings goal calculator"), fld])


def budget():
    cats = [("Rent / mortgage", 1600), ("Groceries", 600), ("Bills & utilities", 250), ("Transport", 180), ("Insurance", 120),
            ("Debt repayments", 200), ("Eating out & fun", 250), ("Subscriptions", 45), ("Other", 150)]
    inputs = "".join(f'<div><label>{e(n)}</label><input class="exp" type="number" inputmode="decimal" value="{v}"></div>' for n, v in cats)
    body = f"""{CSS}<p class="crumb"><a href="../../">Home</a> › Money tools</p>
<h1>Monthly Budget Calculator (with the 50/30/20 Rule)</h1>
<p class="lead">Type your monthly take-home pay and spending. See what's left over, your savings rate, and how you compare to the 50/30/20 rule.</p>
<div class="calc"><label for="inc">Monthly take-home pay (after tax)</label><input id="inc" type="number" inputmode="decimal" value="5000">
<div class="row">{inputs}</div><div class="res" id="out"></div></div>
{cta('budget', 'The Monthly Budget Planner spreadsheet has 12 monthly budgets, plan vs actual for 20 categories, red warnings when you overspend, and a full-year overview with charts.')}
"""
    js = """<script>""" + FMT + """
function run(){const inc=+document.getElementById('inc').value||0,ex=[...document.querySelectorAll('.exp')].map(x=>+x.value||0),
sp=ex.reduce((a,b)=>a+b,0),left=inc-sp,rate=inc>0?left/inc*100:0,needs=ex[0]+ex[1]+ex[2]+ex[3]+ex[4]+ex[5],wants=ex[6]+ex[7]+ex[8],o=document.getElementById('out');
const pc=x=>inc>0?(x/inc*100).toFixed(0)+'%':'–';
o.innerHTML=`<p>Left over each month</p><p class="big ${left<0?'warn':''}">${f(left)}</p><p>Savings rate: <b>${rate.toFixed(1)}%</b> · Yearly: <b>${f(left*12)}</b></p>
<table><thead><tr><th>50/30/20 rule</th><th>Target</th><th>You</th></tr></thead><tbody>
<tr><td>Needs (housing, food, bills, transport, insurance, debt)</td><td>50% · ${f(inc*.5)}</td><td>${pc(needs)} · ${f(needs)}</td></tr>
<tr><td>Wants (eating out, fun, subscriptions, other)</td><td>30% · ${f(inc*.3)}</td><td>${pc(wants)} · ${f(wants)}</td></tr>
<tr><td>Savings</td><td>20% · ${f(inc*.2)}</td><td>${pc(Math.max(0,left))} · ${f(Math.max(0,left))}</td></tr></tbody></table>`}
document.querySelectorAll('.calc input').forEach(x=>x.addEventListener('input',run));run();
</script>"""
    faq = [("What is the 50/30/20 budget rule?", "Spend about 50% of your take-home pay on needs, 30% on wants, and save or pay off debt with the other 20%. It's a starting point; adjust it to your situation."),
           ("What is a good savings rate?", "Saving 10–20% of your take-home pay is a common goal. Any positive number is a good start, and raising it slowly works well."),
           ("How do I start a budget?", "Write down your monthly take-home pay, list every regular expense, then track what you actually spend for a month and compare.")]
    fb, fld = faq_block(faq)
    return ("Monthly Budget Calculator with 50/30/20 Rule (Free)",
            "Free monthly budget calculator. See what's left over, your savings rate and how you compare to the 50/30/20 rule.",
            "budget-calculator", body + js + fb, [app_ld("Monthly Budget Calculator", "Budget calculator with 50/30/20 rule"), fld])


PAGES = [debt, savings, budget]


def index_body():
    lis = "".join(f"<li><a href='{slug}/'><b>{e(title.split(':')[0].split(' (')[0])}</b></a><span>{e(desc[:90])}…</span></li>"
                  for title, desc, slug, _, _ in (p() for p in PAGES))
    return f"""{CSS}<p class="crumb"><a href="../">Home</a> › Money tools</p><h1>Free money calculators</h1>
<p class="lead">Quick, private calculators that run in your browser. Nothing you type is saved or sent anywhere.</p><ul class="grid">{lis}</ul>
<aside class="cta"><h2>Want spreadsheets you can keep?</h2><p>Get all three as templates you can update every month: budget planner, savings goal tracker and debt payoff planner.</p>
<a class="btn" href="{e(T['bundle']['url'])}" rel="noopener" target="_blank">Get all 3 ({e(T['bundle']['price'])})</a>
<p class="small">Or buy one: <a href="{e(T['budget']['url'])}" rel="noopener" target="_blank">Budget</a> · <a href="{e(T['savings']['url'])}" rel="noopener" target="_blank">Savings</a> · <a href="{e(T['debt']['url'])}" rel="noopener" target="_blank">Debt</a></p></aside>"""

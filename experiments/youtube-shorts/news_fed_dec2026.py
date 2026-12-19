"""Money news Short: the Fed's 9 Dec 2026 rate hike and what it costs a card holder.
Facts (agreed across Fed release, Bloomberg, Al Jazeera, U.S. Bank): +0.25 pt to 4.00-4.25%, unanimous,
second hike of 2026 (after September), median projection shows two more 0.25 pt hikes in 2027.
Math: variable card APRs move with the Fed rate, so +0.25 pt = $2.50 a year per $1,000 carried."""
import make_shorts as ms
from make_shorts import lines, bar, center, font, money, ease, BIG, B, M, S, XS, WHITE, GREY, RED, GREEN, GOLD

hike = 0.25
per_1000 = 1000 * hike / 100                      # $2.50 a year per hike
since_sept = 2 * hike + 2 * hike                  # Sept + Dec 2026, plus two expected in 2027 = 1.0 pt
on_5000 = 5000 * since_sept / 100                 # $50 a year

def hook(d, t, f):
    lines(d, 560, [("The Fed just", M, WHITE, 14), ("raised rates", B, RED, 14), ("again.", M, WHITE, 70),
                   ("Here's what it", S, GREY, 14), ("costs YOU.", M, GOLD, 0)])
def fact(d, t, f):
    e = ease(f / 0.5)
    lines(d, 470, [("December 9, 2026", S, GREY, 40), (f"+{hike * e:.2f}%", BIG, RED, 30),
                   ("New rate: 4.00% to 4.25%", M, WHITE, 40), ("2nd hike this year", S, GREY, 0)])
def cards(d, t, f):
    e = ease(f / 0.5)
    lines(d, 470, [("Most credit cards", M, WHITE, 14), ("follow it automatically.", M, WHITE, 60),
                   (f"+${per_1000 * e:.2f}", BIG, RED, 20), ("a year for every $1,000", S, WHITE, 14),
                   ("you carry, per hike", S, GREY, 0)])
def outlook(d, t, f):
    e = ease(f / 0.5)
    lines(d, 470, [("2 more hikes", M, GOLD, 14), ("expected in 2027", M, WHITE, 60),
                   ("$5,000 card balance:", S, GREY, 20), (f"+{money(on_5000 * e)}", BIG, RED, 20),
                   ("a year vs. last summer", S, WHITE, 0)])
    bar(d, 1130, e, RED, "2 hikes done + 2 expected = 1%")
def savings(d, t, f):
    lines(d, 520, [("The good news?", M, GREEN, 50), ("Savings accounts", M, WHITE, 14), ("usually pay more too.", M, WHITE, 60),
                   ("Still earning almost 0%?", S, GREY, 14), ("Time to shop around.", S, GOLD, 0)])
def end(d, t, f):
    lines(d, 560, [("1. Pay down card debt first", S, WHITE, 24), ("2. Get a real savings rate", S, WHITE, 24),
                   ("3. Don't add new card debt", S, WHITE, 80), ("Money news in 30 seconds.", M, GOLD, 20),
                   ("So... what does the hike cost you?", XS, GREY, 0)])

if __name__ == "__main__":
    note = "Sources: Federal Reserve, Bloomberg, Al Jazeera\n(Dec 9, 2026). Not financial advice."
    ms.render("04-news-fed-rate-hike", "MONEY NEWS", [
        (3, hook, "The Fed just raised interest rates again. Here's what it costs you."),
        (4, fact, "On December ninth, the Fed raised rates a quarter point. Second hike this year."),
        (4, cards, "Most credit cards follow it. Every thousand dollars you owe costs two fifty more a year, per hike."),
        (4, outlook, "Two more hikes are expected next year. On a five thousand dollar balance, that's fifty dollars a year more than last summer."),
        (4, savings, "The good news? Savings accounts usually pay more. If yours pays almost nothing, shop around."),
        (4, end, "Pay down card debt first. Follow for money news in thirty seconds. So, what does the hike cost you?")], note)
    print("check:", per_1000, since_sept, on_5000)

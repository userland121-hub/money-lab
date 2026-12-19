"""Two sample formats: a true-story Short and a facts Short.
Story facts (Ronald Read) agree across NBC, CNBC, Boston Globe, Time, Wikipedia: Brattleboro VT, ~25 yrs gas
station, ~17 yrs J.C. Penney janitor, died June 2014 aged 92, estate nearly $8M mostly stocks,
$4.8M to Brattleboro Memorial Hospital and $1.2M to Brooks Memorial Library (largest gifts each had received),
friends' only clue was that he read the Wall Street Journal.
Facts are computed below."""
import math
import make_shorts as ms
from make_shorts import lines, bar, center, font, money, ease, BIG, B, M, S, XS, WHITE, GREY, RED, GREEN, GOLD

SEPIA, CREAM = (214, 170, 110), (240, 228, 205)

# ---------- story ----------
def st_hook(d, t, f):
    lines(d, 520, [("He pumped gas.", M, CREAM, 14), ("He cleaned floors.", M, CREAM, 70),
                   ("When he died, his town", S, GREY, 14), ("found out he had", S, GREY, 40), ("$8,000,000", B, GOLD, 0)])
def st_who(d, t, f):
    e = ease(f / 0.5)
    lines(d, 480, [("Ronald Read", B, CREAM, 14), ("Brattleboro, Vermont", S, GREY, 80),
                   (f"{round(25 * e)} years", M, SEPIA, 10), ("gas station attendant", S, WHITE, 50),
                   (f"{round(17 * e)} years", M, SEPIA, 10), ("janitor at J.C. Penney", S, WHITE, 0)])
def st_clue(d, t, f):
    lines(d, 560, [("He lived simply.", M, CREAM, 80), ("His friends' only clue:", S, GREY, 20),
                   ("he read the", M, WHITE, 10), ("Wall Street Journal.", M, GOLD, 0)])
def st_secret(d, t, f):
    lines(d, 560, [("His secret?", M, GREY, 50), ("Buy shares in", M, CREAM, 10), ("solid companies.", M, CREAM, 50),
                   ("Then hold them", B, GOLD, 10), ("for decades.", B, GOLD, 0)])
def st_reveal(d, t, f):
    e = ease(f / 0.55)
    lines(d, 540, [("2014. Age 92.", M, GREY, 40), ("His estate:", M, CREAM, 30), (money(8_000_000 * e), B, GOLD, 30),
                   ("(almost)", S, GREY, 0)])
def st_gift(d, t, f):
    e = ease(f / 0.55)
    lines(d, 500, [("He left", M, GREY, 40), (f"${4.8 * e:.1f} million", B, GREEN, 10), ("to the local hospital", S, WHITE, 50),
                   (f"${1.2 * e:.1f} million", B, GREEN, 10), ("to the library", S, WHITE, 60),
                   ("The biggest gifts either", S, GREY, 10), ("had ever received.", S, GREY, 0)])
def st_end(d, t, f):
    lines(d, 600, [("No big salary.", M, CREAM, 20), ("Just time and patience.", M, GOLD, 80),
                   ("Would you have guessed?", S, GREY, 0)])

# ---------- facts ----------
fold_km = 0.1e-3 * 2 ** 42 / 1000            # 0.1 mm sheet, 42 folds -> 439,805 km
moon_km = 384_400
bday = 1 - math.prod((365 - i) / 365 for i in range(23))   # 50.7%
def num(d, k): center(d, 400, f"#{k}", font("Black", 90), GOLD)
def f_hook(d, t, f):
    lines(d, 560, [("4 facts that", B, WHITE, 10), ("sound fake", B, RED, 60), ("...but they're just math.", M, GREY, 60),
                   ("#4 is the craziest.", S, GOLD, 0)])
def f_paper(d, t, f):
    num(d, 1); e = ease(f / 0.6)
    lines(d, 520, [("Fold paper 42 times", M, WHITE, 50), (f"{fold_km * e:,.0f} km", BIG, GOLD, 30),
                   (f"The Moon: {moon_km:,} km away", S, GREY, 0)])
    bar(d, 1010, min(1, e * fold_km / moon_km), GOLD, "you'd pass the Moon")
def f_seconds(d, t, f):
    num(d, 2); e = ease(f / 0.6)
    lines(d, 520, [("1 million seconds", M, WHITE, 10), ("= 11.5 days", B, GREEN, 70), ("1 billion seconds", M, WHITE, 10),
                   (f"= {31.7 * e:.1f} years", B, RED, 0)])
def f_bday(d, t, f):
    num(d, 2 + 1); e = ease(f / 0.6)
    lines(d, 520, [("23 people in a room", M, WHITE, 40), ("Chance 2 share a birthday:", S, GREY, 20),
                   (f"{bday * 100 * e:.1f}%", BIG, GOLD, 0)])
    bar(d, 1010, e * bday, GOLD, "more likely than not")
def f_cards(d, t, f):
    num(d, 4)
    lines(d, 500, [("Shuffle a deck of cards.", M, WHITE, 20), ("That exact order has", S, GREY, 10),
                   ("probably never existed", S, GREY, 60), ("Ways to order 52 cards:", S, WHITE, 20),
                   ("8 × 10⁶⁷", B, RED, 30), ("More than atoms on Earth.", S, GOLD, 0)])
def f_end(d, t, f):
    lines(d, 620, [("Which one", B, WHITE, 10), ("broke your brain?", B, GOLD, 70), ("Follow for more.", S, GREY, 0)])

if __name__ == "__main__":
    ms.render("05-story-janitor-millionaire", "TRUE STORY", [
        (3.5, st_hook, "He pumped gas. He cleaned floors. And when he died, his town found out he had eight million dollars."),
        (4, st_who, "Ronald Read lived in Brattleboro, Vermont. He worked at a gas station for about twenty-five years, then as a janitor at J.C. Penney for seventeen more."),
        (4, st_clue, "He lived simply. His friends' only clue? He read the Wall Street Journal."),
        (4, st_secret, "For decades, he quietly bought shares in solid companies, and held on."),
        (4, st_reveal, "He died in twenty fourteen, at ninety-two. His estate was worth almost eight million dollars."),
        (5, st_gift, "He left four point eight million to the local hospital, and one point two million to the library. The biggest gifts either had ever received."),
        (3.5, st_end, "No big salary. Just time, and patience. Would you have guessed?")],
        "Sources: NBC News, CNBC, Boston Globe (2015)")
    ms.render("06-facts-sound-fake", "FACTS", [
        (3.5, f_hook, "Four facts that sound fake, but they're just math. Number four is the craziest."),
        (4.5, f_paper, "If you could fold a piece of paper forty-two times, it would reach past the Moon."),
        (4, f_seconds, "A million seconds is eleven and a half days. A billion seconds? Almost thirty-two years."),
        (4, f_bday, "Put twenty-three people in a room, and it's more likely than not that two share a birthday."),
        (5, f_cards, "Shuffle a deck of cards. That exact order has probably never existed, because there are more ways to order fifty-two cards than atoms on Earth."),
        (3, f_end, "Which one broke your brain? Follow for more.")],
        "Paper 0.1 mm thick. Moon: average distance.")
    print("check:", round(fold_km), f"{bday:.4f}", f"{math.factorial(52):.2e}")

"""#22 4 MATH FACTS (format of #15, strongest first). Recomputed:
Powerball C(69,5)*26 = 292,201,338; /52 per year = 5,619,257 years; 8.2e9/1e6 = 8,200 people;
evens <-> whole numbers via n <-> 2n; $100*1.1^50 = $11,739.09 vs simple 100 + 100*0.1*50 = $600."""
import math, random
from PIL import ImageDraw
from ff import *

def f1(im, t, f):
    badge(im, t, 1); d = ImageDraw.Draw(im)
    for k, n in enumerate([7, 19, 33, 48, 61]):                              # lottery balls pop in
        s = out_back((t - 0.2 - k * 0.15) / 0.3)
        if s > 0:
            x = 170 + k * 150; disc(d, x, 620, 62 * s, (245, 245, 250)); paste_center(im, text_layer(str(n), font("Black", 54), (30, 30, 40)), x, 620, s)
    s = out_back((t - 1.0) / 0.3)
    if s > 0: disc(d, 920, 620, 62 * s, RED); paste_center(im, text_layer("12", font("Black", 54), WHITE), 920, 620, s)
    pop(im, t, 1.4, 790, "1 in 292,201,338", font("Black", 92), WHITE)
    counter(im, t, 2.6, 2.4, 960, 0, 5.6, lambda v: f"{v:.1f} MILLION years", 82, GOLD)
    pop(im, t, 4.8, 1080, "1 ticket a week", font("Bold", 60), GREY)
    pop(im, t, 0.0, 480, "POWERBALL JACKPOT", font("Black", 84), WHITE)

random.seed(4); CROWD = [(random.uniform(120, 960), random.uniform(560, 960)) for _ in range(260)]
def f2(im, t, f):
    badge(im, t, 2); d = ImageDraw.Draw(im)
    lit = int(clamp((t - 2.2) / 1.2) * 9)
    for i, (x, y) in enumerate(CROWD):
        g = i % 29 == 0 and i // 29 < lit
        disc(d, x, y, 12 if g else 8, GOLD if g else (120, 130, 160))
    pop(im, t, 0.2, 480, "1 IN A MILLION?", font("Black", 92), WHITE)
    counter(im, t, 2.2, 1.6, 1060, 0, 8200, lambda v: f"{v:,.0f} people", 100, GOLD)
    pop(im, t, 3.8, 1170, "out of 8.2 billion", font("Bold", 58), GREY)

def f3(im, t, f):
    badge(im, t, 3); d = ImageDraw.Draw(im)
    for k in range(6):
        y = 580 + k * 90; s = clamp((t - 0.4 - k * 0.45) / 0.3)
        if s <= 0: continue
        paste_center(im, text_layer(str(k + 1), font("Black", 70), WHITE), 330, y, 1.0, s)
        paste_center(im, text_layer(str(2 * (k + 1)), font("Black", 70), GOLD), 750, y, 1.0, s)
        d.line([(400, y), (400 + 280 * s, y)], fill=GREY + (255,), width=6)
    pop(im, t, 0.0, 480, "EVENS = ALL NUMBERS", font("Black", 82), WHITE)
    pop(im, t, 3.6, 1160, "nothing left over", font("Black", 72), GOLD)

def f4(im, t, f):
    badge(im, t, 4); d = ImageDraw.Draw(im)
    p = clamp((t - 0.6) / 3.8); x0, y0, wv, hv = 160, 1080, 760, 480
    pts_c = [(x0 + wv * q / 50, y0 - hv * (100 * 1.1 ** q - 100) / 11639) for q in range(0, int(50 * p) + 1)]
    pts_s = [(x0 + wv * q / 50, y0 - hv * (10 * q) / 11639 * 1.0) for q in range(0, int(50 * p) + 1)]
    d.line([(x0, y0), (x0 + wv, y0)], fill=GREY + (255,), width=4)
    if len(pts_s) > 1: d.line(pts_s, fill=GREY + (255,), width=8)
    if len(pts_c) > 1: d.line(pts_c, fill=GOLD + (255,), width=12)
    counter(im, t, 0.6, 3.8, 600, 100, 11739, lambda v: f"${v:,.0f}", 120, GOLD, ease=lambda x: (1.1 ** (50 * clamp(x)) - 1) / (1.1 ** 50 - 1))
    pop(im, t, 4.8, 1160, "no compounding: $600", font("Black", 66), GREY)
    pop(im, t, 0.0, 490, "$100 · 10% · 50 YEARS", font("Bold", 56), WHITE)

if __name__ == "__main__":
    render("22-math-e", [
        (3, hook("MATH", "#1 will break your brain"), "Four math facts that sound fake. Number one will break your brain."),
        (7, f1, "Buy one Powerball ticket every week. You'd expect to win the jackpot about once every five point six million years."),
        (6.5, f2, "A one in a million chance? On Earth, that happens to over eight thousand people."),
        (6.5, f3, "There are exactly as many even numbers as whole numbers. Pair every number with its double. Nothing is left over."),
        (7.5, f4, "And a hundred dollars at ten percent a year becomes over eleven thousand dollars in fifty years. Without compounding, just six hundred.")],
        "MATH FACTS", "Every number recalculated. Assumptions in the description.")

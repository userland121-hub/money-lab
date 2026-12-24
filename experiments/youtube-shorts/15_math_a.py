"""#15 4 MATH FACTS THAT SOUND FAKE (brief format). All numbers recomputed in Python:
111111111**2 = 12345678987654321; 10! = 3,628,800 s = 6*7*86400; 1e12 s / 31,557,600 = 31,688 yr;
1 cent doubled daily: day n = 2**(n-1) cents -> day 10 $5.12, day 20 $5,242.88, day 30 $5,368,709.12."""
import math
from PIL import ImageDraw
from ff import *

def f1(im, t, f):
    badge(im, t, 1)
    pop(im, t, 0.2, 560, "111,111,111", font("Black", 110), WHITE)
    pop(im, t, 1.2, 690, "× 111,111,111", font("Black", 100), WHITE)
    reveal(im, t, 2.4, 0.09, 880, "12345678987654321", 84, GOLD)
    pop(im, t, 4.6, 1040, "up to 9... and back down", font("Bold", 60), GREY)

def f2(im, t, f):
    badge(im, t, 2)
    pop(im, t, 0.2, 560, "10! seconds", font("Black", 120), WHITE)
    pop(im, t, 1.2, 690, "10×9×8×7×6×5×4×3×2×1", font("Bold", 58), GREY)
    counter(im, t, 2.0, 1.4, 840, 0, 3628800, lambda v: f"{v:,.0f} s", 96, WHITE)
    pop(im, t, 3.8, 1010, "= EXACTLY 6 WEEKS", font("Black", 86), GOLD)

def f3(im, t, f):
    badge(im, t, 3)
    pop(im, t, 0.2, 560, "1,000,000,000,000 s", font("Black", 88), WHITE)
    counter(im, t, 1.3, 2.2, 760, 0, 31700, lambda v: f"≈ {v:,.0f} years", 104, GOLD)
    pop(im, t, 4.0, 950, "long before farming", font("Bold", 64), GREY)

def f4(im, t, f):
    badge(im, t, 4)
    d = ImageDraw.Draw(im)
    days = [(0.3, 1, "$0.01"), (2.3, 10, "$5.12"), (4.3, 20, "$5,242.88"), (6.3, 30, "$5,368,709.12")]
    for k, (s, day, amt) in enumerate(days):
        if t < s: continue
        hgt = [20, 60, 180, 420][k] * out_back(min(1, (t - s) / 0.4))     # growing bars
        x = 200 + k * 230
        d.rounded_rectangle([x - 70, 1180 - hgt, x + 70, 1180], 14, fill=(GOLD if k == 3 else BLUE) + (255,))
        paste_center(im, text_layer(f"day {day}", font("Bold", 44), GREY), x, 1225)
    cur = [a for s, _, a in days if t >= s]
    if cur: paste_center(im, text_layer(cur[-1], font("Black", 110 if len(cur[-1]) < 12 else 92), GOLD if len(cur) == 4 else WHITE), W / 2, 620)
    pop(im, t, 0.0, 490, "1 cent, doubled daily", font("Bold", 56), GREY)

if __name__ == "__main__":
    render("15-math-a", [
        (3, hook("MATH"), "Four math facts that sound fake. Number four is the craziest."),
        (6.5, f1, "Multiply nine ones by nine ones. You get one to nine, and back down again."),
        (6.5, f2, "Ten factorial seconds. Ten times nine times eight, all the way to one. That's exactly six weeks."),
        (6.5, f3, "One trillion seconds is about thirty one thousand seven hundred years. Long before farming."),
        (9, f4, "Take one cent. Double it every day. Day ten, five dollars. Day twenty, five thousand. Day thirty? Five point three million dollars.")],
        "MATH FACTS", "Every number recalculated. Assumption: day 1 = 1 cent.")

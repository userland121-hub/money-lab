"""#21 4 MATH FACTS (format of #15, strongest fact first, hook "#1 will break your brain"). Recomputed:
pizza pi*9^2 = 254.5 vs 2*pi*6^2 = 226.2 sq in; 12345679*9 = 111111111, *81 = 999999999;
light 299,792 km/s / 40,075 km = 7.48 laps/s; Rubik's cube 8!*3^7*12!*2^11/2 = 43,252,003,274,489,856,000."""
import math, random
from PIL import ImageDraw
from ff import *

def pizza(d, x, y, r):
    disc(d, x, y, r, (230, 170, 80)); disc(d, x, y, r * 0.86, (245, 205, 110))
    random.seed(int(r))
    for _ in range(int(r / 14)):
        a = random.uniform(0, 6.28); rr = random.uniform(0, r * 0.7); disc(d, x + math.cos(a) * rr, y + math.sin(a) * rr, r * 0.09, (200, 60, 50))

def f1(im, t, f):
    badge(im, t, 1); d = ImageDraw.Draw(im)
    s1 = out_back((t - 0.2) / 0.4); s2 = out_back((t - 1.0) / 0.4)
    if s1 > 0: pizza(d, 290, 760, 165 * s1)
    if s2 > 0: pizza(d, 760, 680, 105 * s2); pizza(d, 760, 910, 105 * s2)
    pop(im, t, 0.4, 990, "18 inch", font("Black", 60), WHITE, x=290)
    pop(im, t, 1.2, 1060, "2 × 12 inch", font("Black", 56), WHITE, x=760)
    pop(im, t, 2.4, 1150, "254  vs  226 sq in", font("Black", 80), GOLD)
    pop(im, t, 0.0, 500, "1 PIZZA > 2 PIZZAS", font("Black", 84), WHITE)

def f2(im, t, f):
    badge(im, t, 2)
    pop(im, t, 0.2, 540, "12,345,679", font("Black", 120), WHITE)
    pop(im, t, 0.9, 650, "(no 8)", font("Bold", 56), GREY)
    pop(im, t, 1.8, 760, "× 9 =", font("Black", 90), WHITE)
    reveal(im, t, 2.4, 0.08, 890, "111,111,111", 120, GOLD)
    pop(im, t, 4.4, 1040, "× 81 = 999,999,999", font("Black", 66), GREY)

def f3(im, t, f):
    badge(im, t, 3); d = ImageDraw.Draw(im); cx, cy, R = W / 2, 830, 180
    disc(d, cx, cy, R, (60, 130, 220)); disc(d, cx - 60, cy - 40, 90, (80, 180, 100)); disc(d, cx + 80, cy + 70, 60, (80, 180, 100))
    laps = 7.5 * clamp((t - 0.8) / 2.6); a = laps * 2 * math.pi - math.pi / 2
    for k in range(14):                                                    # glowing light trail
        b = a - k * 0.12
        if laps > 0: disc(d, cx + math.cos(b) * (R + 40), cy + math.sin(b) * (R + 40), 16 - k, (255, 240, 150), 255 - k * 17)
    paste_center(im, text_layer(f"{laps:.1f} laps", font("Black", 100), GOLD), W / 2, 1110)
    pop(im, t, 3.6, 1210, "in ONE second", font("Black", 70), WHITE)
    pop(im, t, 0.0, 500, "SPEED OF LIGHT", font("Black", 90), WHITE)

COLS = [(255, 255, 255), (240, 60, 60), (60, 120, 240), (255, 206, 64), (60, 190, 90), (255, 140, 40)]
def f4(im, t, f):
    badge(im, t, 4); d = ImageDraw.Draw(im); s, x0, y0 = 120, W / 2 - 180, 560
    random.seed(int(t * 4))                                                # cube scrambles 4 times a second
    for r in range(3):
        for c in range(3):
            d.rounded_rectangle([x0 + c * s, y0 + r * s, x0 + c * s + s - 10, y0 + r * s + s - 10], 14, fill=random.choice(COLS) + (255,))
    counter(im, t, 0.8, 4.2, 1010, 1, 43252003274489856000, lambda v: f"{min(int(v), 43252003274489856000):,}", 52, GOLD, ease=lambda x: clamp(x) ** 8)
    pop(im, t, 4.6, 1110, "43 QUINTILLION", font("Black", 96), GOLD)
    pop(im, t, 5.6, 1210, "only 1 is solved", font("Bold", 60), GREY)
    pop(im, t, 0.0, 480, "RUBIK'S CUBE", font("Black", 80), WHITE)

if __name__ == "__main__":
    render("21-math-d", [
        (3, hook("MATH", "#1 will break your brain"), "Four math facts that sound fake. Number one will break your brain."),
        (7.5, f1, "One eighteen inch pizza has more pizza than two twelve inch pizzas. Area grows with the square."),
        (7, f2, "Take one two three four five six seven nine. Skip the eight. Times nine? All ones."),
        (7, f3, "Light is so fast, it could go around the Earth seven and a half times. In one second."),
        (8, f4, "And a Rubik's cube can be mixed up forty three quintillion different ways. Only one is solved.")],
        "MATH FACTS", "Every number recalculated. Assumptions in the description.")

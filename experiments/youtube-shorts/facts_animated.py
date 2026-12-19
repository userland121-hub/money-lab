"""Animated version of '4 facts that sound fake'. All numbers computed here."""
import math
from PIL import Image, ImageDraw, ImageFont
import motion as mo
from motion import pop, paste_center, text_layer, clamp, out_back, out_cubic, W
from make_shorts import font

WHITE, GREY, GOLD, RED, GREEN, BLUE = (255, 255, 255), (185, 190, 210), (255, 206, 64), (255, 90, 95), (60, 220, 140), (90, 170, 255)
T1, T2, T3 = font("Black", 110), font("Black", 78), font("Bold", 52)
NUM = font("Black", 96)
SUIT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 60)
SMALL = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)

def badge(im, t, k): pop(im, t, 0.0, 400, f"#{k}", NUM, GOLD)

# --- hook ---
def hook(im, t, f):
    pop(im, t, 0.0, 600, "4 FACTS", T1, WHITE); pop(im, t, 0.35, 730, "THAT SOUND", T2, WHITE)
    pop(im, t, 0.7, 850, "FAKE", font("Black", 170), RED); pop(im, t, 2.0, 1050, "#4 is the craziest", T3, GOLD)

# --- 1: paper folds to the Moon ---
LO, HI = -4.0, 8.75                      # log10 metres: 0.1 mm .. a bit past the Moon
Y0, Y1, GX = 1240, 560, 300
def gy(metres): return Y0 - (math.log10(metres) - LO) / (HI - LO) * (Y0 - Y1)
def fmt(m):
    if m < 0.01: return f"{m * 1000:.1f} mm"
    if m < 1: return f"{m * 100:.1f} cm"
    if m < 1000: return f"{m:,.0f} m"
    return f"{m / 1000:,.0f} km"
MILES = [(1.7, "a person", 0), (8849, "Mt Everest", 22), (100_000, "space", -22), (384_400_000, "the MOON", 0)]
def paper(im, t, f):
    badge(im, t, 1)
    n = round(42 * clamp(f / 0.75) ** 1.6); m = 0.1e-3 * 2 ** n
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([GX - 22, Y1 - 10, GX + 22, Y0 + 10], 22, fill=(255, 255, 255, 40))
    top = max(Y1, gy(m)); d.rounded_rectangle([GX - 22, top, GX + 22, Y0 + 10], 22, fill=GOLD + (255,))
    for h, label, dy in MILES:
        y = gy(h); hit = m >= h
        d.line([GX + 40, y, GX + 90, y], fill=(GOLD if hit else GREY) + (255,), width=5)
        L = text_layer(label, font("Bold", 42), GOLD if hit else GREY); im.alpha_composite(L, (GX + 105, int(y + dy - L.height / 2)))
    if m >= 384_400_000:
        d.ellipse([GX + 330, Y1 - 60, GX + 420, Y1 + 30], fill=(225, 225, 235, 255))
    paste_center(im, text_layer(f"fold {n}", font("Black", 64), WHITE), 760, 1000)
    paste_center(im, text_layer(fmt(m), font("Black", 64), GOLD), 760, 1090)

# --- 2: seconds clock ---
def seconds(im, t, f):
    badge(im, t, 2); d = ImageDraw.Draw(im); cx, cy, r = W / 2, 720, 170
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=WHITE + (255,), width=10)
    for k in range(12):
        a = k / 12 * 2 * math.pi; d.line([cx + math.sin(a) * (r - 30), cy - math.cos(a) * (r - 30), cx + math.sin(a) * (r - 12), cy - math.cos(a) * (r - 12)], fill=WHITE + (255,), width=6)
    a = (t ** 2) * 3.0
    d.line([cx, cy, cx + math.sin(a) * (r - 40), cy - math.cos(a) * (r - 40)], fill=GOLD + (255,), width=12)
    d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=GOLD + (255,))
    pop(im, t, 0.3, 990, "1 million sec = 11.6 days", T3, GREEN)
    pop(im, t, 2.2, 1090, "1 billion sec = 31.7 YEARS", font("Black", 58), RED)

# --- 3: birthdays ---
BDAY = 1 - math.prod((365 - i) / 365 for i in range(23))
def person(d, x, y, c):
    d.ellipse([x - 22, y - 62, x + 22, y - 18], fill=c + (255,)); d.rounded_rectangle([x - 34, y - 10, x + 34, y + 50], 26, fill=c + (255,))
def bday(im, t, f):
    badge(im, t, 3); d = ImageDraw.Draw(im)
    pos = [(150 + (i % 6) * 156, 600 + (i // 6) * 150) for i in range(23)]
    shown = int(23 * clamp(t / 1.6)); match = t > 2.0; pair = (4, 17)
    for i, (x, y) in enumerate(pos[:shown]):
        person(d, x, y, GOLD if match and i in pair else (200, 205, 225))
    if match:
        (x1, y1), (x2, y2) = pos[pair[0]], pos[pair[1]]
        d.line([x1, y1 - 40, x2, y2 - 40], fill=GOLD + (255,), width=6)
        pop(im, t, 2.0, 1175, "same birthday!", T3, GOLD)
    pop(im, t, 2.6, 1265, f"{BDAY * 100:.1f}% chance", font("Black", 66), WHITE)

# --- 4: cards ---
SUITS = [("♠", (20, 20, 30)), ("♥", (220, 40, 50)), ("♦", (220, 40, 50)), ("♣", (20, 20, 30))]
def card(sym, col):
    c = Image.new("RGBA", (150, 215)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, 149, 214], 16, fill=(250, 250, 250, 255), outline=(60, 60, 70, 255), width=3)
    w = d.textlength(sym, font=SUIT); d.text(((150 - w) / 2, 70), sym, font=SUIT, fill=col)
    d.text((12, 6), sym, font=SMALL, fill=col)
    return c
CARDS = [card(*SUITS[i % 4]) for i in range(13)]
def cards(im, t, f):
    badge(im, t, 4); spread = out_cubic(t / 1.5)
    for i, c in enumerate(CARDS):
        ang = (i - 6) * 9 * spread
        x = W / 2 + math.sin(math.radians(ang)) * 330 * spread; y = 900 - math.cos(math.radians(ang)) * 330 * spread + 330 * spread
        paste_center(im, c, x, y - 120, 1.0, 1.0, -ang)
    pop(im, t, 2.0, 1080, "8 × 10⁶⁷ orders", font("Black", 80), RED)
    pop(im, t, 2.6, 1180, "more than atoms on Earth", T3, GOLD)

def end(im, t, f):
    pop(im, t, 0.0, 700, "WHICH ONE", T2, WHITE); pop(im, t, 0.3, 820, "BROKE YOUR", T2, WHITE)
    pop(im, t, 0.6, 950, "BRAIN?", font("Black", 150), GOLD)

import sys
HOST = "--host" in sys.argv
if HOST:
    import os, make_shorts as ms
    ms.VOICE = os.environ.get("VOICE", "am_michael")  # Max has a male voice

if __name__ == "__main__":
    mo.render("08-facts-host" if HOST else "07-facts-animated", [
        (3.5, hook, "Four facts that sound fake, but they're just math. Number four is the craziest."),
        (5.5, paper, "If you could fold a piece of paper forty-two times, it would reach past the Moon."),
        (4.5, seconds, "A million seconds is eleven and a half days. A billion seconds? Almost thirty-two years."),
        (4.5, bday, "Put twenty-three people in a room, and it's more likely than not that two share a birthday."),
        (5.5, cards, "Shuffle a deck of cards. That exact order has probably never existed, because there are more ways to order fifty-two cards than atoms on Earth."),
        (3, end, "Which one broke your brain? Follow for more.")],
        ((16, 18, 42), (70, 24, 90)), "FACTS", "Paper 0.1 mm thick. Moon: average distance.",
        gestures=["wave", "point", "point", "point", "point", "wave"] if HOST else None)
    print("check:", f"{0.1e-3 * 2 ** 42 / 1000:,.0f} km", f"{BDAY:.4f}", "fold27", 0.1e-3 * 2 ** 27, "fold30", 0.1e-3 * 2 ** 30)

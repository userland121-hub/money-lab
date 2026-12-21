"""#11 FUN FACTS: 4 space facts that sound fake (Max hosts, male voice).
Figures from NASA NSSDCA planetary fact sheets, each checked by calculation below:
- Venus sidereal rotation -5832.6 h = 243.0 days (retrograde); orbit 224.7 days  -> one spin takes longer than one orbit
- Saturn mean density 687 kg/m^3 = 0.69 g/cm^3, less than water (1.0)          -> NASA: it would float in a big enough bathtub
- 1 AU = 149,597,870.7 km / c 299,792.458 km/s = 499 s = 8 min 19 s
- Sun volumetric mean radius 695,700 km vs Earth 6,371 km -> (ratio)^3 = 1.30 million Earths by volume"""
import math, os, random
from PIL import Image, ImageDraw
import make_shorts as ms
ms.VOICE = os.environ.get("VOICE", "am_michael")
import motion as mo
from motion import pop, paste_center, text_layer, clamp, out_back, out_cubic, W
from make_shorts import font

WHITE, GREY, GOLD, RED, GREEN, BLUE = (255, 255, 255), (185, 190, 210), (255, 206, 64), (255, 90, 95), (60, 220, 140), (90, 170, 255)
SUN, VENUS, SATURN, EARTH = (255, 190, 60), (230, 200, 140), (225, 195, 130), (70, 140, 255)
T1, T2, T3 = font("Black", 104), font("Black", 76), font("Bold", 50)
NUM = font("Black", 96)

VENUS_SPIN, VENUS_ORBIT = 5832.6 / 24, 224.701
LIGHT_S = 149_597_870.7 / 299_792.458
EARTHS = (695_700 / 6_371.0) ** 3
SATURN_RHO = 687 / 1000

def badge(im, t, k): pop(im, t, 0.0, 400, f"#{k}", NUM, GOLD)
def disc(d, x, y, r, c, a=255): d.ellipse([x - r, y - r, x + r, y + r], fill=c + (a,))

def hook(im, t, f):
    d = ImageDraw.Draw(im); disc(d, W / 2, 1030, 120 * out_back(t / 0.5), SUN)
    pop(im, t, 0.0, 520, "4 SPACE FACTS", font("Black", 96), WHITE); pop(im, t, 0.35, 640, "THAT SOUND", T2, WHITE)
    pop(im, t, 0.7, 770, "FAKE", font("Black", 160), RED)

def venus(im, t, f):
    badge(im, t, 1); d = ImageDraw.Draw(im)
    cx, cy, R = W / 2, 690, 170
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=(255, 255, 255, 70), width=4); disc(d, cx, cy, 45, SUN)
    days = 250 * clamp((t - 0.3) / 2.6)
    a = 2 * math.pi * min(days, VENUS_ORBIT * 1.0) / VENUS_ORBIT - math.pi / 2
    vx, vy = cx + math.cos(a) * R, cy + math.sin(a) * R; disc(d, vx, vy, 34, VENUS)
    s = -2 * math.pi * min(days, VENUS_SPIN) / VENUS_SPIN                          # retrograde spin marker
    d.line([vx, vy, vx + math.cos(s) * 30, vy + math.sin(s) * 30], fill=(120, 80, 40, 255), width=6)
    for row, (label, total, col) in enumerate((("1 orbit", VENUS_ORBIT, GREEN), ("1 spin", VENUS_SPIN, RED))):
        y = 940 + row * 110; v = min(days, total)
        d.rounded_rectangle([170, y, 910, y + 40], 20, fill=(255, 255, 255, 40))
        d.rounded_rectangle([170, y, 170 + 740 * v / 250, y + 40], 20, fill=col + (255,))
        L = text_layer(f"{label}: {v:.0f} days", font("Bold", 44), WHITE); im.alpha_composite(L, (170, y - 62))

def saturn(im, t, f):
    badge(im, t, 2); d = ImageDraw.Draw(im)
    d.rounded_rectangle([200, 760, 880, 1120], 70, fill=(235, 240, 250, 255))                 # bathtub
    d.rounded_rectangle([230, 830, 850, 1090], 50, fill=(70, 150, 230, 255))                   # water
    for k in range(4): d.line([260 + 150 * k + math.sin(t * 3 + k) * 20, 850, 330 + 150 * k + math.sin(t * 3 + k) * 20, 850], fill=(170, 210, 255, 255), width=6)
    drop = out_cubic((t - 0.3) / 0.9); y = 520 + (800 - 520) * drop + math.sin(t * 2.5) * 8 * drop
    d.ellipse([540 - 150, y - 26, 540 + 150, y + 26], outline=(200, 170, 110, 255), width=10)
    disc(d, 540, y, 85, SATURN); d.line([455, y - 18, 625, y - 18], fill=(200, 165, 105, 255), width=8)
    d.arc([540 - 150, y - 26, 540 + 150, y + 26], 180, 360, fill=(200, 170, 110, 255), width=10)
    pop(im, t, 1.4, 1190, f"{SATURN_RHO:.2f} g/cm³ < water (1.0)", T3, GOLD)

def light(im, t, f):
    badge(im, t, 3); d = ImageDraw.Draw(im)
    disc(d, 110, 760, 190, SUN); disc(d, 900, 760, 40, EARTH)
    p = clamp((t - 0.3) / 2.4); x = 300 + (860 - 300) * p
    d.line([300, 760, x, 760], fill=(255, 240, 150, 255), width=14); disc(d, x, 760, 16, (255, 250, 200))
    sec = LIGHT_S * p; m, s = divmod(int(sec), 60)
    paste_center(im, text_layer(f"{m}:{s:02d}", font("Black", 130), WHITE), W / 2, 1000)
    pop(im, t, 2.9, 1150, "you see the Sun 8 min ago", T3, GOLD)

random.seed(3)
DOTS = [(random.random(), random.random()) for _ in range(2600)]
def earths(im, t, f):
    badge(im, t, 4); d = ImageDraw.Draw(im); cx, cy, R = W / 2, 800, 330
    disc(d, cx, cy, R * out_back(t / 0.6), SUN)
    p = clamp((t - 0.8) / 2.2) ** 1.5; n = int(len(DOTS) * p)
    for u, v in DOTS[:n]:
        r = R * 0.95 * math.sqrt(u); a = 2 * math.pi * v
        disc(d, cx + math.cos(a) * r, cy + math.sin(a) * r, 4, EARTH)
    paste_center(im, text_layer(f"{EARTHS * p:,.0f}", font("Black", 96), WHITE, stroke=6), cx, cy)
    pop(im, t, 3.1, 1200, "Earths fit inside the Sun", T3, GOLD)

def hook_earths(im, t, f):
    """Hook: the most striking visual from frame one (no title card)."""
    d = ImageDraw.Draw(im); cx, cy, R = W / 2, 810, 330
    disc(d, cx, cy, R * out_back(t / 0.25), SUN)
    p = clamp(t / 2.2) ** 1.3; n = int(len(DOTS) * p)
    for u, v in DOTS[:n]:
        r = R * 0.95 * math.sqrt(u); a = 2 * math.pi * v
        disc(d, cx + math.cos(a) * r, cy + math.sin(a) * r, 4, EARTH)
    paste_center(im, text_layer(f"{EARTHS * p:,.0f}", font("Black", 100), WHITE, stroke=7), cx, cy)
    pop(im, t, 0.0, 400, "EARTHS INSIDE THE SUN", font("Black", 70), GOLD)

def end(im, t, f):
    pop(im, t, 0.0, 640, "WHICH ONE", T2, WHITE); pop(im, t, 0.3, 760, "BROKE YOUR", T2, WHITE)
    pop(im, t, 0.6, 900, "BRAIN?", font("Black", 150), GOLD); pop(im, t, 1.2, 1060, "new fact every day", T3, GREY)

if __name__ == "__main__":
    mo.render("11-space-facts", [
        (3, hook_earths, "One point three million Earths could fit inside the Sun. And that's not even the weirdest one."),
        (5, venus, "Venus spins so slowly, it goes all the way around the Sun before it turns around once."),
        (4, saturn, "Saturn is less dense than water. In a bathtub big enough, it would float."),
        (4.5, light, "And sunlight takes over eight minutes to reach us. So you always see the Sun as it was in the past."),
        (2.5, end, "Which one broke your brain?")],
        ((8, 10, 30), (40, 20, 70)), "SPACE FACTS", "Figures: NASA planetary fact sheets.",
        gestures=["point", "point", "point", "point", "wave"])
    print("check:", round(VENUS_SPIN, 1), VENUS_ORBIT, divmod(round(LIGHT_S), 60), f"{EARTHS:,.0f}", SATURN_RHO)

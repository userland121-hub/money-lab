"""#20 "Would you survive in space without a suit?" STORY version (~70 s): Max is the character in every scene.
Sources (2+ each): no explosion / skin holds (Space.com, Scientific American, The Star fact-check); breathe out,
holding breath can tear lungs (Scientific American, Space.com); saliva boils at body temperature (Live Science,
IFLScience); silence: sound needs a medium (basic physics); you don't freeze quickly, vacuum insulates (Scientific
American, Space.com, NPR); swelling from ebullism (Space.com, Live Science); blackout ~10-15 s (Space.com, Live
Science); dogs survived up to 90 s, 2+ min often fatal (Aerospaceweb, Today I Found Out citing the same studies)."""
import math, random
from PIL import Image, ImageDraw
import make_shorts as ms
ms.VOICE = "am_michael"
import motion as mo, host
from motion import pop, paste_center, text_layer, clamp, out_back, out_cubic, W, H
from make_shorts import font

WHITE, GREY, GOLD, RED, GREEN = (255, 255, 255), (185, 190, 210), (255, 206, 64), (240, 60, 60), (110, 220, 120)
random.seed(3); STARS = [(random.uniform(0, W), random.uniform(0, H), random.uniform(1, 3.5), random.uniform(0.2, 1)) for _ in range(160)]

def disc(d, x, y, r, c, a=255): d.ellipse([x - r, y - r, x + r, y + r], fill=tuple(c) + (a,))

# ---------- Max as a full-body sprite ----------
def max_sprite(t, gesture="idle", mouth=None, swell=1.0, tint=0.0):
    up = host.draw(t, mo.MOUTH if mouth is None else mouth, gesture)
    im = Image.new("RGBA", (620, 1000)); im.alpha_composite(up, (0, 0)); d = ImageDraw.Draw(im)
    for side in (-1, 1):                                                        # legs + shoes under the hoodie
        lx = 250 + side * 60 + math.sin(t * 2 + side) * 8
        d.rounded_rectangle([lx - 42, 690, lx + 42, 930], 30, fill=(50, 70, 120, 255))
        d.ellipse([lx - 55 + side * 12, 900, lx + 55 + side * 12, 960], fill=(30, 30, 35, 255))
    if swell != 1.0: im = im.resize((int(620 * swell), 1000), Image.BILINEAR)
    if tint > 0:
        ov = Image.new("RGBA", im.size, (40, 60, 130, int(150 * tint))); ov.putalpha(Image.eval(im.getchannel("A"), lambda a: int(a * 0.55 * tint)))
        im.alpha_composite(ov)
    return im

def put_max(im, t, x, y, scale=0.7, angle=0, **kw):
    paste_center(im, max_sprite(t, **kw), x, y, scale, 1.0, angle)

# ---------- backgrounds ----------
def space_bg(im, t, earth=True, drift=0.0):
    d = ImageDraw.Draw(im); d.rectangle([0, 0, W, H], fill=(5, 8, 22, 255))
    for x, y, r, z in STARS:
        xx = (x - t * 12 * z - drift * z) % W
        disc(d, xx, y, r, (255, 255, 255), int(120 + 120 * z * (0.7 + 0.3 * math.sin(t * 3 + x))))
    if earth:
        ex, ey, R = W / 2 + 120, H + 900, 1350
        for k in range(6): disc(d, ex, ey, R + 60 - k * 10, (60, 140, 255), 25 + k * 10)  # atmosphere glow
        disc(d, ex, ey, R, (40, 100, 200))
        random.seed(9)
        for _ in range(9):
            a = random.uniform(-2.4, -0.7) + t * 0.01; rr = random.uniform(0.80, 0.97) * R
            disc(d, ex + math.cos(a) * rr, ey + math.sin(a) * rr, random.uniform(60, 140), (70, 160, 90))
        for _ in range(7):
            a = random.uniform(-2.4, -0.7) + t * 0.02; rr = random.uniform(0.85, 0.99) * R
            disc(d, ex + math.cos(a) * rr, ey + math.sin(a) * rr, random.uniform(40, 90), (240, 245, 255), 170)

def ship(d, x, y, door=1.0):
    d.rounded_rectangle([x - 420, y - 160, x + 160, y + 160], 80, fill=(200, 205, 215, 255))
    d.rectangle([x - 420, y - 40, x + 160, y - 20], fill=(150, 155, 170, 255))
    for k in range(3): disc(d, x - 330 + k * 110, y + 70, 26, (90, 160, 220))
    d.rounded_rectangle([x + 40, y - 110, x + 150, y + 110], 20, fill=(20, 25, 40, 255))     # airlock hole
    d.rounded_rectangle([x + 40, y - 110, x + 150, y - 110 + 220 * (1 - door)], 20, fill=(160, 165, 180, 255))

def interior(im, t, alarm=True):
    d = ImageDraw.Draw(im); d.rectangle([0, 0, W, H], fill=(55, 60, 75, 255))
    for k in range(7): d.rectangle([k * 160, 300, k * 160 + 150, 1320], fill=(70, 76, 92, 255))
    d.rectangle([0, 1320, W, H], fill=(40, 44, 55, 255))
    if alarm and int(t * 3) % 2 == 0:
        disc(d, W / 2, 330, 46, RED)
        ov = Image.new("RGBA", (W, H), (255, 30, 30, 45)); im.alpha_composite(ov)

def clock(im, v, color=WHITE):
    paste_center(im, text_layer(f"{v:.0f} s", font("Black", 110), color), W / 2, 420)

# ---------- scenes ----------
def s_hook(im, t, f):
    space_bg(im, t); d = ImageDraw.Draw(im)
    ship(d, 330, 800, 1.0)
    p = clamp(t / 4.0); put_max(im, t, 500 + p * 200, 900 + p * 200, 0.62, angle=-t * 70, gesture="wave")
    clock(im, 0)
    pop(im, t, -0.35, 560, "WOULD YOU SURVIVE?", font("Black", 82), RED)

def s_airlock(im, t, f):
    interior(im, t); d = ImageDraw.Draw(im)
    o = 300 * out_cubic((t - 0.8) / 0.8)
    d.rectangle([700, 520, 1080, 1320], fill=(10, 12, 25, 255))                                  # open airlock to space
    for x, y, r, z in STARS[:40]: disc(d, 700 + (x % 380), 520 + (y % 800), r, (255, 255, 255), 200)
    d.rectangle([700, 520, 1080 - o, 1320], fill=(120, 125, 140, 255))
    if t > 1.0:                                                                              # air streaming out
        for k in range(26):
            yy = 560 + (k * 97) % 720; xx = (k * 151 + t * 900) % 1000
            d.line([(xx, yy), (xx + 70, yy)], fill=(220, 230, 255, 160), width=5)
    slide = 260 * clamp((t - 2.5) / 3.0) ** 2
    put_max(im, t, 360 + slide, 1000, 0.68, angle=-slide * 0.08, gesture="point")
    if int(t * 4) % 2 == 0: paste_center(im, text_layer("AIRLOCK OPEN", font("Black", 90), RED), W / 2, 450)

def s_sec1(im, t, f):
    space_bg(im, t); d = ImageDraw.Draw(im); clock(im, 1)
    put_max(im, t, 380, 920, 0.72, angle=math.sin(t * 1.3) * 12)
    cx, cy, r = 820, 760, 90 + 15 * math.sin(t * 8)
    for k in range(10):
        a = k / 10 * 2 * math.pi; d.line([(cx, cy), (cx + math.cos(a) * r, cy + math.sin(a) * r)], fill=(255, 150, 50, 255), width=14)
    if t > 1.0:
        d.line([(cx - 120, cy - 120), (cx + 120, cy + 120)], fill=RED + (255,), width=20); d.line([(cx + 120, cy - 120), (cx - 120, cy + 120)], fill=RED + (255,), width=20)
    pop(im, t, 1.2, 560, "NO EXPLOSION", font("Black", 96), WHITE)

def s_breath(im, t, f):
    space_bg(im, t, earth=False); d = ImageDraw.Draw(im)
    put_max(im, t, 470, 1300, 1.45, angle=math.sin(t) * 4)                                       # close-up
    for k in range(6):                                                                       # air puffing out
        q = (t * 1.2 + k / 6) % 1
        disc(d, 420 + q * 520, 1035 - q * 90 + math.sin(k) * 25, 16 + q * 40, (230, 240, 255), int(200 * (1 - q)))
    pop(im, t, 0.3, 430, "RULE 1: BREATHE OUT", font("Black", 86), GOLD)

def s_boil(im, t, f):
    space_bg(im, t, earth=False); d = ImageDraw.Draw(im); clock(im, 5)
    put_max(im, t, 470, 1300, 1.45)
    for k in range(14):
        q = (t * 0.8 + k / 14) % 1
        disc(d, 400 + q * 300 + math.sin(k * 2.1 + t * 3) * 25, 1035 - q * 260, 8 + (k % 4) * 5, (210, 235, 255), int(230 * (1 - q)))
    pop(im, t, 1.0, 545, "BOILING...", font("Black", 100), (120, 200, 255))
    pop(im, t, 2.6, 645, "but NOT hot", font("Black", 80), GOLD)

def s_scream(im, t, f):
    space_bg(im, t); d = ImageDraw.Draw(im)
    put_max(im, t, 400, 940, 0.78, mouth=0.9 + 0.1 * math.sin(t * 20), angle=math.sin(t * 9) * 3)
    for k in range(4):                                                                       # sound rings that die out
        r = ((t * 220 + k * 70) % 280); a = int(220 * max(0, 1 - r / 200))
        if a > 0: d.arc([560 - r, 700 - r, 560 + r, 700 + r], -40, 40, fill=(255, 255, 255, a), width=10)
    pop(im, t, 1.6, 520, "...silence", font("Black", 100), GREY)

def s_cold(im, t, f):
    space_bg(im, t); d = ImageDraw.Draw(im)
    put_max(im, t, 360, 930, 0.72, angle=math.sin(t * 1.1) * 10)
    x, top, bot = 820, 600, 1100; lvl = bot - (420 - 50 * clamp(t / 5))                     # thermometer barely drops
    d.rounded_rectangle([x - 30, top, x + 30, bot], 30, fill=(240, 240, 245, 255)); disc(d, x, bot + 20, 55, RED)
    d.rectangle([x - 14, lvl, x + 14, bot], fill=RED + (255,))
    pop(im, t, 0.8, 500, "NOT FROZEN", font("Black", 100), (140, 210, 255))

def s_swell(im, t, f):
    space_bg(im, t)
    s = 1 + 0.28 * out_cubic((t - 0.8) / 3.0)
    put_max(im, t, W / 2, 940, 0.74, swell=s, angle=math.sin(t) * 6)
    pop(im, t, 1.0, 500, "SWELLING", font("Black", 110), GOLD)

def s_black(im, t, f):
    space_bg(im, t, drift=t * 30); a = clamp((t - 1.5) / 2.0)
    put_max(im, t, W / 2, 940, 0.74, angle=20 + t * 9, mouth=0.0, tint=a, gesture="idle")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, int(150 * a))); im.alpha_composite(ov)
    clock(im, 10 + min(5, t * 2), RED)
    pop(im, t, 2.0, 560, "BLACKOUT", font("Black", 120), RED)

def s_rescue(im, t, f):
    space_bg(im, t); d = ImageDraw.Draw(im)
    v = 15 + 60 * clamp(t / 6.5); clock(im, v, GOLD if v < 70 else GREEN)
    ship(d, 330, 860, 0.0)
    p = out_cubic((t - 3.0) / 4.0)                                                             # crewmate's tether pulls Max in
    mx, my = 780 - p * 300, 1150 - p * 250
    d.line([(450, 860), (mx, my - 120)], fill=GOLD + (255,), width=8)
    put_max(im, t, mx, my, 0.6, angle=40 - p * 40, mouth=0.0)
    pop(im, t, 0.3, 545, "RACE TO 90 SECONDS", font("Black", 80), WHITE)

def s_end(im, t, f):
    interior(im, t, alarm=False); d = ImageDraw.Draw(im)
    put_max(im, t, W / 2, 1000, 0.8, gesture="wave")
    d.rounded_rectangle([W / 2 - 200, 1010, W / 2 + 200, 1330], 60, fill=(200, 80, 60, 255))   # warm blanket
    for k in range(4): d.line([(W / 2 - 180, 1060 + k * 70), (W / 2 + 180, 1060 + k * 70)], fill=(230, 120, 90, 255), width=8)
    pop(im, t, 0.3, 430, "SAFE!", font("Black", 110), GREEN)
    pop(im, t, 2.8, 560, "how long would YOU last?", font("Black", 70), GOLD)

if __name__ == "__main__":
    mo.render("20-space-story", [
        (4.5, s_hook, "If you got thrown out of a spaceship without a suit, how long would you last?"),
        (6, s_airlock, "The airlock opens. The air rushes out. And you go with it. Let's count."),
        (6, s_sec1, "Second one. You do not explode. Your skin is tough enough to hold you together."),
        (6.5, s_breath, "Rule number one. Breathe out. Holding your breath could tear your lungs, as the air inside expands."),
        (6.5, s_boil, "Second five. The spit on your tongue starts to boil. Not because it's hot. With no air pressure, water boils at body temperature."),
        (5.5, s_scream, "You scream. Nobody hears it. Sound needs air to travel."),
        (6, s_cold, "And you don't freeze. Space is cold, but with no air around you, your heat leaves slowly."),
        (6, s_swell, "But your body starts to swell, as water under your skin turns to vapour."),
        (6, s_black, "Around second fifteen, there's no oxygen left for your brain. You black out."),
        (8.5, s_rescue, "Now it's a race. If your crew pulls you back inside within about ninety seconds, you would most likely recover."),
        (7, s_end, "In tests, dogs survived up to ninety seconds. Two minutes or more was often deadly. So, how long would you last?")],
        ((5, 8, 22), (5, 8, 22)), "WOULD YOU SURVIVE?", "Timings are approximate. Sources in the description.", story=True)

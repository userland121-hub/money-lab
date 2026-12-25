"""#19 "Would you survive in space without a suit? (second by second)": the would-you-survive / ticking-clock format,
using real science instead of fiction. Max on screen from frame 1 (brief format).
Sources (2+ each): you don't explode, blood doesn't boil inside you (Space.com, The Star fact-check, NASA's
Henry Spencer quoted by Nature World News); moisture on the tongue/eyes bubbles without getting hot (Live Science,
IFLScience); blackout within ~10-15 s (Live Science/2013 review, Space.com); full recovery normal for exposures under
~90 s, animals recovered from up to ~2 min (Wikipedia 'Effect of spaceflight', Gizmodo citing animal studies).
Timings are approximate and vary by source; the description says so."""
import math
from PIL import ImageDraw
from ff import *

def clock(im, t, v):                                                       # ticking second counter at the top
    paste_center(im, text_layer(f"{v:.0f} s", font("Black", 120), WHITE), W / 2, 540)

def hook(im, t, f):
    pop(im, t, -0.35, 420, "WOULD YOU", font("Black", 120), WHITE)
    pop(im, t, -0.35, 560, "SURVIVE?", font("Black", 150), RED)
    pop(im, t, -0.35, 720, "space, no suit", font("Black", 86), GOLD)
    k = 1 + 0.05 * math.sin(t * 8)
    paste_center(im, text_layer("second by second", font("Bold", 60), GREY), W / 2, 850, k)

def step(label, color):
    def deco(fn):
        def draw(im, t, f):
            pop(im, t, -0.35, 400, label, font("Black", 76), color)
            fn(im, t, ImageDraw.Draw(im))
        return draw
    return deco

@step("SECOND 1", GOLD)
def s1(im, t, d):
    clock(im, t, 1)
    r = 120 + 25 * math.sin(t * 6); cx, cy = W / 2, 820                     # a "boom" that gets crossed out
    for k in range(10):
        a = k / 10 * 2 * math.pi; d.line([(cx, cy), (cx + math.cos(a) * r, cy + math.sin(a) * r)], fill=(255, 150, 50, 255), width=18)
    if t > 1.2: d.line([(cx - 170, cy - 170), (cx + 170, cy + 170)], fill=RED + (255,), width=26); d.line([(cx + 170, cy - 170), (cx - 170, cy + 170)], fill=RED + (255,), width=26)
    pop(im, t, 1.4, 1080, "you DON'T explode", font("Black", 74), WHITE)

@step("SECOND 5", GOLD)
def s5(im, t, d):
    clock(im, t, 5 if t < 0.2 else min(9, 5 + int(t)))
    cx, cy = W / 2, 840
    d.chord([cx - 220, cy - 140, cx + 220, cy + 140], 0, 180, fill=(150, 40, 60, 255))     # mouth
    d.ellipse([cx - 120, cy + 10, cx + 120, cy + 120], fill=(235, 120, 130, 255))           # tongue
    for k in range(9):                                                                       # bubbles rising
        bx = cx - 90 + (k * 23) % 180; by = cy + 40 - ((t * 120 + k * 37) % 220)
        disc(d, bx, by, 10 + k % 3 * 4, (220, 240, 255), 200)
    pop(im, t, 1.2, 1080, "spit on your tongue BOILS", font("Black", 66), WHITE)
    pop(im, t, 2.4, 1170, "...without getting hot", font("Bold", 56), GOLD)

@step("SECOND 15", RED)
def s15(im, t, d):
    clock(im, t, 10 + min(5, t * 2))
    a = clamp((t - 1.0) / 1.5)                                                               # eyelids closing
    for ex in (W / 2 - 150, W / 2 + 150):
        d.ellipse([ex - 110, 740, ex + 110, 900], fill=(255, 255, 255, 255)); disc(d, ex, 820, 40, (40, 60, 90))
        d.rectangle([ex - 115, 735, ex + 115, 735 + 170 * a], fill=(230, 185, 150, 255))
    pop(im, t, 1.6, 1080, "you BLACK OUT", font("Black", 90), RED)

@step("SECOND 90", GREEN)
def s90(im, t, d):
    clock(im, t, 15 + 75 * out_cubic(t / 2.5))
    cx, cy = W / 2, 860; o = 160 * out_cubic((t - 2.6) / 0.8)                                # airlock door opens
    d.rectangle([cx - 200, cy - 220, cx + 200, cy + 220], fill=(30, 40, 60, 255))
    d.rectangle([cx - 200, cy - 220, cx - o, cy + 220], fill=(120, 130, 150, 255))
    d.rectangle([cx + o, cy - 220, cx + 200, cy + 220], fill=(120, 130, 150, 255))
    if o > 10: d.rectangle([cx - o, cy - 220, cx + o, cy + 220], fill=(255, 240, 180, 255))
    pop(im, t, 3.0, 1140, "pulled back in = you'd likely LIVE", font("Black", 56), GREEN)

if __name__ == "__main__":
    render("19-space-survive", [
        (3, hook, "If you got thrown into space without a suit, how long would you last?"),
        (6, s1, "Second one. You do not explode. Your skin holds you together."),
        (6.5, s5, "Second five. The spit on your tongue starts to boil. Without getting hot."),
        (6, s15, "Around second fifteen. No oxygen reaches your brain. You black out."),
        (9.5, s90, "Now the clock is everything. Get pulled back inside within about ninety seconds, and you would most likely recover.")],
        "WOULD YOU SURVIVE?", "Timings are approximate. Sources in the description.")

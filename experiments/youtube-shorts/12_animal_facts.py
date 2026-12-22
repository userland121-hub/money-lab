"""#12 FUN FACTS: 4 animal facts that sound fake. Hook is full-screen (no host), Max presents the rest.
Sources (each fact confirmed by 2+):
- Wombats produce cube-shaped poop; it forms in the intestine (Georgia Tech/Yang & Hu, Soft Matter 2021):
  PBS NOVA, National Geographic, Smithsonian, Georgia Tech.
- Octopuses have three hearts (two branchial + one systemic) and blue blood from copper-based hemocyanin:
  PBS Nature, Live Science, Scientific American.
- Sea otters hold paws while resting/sleeping on the water so they don't drift apart: Discover, Dawn, others.
- Flamingos hatch grey and turn pink from carotenoids in their diet (algae, brine shrimp):
  Smithsonian, Live Science, BBC Science Focus."""
import math, os, random
from PIL import Image, ImageDraw
import make_shorts as ms
ms.VOICE = os.environ.get("VOICE", "am_michael")
import motion as mo
from motion import pop, paste_center, text_layer, clamp, out_back, out_cubic, W
from make_shorts import font

WHITE, GREY, GOLD, RED, BLUE = (255, 255, 255), (185, 190, 210), (255, 206, 64), (255, 90, 95), (80, 160, 255)
BROWN, BROWN_D, POO = (150, 110, 75), (110, 78, 52), (105, 72, 45)
T2, T3 = font("Black", 76), font("Bold", 52)
NUM = font("Black", 96)

def disc(d, x, y, r, c): d.ellipse([x - r, y - r, x + r, y + r], fill=c + (255,))
def badge(im, t, k): pop(im, t, 0.0, 400, f"#{k}", NUM, GOLD)

# ---------- hook: wombat + cubes (full screen) ----------
CUBES = [(700, 1080), (790, 1080), (880, 1080), (745, 995), (835, 995), (790, 910)]
def wombat(d, x, y, bob):
    y += bob
    d.ellipse([x - 230, y - 120, x + 170, y + 130], fill=BROWN + (255,))                       # body
    for lx in (x - 170, x - 60, x + 40, x + 120): d.rounded_rectangle([lx - 26, y + 90, lx + 26, y + 160], 20, fill=BROWN_D + (255,))
    hx, hy = x - 230, y - 30
    d.ellipse([hx - 120, hy - 100, hx + 110, hy + 110], fill=BROWN + (255,))                    # head
    for ex in (hx - 80, hx + 50): d.ellipse([ex - 32, hy - 140, ex + 32, hy - 60], fill=BROWN_D + (255,))   # ears
    d.ellipse([hx - 110, hy + 10, hx - 30, hy + 70], fill=(60, 45, 35, 255))                    # nose
    for ex in (hx - 40, hx + 40): disc(d, ex, hy - 25, 13, (25, 20, 20)); disc(d, ex - 4, hy - 30, 4, (255, 255, 255))
def cube(d, x, y, s):
    h = 40 * s
    d.rectangle([x - h, y - h, x + h, y + h], fill=POO + (255,), outline=(70, 48, 30, 255), width=5)
    d.line([x - h + 8, y - h + 8, x + h - 8, y - h + 8], fill=(140, 100, 65, 255), width=5)
def hook(im, t, f):
    d = ImageDraw.Draw(im)
    wombat(d, 430, 1000, math.sin(t * 3) * 6)
    for k, (x, y) in enumerate(CUBES):
        cube(d, x, y, 1 + 0.05 * math.sin(t * 6 + k))           # cubes already on screen in frame 1
    pop(im, t, -0.35, 470, "WOMBATS", font("Black", 150), WHITE)   # start < 0: fully visible at t=0
    pop(im, t, -0.35, 640, "POOP CUBES", font("Black", 120), GOLD)

# ---------- 1: octopus, 3 hearts, blue blood ----------
def heart(d, x, y, s, c):
    pts = [(x + s * 16 * math.sin(a) ** 3, y - s * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)))
           for a in [i / 40 * 2 * math.pi for i in range(41)]]
    d.polygon(pts, fill=c + (255,))
def octopus(im, t, f):
    badge(im, t, 4); d = ImageDraw.Draw(im); cx, cy = W / 2, 820
    for k in range(8):                                                                           # tentacles
        base = cx - 140 + k * 40; pts = []
        for j in range(9):
            yy = cy + 60 + j * 28; xx = base + (k - 3.5) * j * 9 + math.sin(t * 3 + j * 0.6 + k) * 14
            pts.append((xx, yy))
        d.line(pts, fill=(200, 80, 120, 255), width=30, joint="curve")
    d.ellipse([cx - 170, cy - 230, cx + 170, cy + 120], fill=(225, 95, 135, 255))
    for ex in (cx - 65, cx + 65): disc(d, ex, cy - 10, 30, (255, 255, 255)); disc(d, ex, cy - 4, 14, (30, 25, 35))
    for k, hx in enumerate((cx - 95, cx, cx + 95)):
        s = out_back((t - 0.3 - k * 0.25) / 0.3) * (1 + 0.12 * math.sin(t * 9))
        if s > 0: heart(d, hx, cy - 130, 2.6 * s, RED)
    pop(im, t, 1.2, 1190, "3 HEARTS + BLUE BLOOD", font("Black", 66), BLUE)

# ---------- 2: sea otters holding hands ----------
def otter(d, x, y, flip):
    d.ellipse([x - 150, y - 45, x + 150, y + 45], fill=BROWN + (255,))
    hx = x + 150 * flip; d.ellipse([hx - 60, y - 70, hx + 60, y + 40], fill=BROWN + (255,))
    d.ellipse([hx - 45, y - 40, hx + 45, y + 35], fill=(215, 190, 160, 255))
    for ex in (hx - 18, hx + 18): d.line([ex - 9, y - 18, ex + 9, y - 18], fill=(30, 25, 20, 255), width=5)   # closed eyes
    disc(d, hx, y, 9, (40, 30, 25))
def otters(im, t, f):
    badge(im, t, 2); d = ImageDraw.Draw(im); bob = math.sin(t * 2.4) * 10
    y = 820 + bob
    otter(d, W / 2 - 230, y, -1); otter(d, W / 2 + 230, y + 6, 1)
    d.line([W / 2 - 120, y - 10, W / 2 + 120, y - 4], fill=(120, 85, 60, 255), width=22)       # holding paws
    disc(d, W / 2, y - 7, 22, (120, 85, 60))
    pts = [(x, 880 + math.sin(x / 60 + t * 3) * 14) for x in range(0, W + 20, 20)] + [(W, 1250), (0, 1250)]
    d.polygon(pts, fill=(50, 120, 200, 200))
    for k in range(3):
        a = clamp((t - 0.8 - k * 0.3) / 0.3)
        if a > 0: paste_center(im, text_layer("z", font("Black", 50 + 14 * k), WHITE), W / 2 + 330 + k * 40, 690 - k * 60, 1.0, a)
    pop(im, t, 1.4, 1150, "so they don't drift apart", T3, GOLD)

# ---------- 3: flamingo grey -> pink ----------
random.seed(5); SHRIMP = [(random.uniform(150, 450), random.uniform(950, 1150), random.uniform(0, 6)) for _ in range(9)]
def mix(a, b, p): return tuple(int(a[i] + (b[i] - a[i]) * p) for i in range(3))
def flamingo(im, t, f):
    badge(im, t, 3); d = ImageDraw.Draw(im)
    p = clamp((t - 0.8) / 2.0); c = mix((170, 170, 175), (255, 120, 170), p); cd = mix((140, 140, 145), (230, 90, 140), p)
    x, y = W / 2 + 60, 840
    d.line([(x - 10, y + 70), (x - 20, y + 330)], fill=cd + (255,), width=14)                     # legs
    d.line([(x + 30, y + 70), (x + 40, y + 200), (x - 30, y + 230)], fill=cd + (255,), width=14)
    d.ellipse([x - 140, y - 60, x + 110, y + 90], fill=c + (255,))                               # body
    neck = [(x - 110, y - 10), (x - 170, y - 120), (x - 120, y - 230), (x - 60, y - 290)]
    d.line(neck, fill=c + (255,), width=34, joint="curve")
    disc(d, x - 50, y - 300, 42, c); disc(d, x - 38, y - 312, 9, (30, 25, 30))
    d.polygon([(x - 20, y - 300), (x + 50, y - 270), (x - 10, y - 275)], fill=(40, 35, 40, 255))  # beak
    for sx, sy, ph in SHRIMP:                                                                     # shrimp drifting in
        k = clamp((t - 0.2) / 2.4); px = sx + (x - 40 - sx) * k; py = sy + (y - 290 - sy) * k * 0.0 + math.sin(t * 3 + ph) * 10
        if k < 0.95: d.arc([px - 18, py - 12, px + 18, py + 12], 200, 340, fill=(255, 140, 80, 255), width=8)
    if t < 2.0: pop(im, t, 0.2, 1230, "born GREY", font("Black", 70), GREY)
    else: pop(im, t, 2.0, 1230, "pink from what they eat", T3, (255, 130, 180))

def end(im, t, f):
    pop(im, t, 0.0, 640, "WHICH ONE", T2, WHITE); pop(im, t, 0.3, 760, "BROKE YOUR", T2, WHITE)
    pop(im, t, 0.6, 900, "BRAIN?", font("Black", 150), GOLD)

if __name__ == "__main__":
    mo.render("12-animal-facts", [
        (3.5, hook, "Wombats poop cubes. Real cubes. Stay for number four, it's even weirder."),
        (5, otters, "Sea otters sometimes hold paws while they nap, so they don't drift apart."),
        (5.5, flamingo, "Flamingos are born grey. They turn pink from the shrimp and algae they eat."),
        (5, octopus, "And an octopus has three hearts... and blue blood."),
        (3, end, "Which one broke your brain?")],
        ((10, 30, 45), (25, 70, 80)), "ANIMAL FACTS", "Sources: National Geographic, PBS, Smithsonian, Live Science.",
        gestures=[None, "point", "point", "point", "wave"])

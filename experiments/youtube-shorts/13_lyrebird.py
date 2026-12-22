"""#13 FUN FACTS: one animal, the superb lyrebird. Full-screen hook (no host), then Max.
Sources (each fact confirmed by 2+):
- Lyrebirds have copied chainsaws, but the known cases are captive/zoo birds; no known recording of a wild one:
  The Conversation (Hollis Taylor, "Lyrebirds mimicking chainsaws: fact or lie?"), Scientific American guest blog.
- Copies car engines, dog barks and many other birds: Australian Museum, Wikipedia (superb lyrebird).
- Up to ~80% of the song is mimicry (Australian Museum ~80%; Wikipedia 70-80% of male vocalisations).
- Male displays on dirt mounds he scratches up, flipping/spreading his tail over his head while singing:
  Cornell Bird Academy, Wikipedia, University of Wollongong (2022 study)."""
import math, os
from PIL import Image, ImageDraw
import make_shorts as ms
ms.VOICE = os.environ.get("VOICE", "am_michael")
import motion as mo
from motion import pop, paste_center, text_layer, clamp, out_back, out_cubic, W
from make_shorts import font

WHITE, GREY, GOLD, ORANGE = (255, 255, 255), (185, 190, 210), (255, 206, 64), (255, 140, 40)
BROWN, BROWN_D, PLUME = (135, 95, 65), (95, 65, 45), (235, 230, 220)

def disc(d, x, y, r, c): d.ellipse([x - r, y - r, x + r, y + r], fill=c + (255,))

def feather(d, x, y, ang, L, curl, c, w):
    pts = []
    for i in range(16):
        s = i / 15; a = math.radians(ang + curl * s * s)
        px = x + L * s * math.cos(a); py = y + L * s * math.sin(a); pts.append((px, py))
    d.line(pts, fill=c + (255,), width=w, joint="curve")
    return pts[-1]

def tail(d, x, y, ang, scale=1.0):
    """ang: direction of the tail in degrees (screen coords, 180 = behind/left, 270 = straight up)."""
    L = 330 * scale
    for k in range(-5, 6):                                                  # lacy white plumes
        feather(d, x, y, ang + k * 5, L * (0.92 - abs(k) * 0.02), k * 8, PLUME, 6)
    for side in (-1, 1):                                                    # the two lyre-shaped outer feathers
        e = feather(d, x, y, ang + side * 30, L, -side * 70, BROWN_D, 16)
        disc(d, e[0], e[1], 14, (200, 120, 60))

def bird(d, x, y, tail_ang=185, beak_open=0.0, scale=1.0):
    s = scale
    tail(d, x - 90 * s, y - 10 * s, tail_ang, s)
    for lx in (x - 20 * s, x + 30 * s):                                     # legs
        d.line([(lx, y + 60 * s), (lx + 6 * s, y + 160 * s)], fill=(70, 55, 45, 255), width=int(10 * s))
    d.ellipse([x - 130 * s, y - 80 * s, x + 100 * s, y + 80 * s], fill=BROWN + (255,))           # body
    d.line([(x + 60 * s, y - 40 * s), (x + 110 * s, y - 150 * s)], fill=BROWN + (255,), width=int(56 * s))  # neck
    hx, hy = x + 120 * s, y - 175 * s
    disc(d, hx, hy, 46 * s, BROWN)
    disc(d, hx + 14 * s, hy - 10 * s, 9 * s, (25, 20, 20)); disc(d, hx + 11 * s, hy - 13 * s, 3 * s, (255, 255, 255))
    o = 22 * s * beak_open
    d.polygon([(hx + 38 * s, hy - 4 * s), (hx + 100 * s, hy + 4 * s - o), (hx + 40 * s, hy + 12 * s)], fill=(60, 50, 40, 255))
    d.polygon([(hx + 38 * s, hy + 10 * s), (hx + 92 * s, hy + 14 * s + o), (hx + 40 * s, hy + 22 * s)], fill=(60, 50, 40, 255))
    return hx + 100 * s, hy + 10 * s                                        # beak tip

def waves(d, x, y, t, n=3, c=GOLD):
    for k in range(n):
        r = 40 + ((t * 160 + k * 60) % 180)
        a = int(255 * (1 - (r - 40) / 180))
        d.arc([x - r, y - r, x + r, y + r], -40, 40, fill=c + (a,), width=10)

def chainsaw(d, x, y, t):
    j = math.sin(t * 60) * 3                                                # buzzing shake
    d.rounded_rectangle([x - 90, y - 60 + j, x + 60, y + 60 + j], 18, fill=ORANGE + (255,))
    d.rounded_rectangle([x - 130, y - 30 + j, x - 90, y + 30 + j], 10, fill=(50, 50, 55, 255))
    d.rounded_rectangle([x + 60, y - 22 + j, x + 330, y + 22 + j], 22, fill=(190, 195, 205, 255))
    for k in range(14):                                                     # chain teeth
        tx = x + 70 + ((k * 20 + t * 300) % 260)
        d.polygon([(tx, y - 22 + j), (tx + 10, y - 36 + j), (tx + 18, y - 22 + j)], fill=(70, 70, 75, 255))

# ---------- hook (full screen) ----------
def hook(im, t, f):
    d = ImageDraw.Draw(im)
    tip = bird(d, 440, 1080, 185, 0.6 + 0.4 * math.sin(t * 20))
    waves(d, tip[0] + 10, tip[1], t)
    chainsaw(d, 600, 1260, t)
    pop(im, t, -0.35, 470, "THIS BIRD", font("Black", 140), WHITE)
    pop(im, t, -0.35, 630, "= CHAINSAW", font("Black", 130), GOLD)

# ---------- 1: name + other sounds ----------
def bubble(im, d, x, y, text, t, start, c):
    s = out_back((t - start) / 0.35)
    if s <= 0: return
    w, h = 250 * s, 120 * s
    d.rounded_rectangle([x - w, y - h, x + w, y + h], 50, fill=(255, 255, 255, 235))
    d.polygon([(x - 60 * s, y + h - 5), (x - 120 * s, y + h + 60 * s), (x, y + h - 5)], fill=(255, 255, 255, 235))
    paste_center(im, text_layer(text, font("Black", 92), c), x, y, s)

def sounds(im, t, f):
    d = ImageDraw.Draw(im)
    pop(im, t, 0.0, 400, "SUPERB LYREBIRD", font("Black", 92), GOLD)
    pop(im, t, 0.25, 500, "Australia", font("Bold", 56), GREY)
    tip = bird(d, 300, 1020, 185, 0.5 + 0.5 * math.sin(t * 18), 0.9)
    waves(d, tip[0], tip[1], t)
    bubble(im, d, 740, 720, "VROOM", t, 1.8, (230, 70, 60))
    bubble(im, d, 760, 1020, "WOOF!", t, 2.6, (60, 110, 220))

# ---------- 2: 80% mimicry ----------
def eighty(im, t, f):
    d = ImageDraw.Draw(im); cx, cy, R = W / 2, 830, 280
    p = out_cubic((t - 0.3) / 1.6) * 0.8
    disc(d, cx, cy, R, (40, 55, 75))
    if p > 0: d.pieslice([cx - R, cy - R, cx + R, cy + R], -90, -90 + 360 * p, fill=GOLD + (255,))
    disc(d, cx, cy, R - 70, (20, 35, 55))
    paste_center(im, text_layer(f"{round(p * 100)}%", font("Black", 150), WHITE), cx, cy)
    pop(im, t, 0.0, 420, "UP TO", font("Black", 80), WHITE)
    pop(im, t, 1.6, 1200, "of its song is COPIED", font("Black", 64), GOLD)

# ---------- 3: mound dance, tail flips over head ----------
def dance(im, t, f):
    d = ImageDraw.Draw(im)
    k = out_cubic((t - 0.8) / 1.4)
    ang = 185 + (285 - 185) * k + math.sin(t * 7) * 5 * k                  # behind -> up and over the head
    d.ellipse([170, 1060, 910, 1260], fill=(110, 80, 50, 255))             # dirt mound
    d.ellipse([230, 1050, 850, 1150], fill=(140, 105, 70, 255))
    x = 520 + math.sin(t * 5) * 18 * k                                     # little side-step dance
    bird(d, x, 960, ang, 0.4 + 0.4 * math.sin(t * 16), 0.9)
    pop(im, t, 0.0, 400, "SHOW-OFF MODE", font("Black", 92), GOLD)

def end(im, t, f):
    d = ImageDraw.Draw(im)
    pop(im, t, 0.0, 520, "The chainsaw birds", font("Bold", 64), GREY)
    pop(im, t, 0.2, 610, "lived in zoos", font("Bold", 64), GREY)
    pop(im, t, 1.6, 860, "WHICH BIRD", font("Black", 110), WHITE)
    pop(im, t, 1.9, 1000, "NEXT?", font("Black", 150), GOLD)

if __name__ == "__main__":
    mo.render("13-lyrebird", [
        (3.5, hook, "This bird can copy a chainsaw. For real."),
        (6, sounds, "It's the superb lyrebird, from Australia. It can also copy car engines, and barking dogs."),
        (6, eighty, "Up to eighty percent of its song is copied from other sounds, mostly other birds."),
        (7, dance, "To show off, the male stands on a mound of dirt, and flips his giant tail right over his head."),
        (5, end, "The chainsaw birds lived in zoos, by the way. Which bird should I do next?")],
        ((25, 35, 20), (60, 85, 45)), "BIRD FACTS", "Sources: Australian Museum, The Conversation, Cornell Lab.",
        gestures=[None, "point", "point", "point", "wave"])

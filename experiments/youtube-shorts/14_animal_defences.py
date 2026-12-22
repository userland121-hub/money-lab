"""#14 FUN FACTS: 4 animal defences that sound fake (list format, for the single-vs-list test).
Sources (each fact confirmed by 2+):
- Bombardier beetles swallowed by toads spray hot chemicals inside; toads vomited them up alive in ~43% of trials
  (Sugiura & Sato, Biology Letters 2018): National Geographic, Smithsonian, The Conversation.
- Horned lizards squirt blood from their eyes; it deters canines like coyotes and dogs (Southwestern Naturalist 2010):
  National Park Service, National Geographic, Live Science.
- Hagfish slime fills the mouth and gills of attacking sharks/fish in under half a second (Zintzen et al.,
  Scientific Reports 2011): National Geographic, Te Papa.
- Sea cucumbers eject parts of their gut to deter predators and regrow them: PBS NOVA, peer-reviewed reviews (PMC)."""
import math, os, random
from PIL import Image, ImageDraw
import make_shorts as ms
ms.VOICE = os.environ.get("VOICE", "am_michael")
import motion as mo
from motion import pop, paste_center, text_layer, clamp, out_back, out_cubic, W
from make_shorts import font

WHITE, GREY, GOLD, RED, SLIME = (255, 255, 255), (185, 190, 210), (255, 206, 64), (225, 40, 50), (170, 235, 150)
TOAD, TOAD_D = (110, 160, 70), (80, 120, 50)

def disc(d, x, y, r, c, a=255): d.ellipse([x - r, y - r, x + r, y + r], fill=c + (a,))
def badge(im, t, k): pop(im, t, 0.0, 400, f"#{k}", font("Black", 96), GOLD)

def beetle(d, x, y, s=1.0, ang=0.0):
    for k in (-1, 0, 1):                                                       # legs
        for side in (-1, 1):
            d.line([(x + k * 22 * s, y), (x + k * 30 * s, y + side * 48 * s)], fill=(40, 30, 25, 255), width=int(7 * s))
    d.ellipse([x - 50 * s, y - 32 * s, x + 40 * s, y + 32 * s], fill=(30, 40, 70, 255))
    d.line([(x - 50 * s, y), (x + 40 * s, y)], fill=(70, 90, 140, 255), width=int(4 * s))
    disc(d, x + 52 * s, y, 20 * s, (220, 120, 40))                               # orange head

# ---------- hook: toad spits beetle out (full screen) ----------
def hook(im, t, f):
    d = ImageDraw.Draw(im); cx, cy = 430, 1120
    d.ellipse([cx - 260, cy - 170, cx + 260, cy + 170], fill=TOAD + (255,))
    for ex in (cx - 90, cx + 90):
        disc(d, ex, cy - 150, 60, TOAD); disc(d, ex, cy - 155, 34, (255, 230, 90)); d.ellipse([ex - 8, cy - 180, ex + 8, cy - 130], fill=(20, 20, 20, 255))
    o = 50 + 30 * abs(math.sin(t * 5))
    d.chord([cx - 180, cy - o, cx + 260, cy + o + 20], 0, 180, fill=(150, 40, 60, 255))  # open mouth
    for k in range(12):                                                         # warts
        random.seed(k); disc(d, cx + random.uniform(-200, 120), cy + random.uniform(-110, 140), 12, TOAD_D)
    p = (t * 0.45) % 1.0                                                        # beetle flies out on an arc, looping
    bx = cx + 230 + p * 360; by = cy - 40 - math.sin(p * math.pi) * 380
    for k in range(5):                                                          # spray puffs behind it
        q = max(0.0, p - k * 0.04)
        disc(d, cx + 230 + q * 360 - 30, cy - 40 - math.sin(q * math.pi) * 380, 22 - k * 3, (255, 255, 255), 160 - k * 25)
    beetle(d, bx, by, 1.1)
    pop(im, t, -0.35, 450, "THIS BEETLE", font("Black", 130), WHITE)
    pop(im, t, -0.35, 610, "MAKES TOADS PUKE", font("Black", 96), GOLD)

# ---------- 2: horned lizard ----------
def lizard(im, t, f):
    badge(im, t, 2); d = ImageDraw.Draw(im); x, y = 470, 880
    d.ellipse([x - 230, y - 90, x + 150, y + 90], fill=(170, 135, 90, 255))     # flat body
    d.polygon([(x - 230, y), (x - 420, y - 20), (x - 230, y + 30)], fill=(170, 135, 90, 255))  # tail
    d.ellipse([x + 90, y - 80, x + 260, y + 50], fill=(185, 150, 100, 255))     # head
    for k in range(5):                                                          # horns
        hx = x + 110 + k * 30; d.polygon([(hx, y - 60), (hx + 12, y - 130 + k * 6), (hx + 24, y - 60)], fill=(120, 95, 60, 255))
    for k in range(10):                                                         # spikes on back
        sx = x - 200 + k * 34; d.polygon([(sx, y - 80), (sx + 10, y - 110), (sx + 20, y - 80)], fill=(140, 110, 70, 255))
    ex, ey = x + 200, y - 30; disc(d, ex, ey, 16, (30, 25, 20))
    k = clamp((t - 0.5) / 0.4)
    for i in range(18):                                                         # blood jet arcing right
        s = (i / 17) * k; px = ex + s * 340; py = ey - math.sin(min(s * 1.2, 1) * math.pi * 0.8) * 160 + s * s * 260
        disc(d, px, py, 13 - i * 0.4, RED)
    pop(im, t, 1.2, 1180, "BLOOD. FROM ITS EYES.", font("Black", 66), RED)

# ---------- 3: hagfish vs shark ----------
def hagfish(im, t, f):
    badge(im, t, 3); d = ImageDraw.Draw(im)
    sx, sy = 620, 860                                                           # shark
    d.ellipse([sx - 260, sy - 90, sx + 220, sy + 90], fill=(120, 135, 150, 255))
    d.polygon([(sx - 30, sy - 80), (sx + 40, sy - 190), (sx + 70, sy - 80)], fill=(110, 125, 140, 255))
    d.polygon([(sx + 200, sy), (sx + 330, sy - 110), (sx + 300, sy), (sx + 330, sy + 110)], fill=(110, 125, 140, 255))
    disc(d, sx - 190, sy - 30, 12, (20, 20, 25))
    for k in range(3): d.line([(sx - 120 + k * 22, sy - 40), (sx - 130 + k * 22, sy + 40)], fill=(80, 90, 100, 255), width=6)
    pts = [(150 + i * 14, 1080 + math.sin(i * 0.5 - t * 8) * 18) for i in range(22)]   # hagfish
    d.line(pts, fill=(225, 150, 160, 255), width=34, joint="curve")
    g = out_cubic((t - 0.6) / 0.5)                                              # slime blob grows over the gills
    for k in range(7):
        a = k / 7 * 2 * math.pi; r = 70 * g
        disc(d, sx - 130 + math.cos(a) * r * 1.3, sy + math.sin(a) * r, 60 * g, SLIME, 200)
    pop(im, t, 1.0, 1200, "SLIME IN UNDER 1 SECOND", font("Black", 62), SLIME)

# ---------- 4: sea cucumber ----------
def cucumber(im, t, f):
    badge(im, t, 4); d = ImageDraw.Draw(im); x, y = 400, 880
    d.rounded_rectangle([x - 260, y - 80, x + 200, y + 80], 80, fill=(120, 70, 50, 255))
    for k in range(12): random.seed(50 + k); disc(d, x + random.uniform(-230, 170), y + random.uniform(-60, 60), 12, (90, 50, 35))
    k = out_cubic((t - 0.5) / 1.2)
    for j in range(4):                                                          # guts spilling out of the end
        pts = [(x + 200 + i * 22 * k, y + math.sin(i * 0.8 + j * 1.5 + t * 3) * (24 + j * 10) + (j - 1.5) * 26 * k) for i in range(16)]
        d.line(pts, fill=(235, 120, 140, 255), width=16, joint="curve")
    pop(im, t, 0.3, 1120, "shoots out its guts", font("Black", 66), (235, 120, 140))
    pop(im, t, 2.6, 1230, "...then grows new ones", font("Black", 62), GOLD)

def end(im, t, f):
    pop(im, t, 0.0, 640, "WHICH ONE", font("Black", 110), WHITE)
    pop(im, t, 0.3, 780, "WOULD YOU", font("Black", 110), WHITE)
    pop(im, t, 0.6, 930, "PICK?", font("Black", 150), GOLD)

if __name__ == "__main__":
    mo.render("14-animal-defences", [
        (4, hook, "This beetle makes toads throw it up. Alive. It sprays hot chemicals inside their stomach."),
        (5, lizard, "This lizard squirts blood from its eyes, to scare off coyotes and dogs."),
        (5, hagfish, "A hagfish can fill a shark's gills with slime, in under a second."),
        (6, cucumber, "And a sea cucumber shoots out its own guts to escape. Then it grows new ones."),
        (3, end, "Which one would you pick?")],
        ((30, 20, 40), (70, 40, 70)), "ANIMAL DEFENCES", "Sources: National Geographic, Smithsonian, NPS, PBS NOVA.",
        gestures=[None, "point", "point", "point", "wave"])

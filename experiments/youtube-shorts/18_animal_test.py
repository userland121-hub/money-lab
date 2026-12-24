"""#18 4 ANIMAL FACTS THAT SOUND FAKE (brief format test: keep animals if 40%+ stay).
Sources (2+ each):
- Koala fingerprints are very hard to tell from human ones under a microscope (Henneberg, Univ. of Adelaide 1996):
  PBS NOVA, Live Science.
- Tardigrades survived exposure to the vacuum of space on ESA's FOTON-M3 mission (2007): ESA, National Geographic.
- Peacock mantis shrimp club peaks at 23 m/s (~83 km/h) (Patek et al., Nature 2004): UC Berkeley, National Geographic.
- Greenland shark: eye-lens radiocarbon gives lifespan of at least 272 years; largest ~390 (95% range 272-512)
  (Nielsen et al., Science 2016): PubMed, National Geographic, Oxford. Even 272 years before 2016 = 1744, before 1776."""
import math
from PIL import ImageDraw
from ff import *

def koala(d, x, y):
    for ex in (x - 130, x + 130): disc(d, ex, y - 110, 85, (150, 150, 160)); disc(d, ex, y - 110, 50, (220, 200, 210))
    disc(d, x, y, 170, (160, 160, 170))
    d.ellipse([x - 45, y - 10, x + 45, y + 90], fill=(40, 40, 45, 255))
    for ex in (x - 70, x + 70): disc(d, ex, y - 40, 16, (20, 20, 20))

def f1(im, t, f):
    badge(im, t, 1); d = ImageDraw.Draw(im)
    koala(d, 330, 800)
    if t > 1.6:                                                             # fingerprint swirl
        k = clamp((t - 1.6) / 1.2)
        for r in range(12, int(12 + 110 * k), 14): d.ellipse([760 - r, 800 - r * 1.3, 760 + r, 800 + r * 1.3], outline=GOLD + (255,), width=5)
    pop(im, t, 0.2, 500, "KOALA FINGERPRINTS", font("Black", 84), WHITE)
    pop(im, t, 3.6, 1100, "almost identical to ours", font("Black", 64), GOLD)

def f2(im, t, f):
    badge(im, t, 2); d = ImageDraw.Draw(im)
    x, y = 540, 800 + math.sin(t * 2) * 20
    d.rounded_rectangle([x - 200, y - 90, x + 200, y + 90], 90, fill=(225, 190, 160, 255))
    for k in range(4):
        lx = x - 150 + k * 100; d.rounded_rectangle([lx - 22, y + 60, lx + 22, y + 140], 18, fill=(205, 170, 140, 255))
    disc(d, x + 170, y - 20, 12, (30, 25, 25))
    pop(im, t, 0.2, 500, "TARDIGRADE", font("Black", 100), WHITE)
    pop(im, t, 2.4, 1090, "survived SPACE", font("Black", 90), GOLD)
    pop(im, t, 3.8, 1200, "ESA mission, 2007", font("Bold", 56), GREY)

def f3(im, t, f):
    badge(im, t, 3); d = ImageDraw.Draw(im)
    x, y = 420, 820
    for k in range(6): d.ellipse([x - 230 + k * 70, y - 60, x - 130 + k * 70, y + 60], fill=(60 + k * 25, 170, 140 - k * 10, 255))
    strike = (t % 1.4) < 0.15 and t > 1.0                                   # club snaps out
    cx = x + (330 if strike else 190)
    d.line([(x + 140, y - 20), (cx, y - 60)], fill=(240, 90, 80, 255), width=26)
    disc(d, cx, y - 60, 34, (240, 90, 80))
    if strike:
        for k in range(4): d.line([(cx + 50, y - 110 + k * 30), (cx + 160, y - 110 + k * 30)], fill=WHITE + (255,), width=6)
    pop(im, t, 0.2, 500, "MANTIS SHRIMP PUNCH", font("Black", 84), WHITE)
    counter(im, t, 1.0, 2.5, 1080, 0, 83, lambda v: f"{v:.0f} km/h", 120, GOLD)
    pop(im, t, 4.0, 1200, "underwater", font("Bold", 56), GREY)

def f4(im, t, f):
    badge(im, t, 4); d = ImageDraw.Draw(im)
    x = 160 + (t * 40) % 300; y = 780
    d.ellipse([x - 40, y - 80, x + 460, y + 80], fill=(90, 100, 115, 255))
    d.polygon([(x - 20, y), (x - 140, y - 100), (x - 110, y), (x - 140, y + 100)], fill=(80, 90, 105, 255))
    disc(d, x + 400, y - 20, 10, (20, 20, 25))
    pop(im, t, 0.2, 500, "GREENLAND SHARK", font("Black", 92), WHITE)
    counter(im, t, 1.2, 3.0, 1000, 0, 400, lambda v: f"~{v:.0f} years old", 100, GOLD)
    pop(im, t, 5.4, 1130, "born before", font("Black", 70), WHITE)
    pop(im, t, 5.8, 1230, "the USA existed", font("Black", 80), RED)

if __name__ == "__main__":
    render("18-animal-test", [
        (3, hook("ANIMAL"), "Four animal facts that sound fake. Number four is the craziest."),
        (6.5, f1, "Koalas have fingerprints. Under a microscope, they're almost identical to ours."),
        (6.5, f2, "Tardigrades, tiny water bears, survived the vacuum of space. On a real space mission, in 2007."),
        (6.5, f3, "A mantis shrimp punches at over eighty kilometres an hour. Underwater."),
        (9.5, f4, "Greenland sharks live for centuries. One was dated at about four hundred years old. Even the low estimate means it was born before the USA existed.")],
        "ANIMAL FACTS", "Sources: PBS NOVA, ESA, UC Berkeley, Science (2016).")

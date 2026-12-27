"""Shared pieces for the "4 ___ FACTS THAT SOUND FAKE" format (brief of 24 Dec 2026):
Max on screen from frame 1, hook card with red FAKE + "#4 is the craziest", 3 quick facts, strongest last, no outro."""
import math, os
from PIL import ImageDraw
import make_shorts as ms
ms.VOICE = os.environ.get("VOICE", "am_michael")
import motion as mo
from motion import pop, paste_center, text_layer, clamp, out_back, out_cubic, W
from make_shorts import font

WHITE, GREY, GOLD, RED, GREEN, BLUE = (255, 255, 255), (185, 190, 210), (255, 206, 64), (240, 60, 60), (110, 220, 120), (90, 170, 255)
BG = ((14, 18, 40), (40, 30, 80))

def disc(d, x, y, r, c, a=255): d.ellipse([x - r, y - r, x + r, y + r], fill=tuple(c) + (a,))

def hook(topic, tease="#4 is the craziest"):
    def draw(im, t, f):
        pop(im, t, -0.35, 430, f"4 {topic} FACTS", font("Black", 100 if len(topic) < 8 else 80), WHITE)
        pop(im, t, -0.35, 560, "THAT SOUND", font("Black", 100), WHITE)
        k = 1 + 0.06 * math.sin(t * 9)                                    # FAKE pulses so the frame keeps moving
        paste_center(im, text_layer("FAKE", font("Black", 230), RED), W / 2, 760, k, 1.0, math.sin(t * 4) * 3)
        pop(im, t, 1.0, 980, tease, font("Bold", 66), GOLD)
    return draw

def badge(im, t, k): pop(im, t, 0.0, 380, f"#{k}", font("Black", 96), GOLD)

def counter(im, t, start, dur, y, v0, v1, fmt, size=110, color=WHITE, ease=out_cubic):
    if t < start: return
    v = v0 + (v1 - v0) * ease((t - start) / dur)
    paste_center(im, text_layer(fmt(v), font("Black", size), color), W / 2, y)

def reveal(im, t, start, step, y, text, size=96, color=GOLD):
    """Reveal text one character at a time."""
    n = int(clamp((t - start) / (step * len(text))) * len(text))
    if n > 0: paste_center(im, text_layer(text[:n], font("Black", size), color), W / 2, y)

def render(name, scenes, tag, footer):
    mo.render(name, scenes, BG, tag, footer, gestures=["wave", "point", "point", "point", "point"])

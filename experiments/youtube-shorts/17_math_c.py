"""#17 4 SIZE FACTS THAT SOUND FAKE (brief format). Checked:
Earth-Moon mean distance 384,400 km / Earth diameter 12,742 km = 30.2 Earths (NASA fact sheets).
$1 bill 0.0043 in (BEP) x 1e9 = 109 km; space "begins" at the 100 km Karman line.
Rope: extra length 1 m -> radius grows 1/(2*pi) = 0.159 m (16 cm), whatever the planet's size.
Chessboard: 1+2+...+2^63 = 2^64 - 1 = 18,446,744,073,709,551,615 grains."""
import math
from PIL import ImageDraw
from ff import *

def earth(d, x, y, r): disc(d, x, y, r, (60, 130, 220)); disc(d, x - r * 0.3, y - r * 0.2, r * 0.45, (80, 180, 100))

def f1(im, t, f):
    badge(im, t, 1); d = ImageDraw.Draw(im)
    earth(d, 120, 760, 60); disc(d, 970, 760, 18, (210, 210, 220))
    n = int(clamp((t - 1.0) / 3.0) * 30)
    for i in range(n): earth(d, 190 + i * 25.5, 760, 11)
    pop(im, t, 0.2, 520, "EARTH → MOON", font("Black", 90), WHITE)
    counter(im, t, 1.0, 3.0, 920, 0, 30, lambda v: f"{v:.0f} Earths", 100, GOLD, ease=lambda x: clamp(x))

def f2(im, t, f):
    badge(im, t, 2); d = ImageDraw.Draw(im)
    h = 500 * out_cubic((t - 0.8) / 3.5)                                     # the stack rises past the space line
    d.rectangle([470, 1220 - h, 610, 1220], fill=(110, 170, 110, 255))
    for yy in range(int(1220 - h), 1220, 18): d.line([(470, yy), (610, yy)], fill=(80, 130, 80, 255), width=3)
    d.line([(150, 760), (930, 760)], fill=RED + (255,), width=6)
    paste_center(im, text_layer("space (100 km)", font("Bold", 44), RED), 800, 725)
    pop(im, t, 0.2, 500, "1 BILLION $1 BILLS", font("Black", 86), WHITE)
    counter(im, t, 0.8, 3.5, 620, 0, 109, lambda v: f"{v:.0f} km tall", 96, GOLD)

def f3(im, t, f):
    badge(im, t, 3); d = ImageDraw.Draw(im); cx, cy, R = W / 2, 840, 250
    g = 18 * out_back((t - 2.2) / 0.6) if t > 2.2 else 0
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(60, 130, 220, 255))
    d.ellipse([cx - R - g, cy - R - g, cx + R + g, cy + R + g], outline=GOLD + (255,), width=8)
    pop(im, t, 0.2, 500, "ROPE AROUND EARTH", font("Black", 84), WHITE)
    pop(im, t, 1.6, 820, "+1 metre", font("Black", 90), WHITE)
    pop(im, t, 3.4, 1160, "16 cm gap. All the way round.", font("Black", 60), GOLD)

def f4(im, t, f):
    badge(im, t, 4); d = ImageDraw.Draw(im)
    s, x0, y0 = 62, W / 2 - 4 * 62, 580
    lit = int(clamp((t - 0.8) / 5.0) * 64)
    for i in range(64):
        r, c = divmod(i, 8)
        col = ((235, 225, 200) if (r + c) % 2 == 0 else (120, 90, 60))
        if i < lit: col = (255, 206, 64) if i == lit - 1 else (230, 190, 90)
        d.rectangle([x0 + c * s, y0 + r * s, x0 + c * s + s - 4, y0 + r * s + s - 4], fill=col + (255,))
    pop(im, t, 0.2, 500, "1 → 2 → 4 → 8 ...", font("Black", 80), WHITE)
    counter(im, t, 0.8, 5.5, 1120, 1, 2 ** 64 - 1, lambda v: f"{min(int(v), 2 ** 64 - 1):,}", 54, GOLD, ease=lambda x: clamp(x) ** 8)
    pop(im, t, 6.6, 1210, "18.4 QUINTILLION grains", font("Black", 66), GOLD)

if __name__ == "__main__":
    render("17-math-c", [
        (3, hook("SIZE"), "Four size facts that sound fake. Number four is the craziest."),
        (6.5, f1, "You could line up thirty Earths in the gap between Earth and the Moon."),
        (6.5, f2, "Stack a billion one dollar bills. The pile is about a hundred and nine kilometres tall. Past where space begins."),
        (6.5, f3, "Wrap a rope around Earth. Add just one metre. Now it floats sixteen centimetres off the ground, all the way round."),
        (9.5, f4, "One grain of rice on the first chess square. Two on the next. Then four. Keep doubling. By the last square? Eighteen quintillion grains.")],
        "SIZE FACTS", "Sources: NASA, US Bureau of Engraving and Printing.")

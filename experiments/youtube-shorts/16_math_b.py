"""#16 4 NUMBER FACTS THAT SOUND FAKE (brief format). Checked:
142857 x 2..6 = 285714, 428571, 571428, 714285, 857142 (same digits, rotated); x 7 = 999999.
0.999... = 1 (1/3 = 0.333..., times 3). Googol = 10^100; observable universe ~10^78-10^82 atoms.
Monty Hall: host knows and always opens a goat door -> switching wins 2/3."""
import math
from PIL import ImageDraw
from ff import *

def f1(im, t, f):
    badge(im, t, 1)
    pop(im, t, 0.2, 520, "142857", font("Black", 130), WHITE)
    for k, (m, r) in enumerate([(2, "285714"), (3, "428571"), (6, "857142")]):
        pop(im, t, 1.2 + k * 0.8, 680 + k * 100, f"× {m} = {r}", font("Black", 76), GREY)
    pop(im, t, 4.0, 1040, "× 7 = 999999", font("Black", 100), GOLD)

def f2(im, t, f):
    badge(im, t, 2)
    pop(im, t, 0.2, 560, "0.999... = 1", font("Black", 130), WHITE)
    pop(im, t, 2.0, 740, "1/3 = 0.333...", font("Black", 84), GREY)
    pop(im, t, 3.2, 850, "× 3", font("Black", 84), GREY)
    pop(im, t, 4.2, 990, "1 = 0.999...", font("Black", 100), GOLD)

def f3(im, t, f):
    badge(im, t, 3)
    pop(im, t, 0.2, 520, "GOOGOL", font("Black", 120), WHITE)
    reveal(im, t, 0.9, 0.02, 650, "1" + "0" * 17, 64, GREY)
    pop(im, t, 1.7, 740, "...100 zeros", font("Bold", 56), GREY)
    pop(im, t, 2.8, 880, "> atoms in the", font("Black", 76), GOLD)
    pop(im, t, 3.1, 980, "observable universe", font("Black", 76), GOLD)

def door(d, x, y, state, hl):
    d.rounded_rectangle([x - 110, y - 170, x + 110, y + 170], 18, fill=((120, 70, 40) if state == "closed" else (30, 30, 40)) + (255,),
                        outline=(GOLD if hl else (80, 50, 30)) + (255,), width=12 if hl else 6)

def f4(im, t, f):
    badge(im, t, 4); d = ImageDraw.Draw(im)
    xs = (260, 540, 820); y = 760
    for i, x in enumerate(xs):
        opened = i == 2 and t > 3.2
        door(d, x, y, "open" if opened else "closed", (i == 0 and 1.8 < t < 5.6) or (i == 1 and t >= 5.6))
        if opened: paste_center(im, text_layer("GOAT", font("Black", 56), GREY), x, y)
        else: paste_center(im, text_layer(str(i + 1), font("Black", 90), WHITE), x, y)
    pop(im, t, 0.2, 500, "3 doors, 1 car", font("Black", 80), WHITE)
    if t > 4.8:
        a = clamp((t - 4.8) / 0.6)
        d.line([(xs[0] + 30, y - 220), (xs[0] + 30 + (xs[1] - xs[0] - 60) * a, y - 220)], fill=GOLD + (255,), width=14)
    pop(im, t, 6.2, 1060, "SWITCH = WIN 2 in 3", font("Black", 84), GOLD)

if __name__ == "__main__":
    render("16-math-b", [
        (3, hook("NUMBER"), "Four number facts that sound fake. Number four is the craziest."),
        (6.5, f1, "Multiply one four two eight five seven by two, three or six. Same digits, rotated. Times seven? All nines."),
        (6.5, f2, "Point nine repeating is exactly one. A third is point three repeating. Times three, and you get one."),
        (6.5, f3, "A googol is a one with a hundred zeros. That's more than all the atoms in the observable universe."),
        (8.5, f4, "Three doors, one car. You pick one. The host knows, and opens a goat door. Switch? Yes. Switching wins two times out of three.")],
        "NUMBER FACTS", "Every number recalculated. Details in the description.")

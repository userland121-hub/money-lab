"""FPV drone Shorts: 'controls in 30 seconds' (animated radio + drone) and '5 beginner tips' (with the host).
Rules (US, recreational): free TRUST test for everyone; register drones over 250 g; goggles need a visual observer
who keeps the drone in unaided sight. LiPo storage charge ~3.8 V per cell. Acro mode does not self-level."""
import math, os, sys
import make_shorts as ms
ms.VOICE = os.environ.get("VOICE", "am_michael")      # male voice for Max / FPV
from PIL import Image, ImageDraw
import motion as mo
from motion import pop, paste_center, text_layer, clamp, out_back, out_cubic, W
from make_shorts import font

WHITE, GREY, GOLD, RED, GREEN, CYAN = (255, 255, 255), (185, 195, 210), (255, 206, 64), (255, 90, 95), (60, 220, 140), (80, 210, 255)
FRAME, MOTOR = (45, 50, 60), (120, 125, 135)
T1, T2, T3 = font("Black", 104), font("Black", 74), font("Bold", 50)

# ---------- drawings ----------
def drone_top(t, size=300, yaw=0.0):
    """Top-down quad: X frame, 4 spinning props, camera at the front. Returns RGBA."""
    s = size; im = Image.new("RGBA", (s * 2, s * 2)); d = ImageDraw.Draw(im); c = s
    arm = s * 0.62
    for k in range(4):
        a = math.radians(45 + 90 * k); x, y = c + math.cos(a) * arm, c + math.sin(a) * arm
        d.line([c, c, x, y], fill=FRAME, width=int(s * 0.09))
        r = s * 0.36; d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 50), outline=(255, 255, 255, 110), width=3)
        sp = t * 40 * (1 if k % 2 else -1)
        for j in (0, math.pi):
            d.line([x + math.cos(sp + j) * r * 0.95, y + math.sin(sp + j) * r * 0.95, x, y], fill=(230, 230, 240, 200), width=int(s * 0.05))
        d.ellipse([x - s * 0.08, y - s * 0.08, x + s * 0.08, y + s * 0.08], fill=MOTOR)
    d.rounded_rectangle([c - s * 0.2, c - s * 0.32, c + s * 0.2, c + s * 0.32], int(s * 0.08), fill=(30, 34, 42))
    d.rounded_rectangle([c - s * 0.1, c - s * 0.42, c + s * 0.1, c - s * 0.26], int(s * 0.04), fill=GOLD)   # camera = front
    return im.rotate(-yaw, resample=Image.BICUBIC) if yaw else im

def drone_side(t, w=420, tilt=0.0):
    """Side view; tilt in degrees (+ = nose down)."""
    im = Image.new("RGBA", (w + 200, 300)); d = ImageDraw.Draw(im); cx, cy = (w + 200) / 2, 150
    d.rounded_rectangle([cx - w / 2, cy - 14, cx + w / 2, cy + 14], 12, fill=FRAME)
    d.rounded_rectangle([cx - 70, cy - 50, cx + 70, cy - 10], 14, fill=(30, 34, 42))
    d.rounded_rectangle([cx + w / 2 - 70, cy - 48, cx + w / 2 - 20, cy - 12], 8, fill=GOLD)                 # camera at the front (right)
    for px in (cx - w / 2 + 30, cx + w / 2 - 30):
        d.rectangle([px - 14, cy - 40, px + 14, cy - 14], fill=MOTOR)
        blur = abs(math.sin(t * 30)) * 0.4 + 0.6
        d.ellipse([px - 110 * blur, cy - 52, px + 110 * blur, cy - 38], fill=(235, 235, 245, 170))
    return im.rotate(-tilt, resample=Image.BICUBIC, expand=False)

def radio(lx, ly, rx, ry, hl=None):
    """Transmitter; stick positions in -1..1 (y up = +). hl = 'L' or 'R' highlights a gimbal."""
    im = Image.new("RGBA", (760, 380)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 10, 750, 370], 70, fill=(36, 40, 50), outline=(90, 95, 110), width=5)
    for side, (sx, sy) in (("L", (lx, ly)), ("R", (rx, ry))):
        cx = 205 if side == "L" else 555; cy = 190
        d.ellipse([cx - 120, cy - 120, cx + 120, cy + 120], fill=(22, 25, 32), outline=GOLD if hl == side else (80, 85, 100), width=8)
        d.line([cx - 95, cy, cx + 95, cy], fill=(70, 75, 90), width=3); d.line([cx, cy - 95, cx, cy + 95], fill=(70, 75, 90), width=3)
        x, y = cx + sx * 85, cy - sy * 85
        d.line([cx, cy, x, y], fill=(150, 155, 170), width=16); d.ellipse([x - 34, y - 34, x + 34, y + 34], fill=GOLD if hl == side else WHITE)
    return im

def osc(t, speed=1.6): return math.sin(t * speed * math.pi)

# ---------- video A: controls ----------
def a_hook(im, t, f):
    paste_center(im, drone_top(t, 230, yaw=math.sin(t) * 8), W / 2, 760, out_back(t / 0.5))
    pop(im, t, 0.2, 470, "FPV CONTROLS", T2, WHITE); pop(im, t, 0.5, 1090, "in 30 seconds", T3, GOLD)
def stick_scene(name, color, label, make_drone, stick):
    def draw(im, t, f):
        v = osc(max(0, t - 0.6)); lx, ly, rx, ry, hl = stick(v)
        pop(im, t, 0.0, 420, name, T2, color); pop(im, t, 0.3, 500, label, T3, GREY)
        paste_center(im, make_drone(t, v), W / 2, 800)
        paste_center(im, radio(lx, ly, rx, ry, hl), W / 2, 1150, 0.9)
    return draw
thr = stick_scene("THROTTLE", GREEN, "left stick up / down", lambda t, v: drone_side(t, 380, 0).transform(
    (580, 300), Image.AFFINE, (1, 0, 0, 0, 1, v * 70)), lambda v: (0, v, 0, 0, "L"))
yaw = stick_scene("YAW", CYAN, "left stick sideways: spin flat", lambda t, v: drone_top(t, 170, yaw=v * 70), lambda v: (v, 0, 0, 0, "L"))
pitch = stick_scene("PITCH", GOLD, "right stick forward: tip + fly forward", lambda t, v: drone_side(t, 380, max(0, v) * 25), lambda v: (0, 0, 0, max(0, v), "R"))
def roll_drone(t, v):
    im = Image.new("RGBA", (600, 300)); d = ImageDraw.Draw(im); cx, cy = 300, 150         # front view
    d.rounded_rectangle([cx - 200, cy - 12, cx + 200, cy + 12], 10, fill=FRAME); d.rounded_rectangle([cx - 60, cy - 50, cx + 60, cy - 8], 12, fill=(30, 34, 42))
    d.ellipse([cx - 22, cy - 45, cx + 22, cy - 8], fill=GOLD)
    for px in (cx - 180, cx + 180): d.ellipse([px - 90, cy - 44, px + 90, cy - 30], fill=(235, 235, 245, 170))
    return im.rotate(v * 30, resample=Image.BICUBIC)
roll = stick_scene("ROLL", RED, "right stick sideways: tilt left / right", roll_drone, lambda v: (0, 0, v, 0, "R"))
def a_acro(im, t, f):
    pop(im, t, 0.0, 450, "ACRO MODE", T2, RED)
    paste_center(im, drone_side(t, 360, 35), W / 2, 760)
    pop(im, t, 0.8, 1010, "no auto-level:", T3, WHITE); pop(im, t, 1.2, 1090, "it holds your angle", T3, WHITE)
    pop(im, t, 2.4, 1210, "learn in a simulator first", T3, GOLD)
def a_end(im, t, f):
    paste_center(im, drone_top(t, 200, yaw=t * 40), W / 2, 760, out_back(t / 0.4))
    pop(im, t, 0.3, 480, "STILL LOOK", T2, WHITE); pop(im, t, 0.6, 1080, "IMPOSSIBLE?", T2, GOLD)

# ---------- video B: 5 tips (with host) ----------
def tip_head(im, t, k, title, color=GOLD):
    pop(im, t, 0.0, 400, f"TIP #{k}", font("Black", 80), color); pop(im, t, 0.25, 510, title, T2, WHITE)
def b_hook(im, t, f):
    paste_center(im, drone_top(t, 200), W / 2, 860, out_back(t / 0.5))
    pop(im, t, 0.1, 450, "5 FPV TIPS", T1, WHITE); pop(im, t, 0.5, 570, "before your first flight", T3, GOLD)
def b_sim(im, t, f):
    tip_head(im, t, 1, "USE A SIMULATOR"); d = ImageDraw.Draw(im)
    sc = out_back((t - 0.4) / 0.4)
    if sc > 0:
        L = Image.new("RGBA", (560, 360)); dl = ImageDraw.Draw(L)
        dl.rounded_rectangle([0, 0, 559, 320], 24, fill=(30, 34, 44), outline=CYAN, width=8); dl.rectangle([240, 320, 320, 359], fill=(90, 95, 110))
        L.alpha_composite(drone_top(t, 90, yaw=t * 60), (100, 70)); paste_center(im, L, W / 2, 800, sc)
    pop(im, t, 1.2, 1080, "crashes cost $0", font("Black", 72), GREEN)
def b_props(im, t, f):
    tip_head(im, t, 2, "PROPS OFF INDOORS", RED)
    paste_center(im, drone_top(t, 170), W / 2, 820, out_back((t - 0.3) / 0.4))
    if t > 1.2:
        d = ImageDraw.Draw(im); p = clamp((t - 1.2) / 0.3)
        d.line([W / 2 - 230, 600, W / 2 - 230 + 460 * p, 600 + 440 * p], fill=RED, width=26)
        d.line([W / 2 + 230, 600, W / 2 + 230 - 460 * p, 600 + 440 * p], fill=RED, width=26)
    pop(im, t, 1.6, 1110, "spinning props cut deep", T3, WHITE)
def b_battery(im, t, f):
    tip_head(im, t, 3, "LIPO BATTERY CARE"); d = ImageDraw.Draw(im)
    lvl = 0.25 + 0.5 * out_cubic((t - 0.4) / 1.2)
    d.rounded_rectangle([W / 2 - 230, 650, W / 2 + 200, 900], 30, outline=WHITE, width=10)
    d.rounded_rectangle([W / 2 + 200, 730, W / 2 + 240, 820], 10, fill=WHITE)
    d.rounded_rectangle([W / 2 - 210, 670, W / 2 - 210 + 390 * lvl, 880], 20, fill=GREEN)
    pop(im, t, 1.0, 990, "store at ~3.8 V per cell", T3, WHITE)
    pop(im, t, 2.2, 1090, "never charge unattended", T3, RED)
def b_rules(im, t, f):
    tip_head(im, t, 4, "KNOW THE RULES (US)", CYAN)
    pop(im, t, 0.6, 720, "free TRUST test", T2, GREEN)
    pop(im, t, 1.6, 860, "over 250 g?", T2, WHITE); pop(im, t, 2.0, 970, "register it", T2, GOLD)
def eye(d, x, y, r):
    d.ellipse([x - r * 1.6, y - r, x + r * 1.6, y + r], fill=WHITE); d.ellipse([x - r * 0.6, y - r * 0.6, x + r * 0.6, y + r * 0.6], fill=(40, 90, 160))
def b_spotter(im, t, f):
    tip_head(im, t, 5, "GOGGLES = SPOTTER"); d = ImageDraw.Draw(im)
    if t > 0.5:
        d.rounded_rectangle([W / 2 - 260, 760, W / 2 - 20, 900], 50, fill=(40, 44, 56), outline=WHITE, width=6)     # goggles
        eye(d, W / 2 + 140, 830, 40)
        d.line([W / 2 + 70, 790, W / 2 + 300, 690], fill=GOLD, width=6)
        im.alpha_composite(drone_top(t, 60), (int(W / 2 + 270), 600))
    pop(im, t, 1.2, 1010, "someone must see the drone", T3, WHITE); pop(im, t, 1.6, 1090, "with their own eyes", T3, GOLD)
def b_end(im, t, f):
    pop(im, t, 0.0, 620, "SAVE THIS", T1, GOLD); pop(im, t, 0.4, 760, "for your first flight", T3, WHITE)
    paste_center(im, drone_top(t, 150, yaw=t * 50), W / 2, 1000, out_back((t - 0.6) / 0.4))

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "both"
    bg = ((10, 22, 40), (20, 60, 80))
    if which in ("both", "controls"):
        mo.render("09-fpv-controls", [
            (3, a_hook, "FPV drones look impossible to fly. Here's how the controls work, in thirty seconds."),
            (4, thr, "Left stick, up and down, is throttle. More throttle, more lift."),
            (4, yaw, "Left stick sideways is yaw. It spins the drone flat, like turning your head."),
            (4, pitch, "Right stick forward is pitch. The drone tips forward, and flies forward."),
            (4, roll, "Right stick sideways is roll. It tilts left or right."),
            (5, a_acro, "Most FPV pilots fly in acro mode. The drone doesn't level itself. It holds whatever angle you leave it at. That's why you learn in a simulator first."),
            (3, a_end, "Follow for more FPV tips. Still look impossible?")],
            bg, "FPV", "Mode 2 controller (the most common layout)", accent=(80, 210, 255))
    if which in ("both", "tips"):
        mo.render("10-fpv-5-tips", [
            (3, b_hook, "Five FPV tips every beginner needs, before their first flight."),
            (4, b_sim, "Tip one. Learn in a simulator. Crashing there costs nothing. Crashing a real drone costs parts."),
            (4, b_props, "Tip two. Take the props off when you work on your drone indoors. A spinning prop can cut you badly."),
            (4.5, b_battery, "Tip three. Store LiPo batteries at storage charge, about three point eight volts per cell. And never leave them charging alone."),
            (4.5, b_rules, "Tip four. In the US, every recreational pilot takes the free TRUST test, and drones over two hundred fifty grams must be registered."),
            (4.5, b_spotter, "Tip five. Flying with goggles? You need a spotter who can see the drone with their own eyes."),
            (3, b_end, "Save this for your first flight. Which tip was new to you?")],
            bg, "FPV TIPS", "US rules for recreational flying. Check faa.gov before you fly.", accent=(80, 210, 255),
            gestures=["wave", "point", "point", "point", "point", "point", "wave"])

"""An original flat-style cartoon host ("Max") that lip-syncs to the voice, blinks, sways, waves and points."""
import math
from PIL import Image, ImageDraw

SKIN, SKIN_D = (241, 194, 150), (214, 160, 118)
HAIR = (58, 40, 32)
HOODIE, HOODIE_D = (40, 170, 160), (28, 130, 122)
WHITE, INK, MOUTH, TONGUE = (255, 255, 255), (35, 30, 40), (120, 30, 40), (230, 110, 120)
CW, CH = 620, 720            # local canvas

def _arm(d, sx, sy, ang, bend, side):
    """Shoulder at (sx, sy); ang = upper-arm angle in degrees (0 = straight down, + = outward)."""
    a = math.radians(ang) * side; l1, l2 = 120, 110
    ex, ey = sx + math.sin(a) * l1, sy + math.cos(a) * l1
    b = a + math.radians(bend) * side
    hx, hy = ex + math.sin(b) * l2, ey + math.cos(b) * l2
    d.line([sx, sy, ex, ey], fill=HOODIE_D, width=46); d.line([ex, ey, hx, hy], fill=HOODIE_D, width=42)
    d.ellipse([ex - 23, ey - 23, ex + 23, ey + 23], fill=HOODIE_D)
    d.ellipse([hx - 28, hy - 28, hx + 28, hy + 28], fill=SKIN)

def draw(t, mouth, gesture="idle", look=(0.4, -0.3)):
    """mouth: 0..1 openness from the voice. gesture: idle | wave | point. Returns an RGBA image."""
    im = Image.new("RGBA", (CW, CH)); d = ImageDraw.Draw(im)
    bob = math.sin(t * 2.2) * 6
    cx, neck_y = 250, 330 + bob
    # arms behind body: left arm relaxed
    _arm(d, cx - 105, neck_y + 70, 12 + math.sin(t * 1.7) * 3, -10, -1)
    # right arm by gesture
    if gesture == "wave":
        _arm(d, cx + 105, neck_y + 70, 150, 25 + math.sin(t * 9) * 25, 1)
    elif gesture == "point":
        _arm(d, cx + 105, neck_y + 70, 140 + math.sin(t * 2) * 4, -15, 1)
    else:
        _arm(d, cx + 105, neck_y + 70, 14 + math.sin(t * 1.5 + 1) * 3, -12, 1)
    # body (hoodie)
    d.rounded_rectangle([cx - 135, neck_y + 40, cx + 135, CH + 40], 90, fill=HOODIE)
    d.polygon([(cx - 55, neck_y + 40), (cx + 55, neck_y + 40), (cx, neck_y + 110)], fill=HOODIE_D)   # collar
    d.line([cx - 30, neck_y + 80, cx - 38, neck_y + 170], fill=WHITE, width=7)                     # strings
    d.line([cx + 30, neck_y + 80, cx + 38, neck_y + 170], fill=WHITE, width=7)
    # neck + head
    d.rectangle([cx - 30, neck_y - 10, cx + 30, neck_y + 50], fill=SKIN_D)
    hy = neck_y - 112
    d.ellipse([cx - 128, hy - 24, cx - 92, hy + 26], fill=SKIN); d.ellipse([cx + 92, hy - 24, cx + 128, hy + 26], fill=SKIN)  # ears
    d.ellipse([cx - 115, hy - 130, cx + 115, hy + 130], fill=SKIN)
    # hair
    d.chord([cx - 122, hy - 145, cx + 122, hy + 60], 180, 360, fill=HAIR)
    d.ellipse([cx - 60, hy - 150, cx + 80, hy - 70], fill=HAIR)
    # eyes (blink ~every 3.4 s)
    blink = (t % 3.4) < 0.12
    lx, ly = look
    for ex in (cx - 45, cx + 45):
        ey = hy + 5
        if blink:
            d.line([ex - 24, ey, ex + 24, ey], fill=INK, width=7)
        else:
            d.ellipse([ex - 26, ey - 30, ex + 26, ey + 30], fill=WHITE)
            px, py = ex + lx * 10, ey + ly * 12
            d.ellipse([px - 13, py - 13, px + 13, py + 13], fill=INK)
            d.ellipse([px - 4, py - 9, px + 3, py - 2], fill=WHITE)
    brow = 8 * mouth + 4 * math.sin(t * 0.9)                                                      # brows lift with speech
    d.line([cx - 70, hy - 45 - brow, cx - 22, hy - 52 - brow], fill=HAIR, width=10)
    d.line([cx + 22, hy - 52 - brow, cx + 70, hy - 45 - brow], fill=HAIR, width=10)
    # cheeks + nose
    d.ellipse([cx - 92, hy + 40, cx - 58, hy + 62], fill=(240, 160, 150))
    d.ellipse([cx + 58, hy + 40, cx + 92, hy + 62], fill=(240, 160, 150))
    d.arc([cx - 14, hy + 10, cx + 14, hy + 40], 20, 160, fill=SKIN_D, width=6)
    # mouth
    my = hy + 72
    if mouth < 0.12:
        d.arc([cx - 36, my - 22, cx + 36, my + 14], 20, 160, fill=INK, width=7)                    # smile
    else:
        h = 10 + 46 * min(1.0, mouth); w = 34 + 12 * min(1.0, mouth)
        d.rounded_rectangle([cx - w, my - h / 2 + 6, cx + w, my + h / 2 + 6], int(min(w, h / 2)), fill=MOUTH)
        if h > 26: d.ellipse([cx - w * 0.6, my + h / 2 - 16, cx + w * 0.6, my + h / 2 + 6], fill=TONGUE)
        d.rectangle([cx - w + 8, my - h / 2 + 6, cx + w - 8, my - h / 2 + 14], fill=WHITE)          # teeth
    return im

def envelope(audio, sr=24000, fps=30):
    """Per-frame mouth openness (0..1) from a voice clip."""
    import numpy as np
    n = int(sr / fps); frames = max(1, len(audio) // n)
    rms = np.array([np.sqrt(np.mean(audio[i * n:(i + 1) * n] ** 2)) for i in range(frames)])
    if rms.max() > 0: rms = rms / np.percentile(rms, 95)
    return np.clip((rms - 0.15) * 1.4, 0, 1)

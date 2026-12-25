"""Motion-graphics layer for Shorts: moving background, particles, pop-in text, word-by-word captions,
progress bar, slow zoom, whoosh sound effects. Reuses voice + music from make_shorts."""
import math, os, random, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import make_shorts as ms
from make_shorts import W, H, FPS, font

def clamp(x): return max(0.0, min(1.0, x))
def out_back(x, k=1.70158):
    x = clamp(x) - 1; return 1 + (k + 1) * x ** 3 + k * x ** 2
def out_cubic(x): return 1 - (1 - clamp(x)) ** 3

# ---------- background ----------
def make_bg(c1, c2):
    """Tall diagonal gradient; each frame shows a slowly moving window of it."""
    g = np.linspace(0, 1, H * 2)[:, None, None]
    img = (np.array(c1)[None, None, :] * (1 - g) + np.array(c2)[None, None, :] * g)
    img = np.repeat(img, W, axis=1).astype(np.uint8)
    return Image.fromarray(img, "RGB")

random.seed(7)
PARTICLES = [(random.uniform(0, W), random.uniform(0, H), random.uniform(3, 9), random.uniform(20, 70), random.uniform(0, 6.28))
             for _ in range(45)]

def background(bg, t):
    off = int((math.sin(t * 0.25) * 0.5 + 0.5) * H * 0.9)
    im = bg.crop((0, off, W, off + H)).convert("RGBA")
    ov = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(ov)
    for x, y, r, sp, ph in PARTICLES:
        yy = (y - t * sp) % H; xx = x + math.sin(t * 0.8 + ph) * 25
        a = int(40 + 30 * math.sin(t * 2 + ph))
        d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=(255, 255, 255, a))
    return Image.alpha_composite(im, ov)

# ---------- pop-in text ----------
_cache = {}
def text_layer(text, f, color, stroke=0):
    key = (text, f.path, f.size, color, stroke)
    if key not in _cache:
        d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
        l, t0, r, b = d0.textbbox((0, 0), text, font=f, stroke_width=stroke)
        layer = Image.new("RGBA", (r - l + 20, b - t0 + 20))
        ImageDraw.Draw(layer).text((10 - l, 10 - t0), text, font=f, fill=color, stroke_width=stroke, stroke_fill=(0, 0, 0))
        _cache[key] = layer
    return _cache[key]

def paste_center(im, layer, cx, cy, scale=1.0, alpha=1.0, angle=0):
    if scale <= 0.01 or alpha <= 0.01: return
    L = layer
    if scale != 1.0: L = L.resize((max(1, int(L.width * scale)), max(1, int(L.height * scale))), Image.BILINEAR)
    if angle: L = L.rotate(angle, expand=True, resample=Image.BICUBIC)
    if alpha < 1.0:
        a = L.getchannel("A").point(lambda v: int(v * alpha)); L = L.copy(); L.putalpha(a)
    im.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2)))

_SCENE_T0 = 0.0; POP_TIMES = set()                    # filled while rendering -> pop sound effects
def pop(im, t, start, y, text, f, color, x=W / 2, stroke=0):
    """Text that springs in at `start` seconds (scene-local), centred at (x, y)."""
    p = (t - start) / 0.35
    if p <= 0: return
    POP_TIMES.add(round(_SCENE_T0 + max(0.0, start), 3))
    paste_center(im, text_layer(text, f, color, stroke), x, y, out_back(p), clamp(p * 2.5))

# ---------- captions ----------
def word_times(text, start, dur):
    words = text.split(); w = [len(x) + 1 + (4 if x[-1] in ",.?!" else 0) for x in words]
    tot = sum(w); out = []; acc = start
    for word, k in zip(words, w):
        out.append((word, acc, acc + dur * k / tot)); acc += dur * k / tot
    return out

CAP = font("Black", 66)
def captions(im, t, timing, y=1390, cx=W / 2, per=3, maxw=W - 60):
    if not timing: return
    idx = next((i for i, (_, a, b) in enumerate(timing) if a <= t < b), None)
    if idx is None: return
    c0 = idx - idx % per; chunk = timing[c0:c0 + per]
    layers = [text_layer(wd.upper(), CAP, (255, 214, 64) if i + c0 == idx else (255, 255, 255), stroke=7) for i, (wd, _, _) in enumerate(chunk)]
    total = sum(L.width for L in layers) + 14 * (len(layers) - 1)
    if total > maxw:                                     # too wide: show only the current word
        layers = [layers[idx - c0]]; c0 = idx; total = layers[0].width
    x = cx - total / 2
    a0 = timing[idx][1]
    for i, L in enumerate(layers):
        s = (1.12 + 0.22 * (1 - clamp((t - a0) / 0.14))) if i + c0 == idx else 1.0     # current word bounces in
        paste_center(im, L, x + L.width / 2, y, s); x += L.width + 14

# ---------- render ----------
def whooshes(secs, starts, sr=44100):
    out = np.zeros(int(sr * secs)); rng = np.random.default_rng(1)
    for s in starts:
        n = int(0.35 * sr); i = int(s * sr)
        if i >= len(out): continue
        noise = rng.standard_normal(n); env = np.sin(np.linspace(0, np.pi, n)) ** 2
        k = 40; sm = np.convolve(noise, np.ones(k) / k, mode="same")     # low-pass = softer "whoosh"
        j = min(len(out), i + n); out[i:j] += (sm * env)[: j - i] * 0.5
    return out

def pops(secs, times, sr=44100):
    """Short bubbly 'pop' for each element that appears."""
    out = np.zeros(int(sr * secs)); n = int(0.09 * sr); tt = np.arange(n) / sr
    f = 950 * np.exp(-tt * 18) + 250; ph = 2 * np.pi * np.cumsum(f) / sr
    snd = np.sin(ph) * np.exp(-tt * 45)
    for s0 in sorted(times):
        i = int(s0 * sr)
        if i >= len(out): continue
        j = min(len(out), i + n); out[i:j] += snd[: j - i]
    return out

MOUTH = 0.0                                               # story mode: Max's mouth openness for the current frame

def render(name, scenes, bg_colors, tag, footer, accent=(255, 196, 61), gestures=None, story=False):
    """scenes: (min_seconds, draw(im, t, f), narration). draw gets an RGBA frame and scene-local time."""
    os.makedirs("out", exist_ok=True)
    voice = [ms.speak(text)[0] for _, _, text in scenes]
    durs = [max(sec, len(a) / 24000 + 0.45) for (sec, _, _), a in zip(scenes, voice)]
    starts = [sum(durs[:i]) for i in range(len(durs))]; total = sum(durs)
    timing = [word_times(text, 0.12, len(a) / 24000) for (_, _, text), a in zip(scenes, voice)]
    if gestures or story:                                 # cartoon host: per-frame mouth from each line's loudness
        import host
        mouths = [host.envelope(a) for a in voice]
    bg = make_bg(*bg_colors); tagL = text_layer(tag, font("Black", 40), accent); foot = font("SemiBold", 32)
    global _SCENE_T0, MOUTH; POP_TIMES.clear(); silent = f"out/{name}.silent.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", silent],
                         stdin=subprocess.PIPE)
    for k in range(int(total * FPS)):
        t = k / FPS; i = max(j for j in range(len(starts)) if starts[j] <= t); lt = t - starts[i]; _SCENE_T0 = starts[i]
        im = background(bg, t)
        if gestures and gestures[i]:                       # gesture None = full-screen scene without the host
            layer = Image.new("RGBA", (W, H)); scenes[i][1](layer, lt, lt / durs[i])
            k = 0.72; small = layer.resize((int(W * k), int(H * k)), Image.BILINEAR)
            im.alpha_composite(small, (int(540 - 540 * k), int(300 - 300 * k)))
            fi = int((lt - 0.12) * FPS); m = mouths[i][fi] if 0 <= fi < len(mouths[i]) else 0.0
            hostim = host.draw(t, float(m), gestures[i]); hs = 0.78
            hostim = hostim.resize((int(hostim.width * hs), int(hostim.height * hs)), Image.BILINEAR)
            im.alpha_composite(hostim, (0, 1500 - hostim.height))
            captions(im, lt, timing[i], y=1150, cx=730, per=2, maxw=600)
        else:
            if story:                                       # scenes draw Max themselves, lip-synced via MOUTH
                fi = int((lt - 0.12) * FPS); MOUTH = float(mouths[i][fi]) if 0 <= fi < len(mouths[i]) else 0.0
            scenes[i][1](im, lt, lt / durs[i])
            captions(im, lt, timing[i])
        paste_center(im, tagL, W / 2, 250)
        for q, ln in enumerate(footer.split("\n")):
            L = text_layer(ln, foot, (200, 205, 215)); paste_center(im, L, W / 2, (1560 if gestures else 1520) + 42 * q, alpha=0.8)
        z = 1 + 0.035 * clamp(lt / durs[i])                                                 # slow zoom per scene
        if i > 0: z += 0.07 * (1 - out_cubic(lt / 0.25))                                    # zoom "punch" on each cut
        fr = im.convert("RGB")
        if z > 1.001:
            cw, ch = W / z, H / z; fr = fr.crop(((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2)).resize((W, H), Image.BILINEAR)
        if i > 0 and lt < 0.15:                                                             # quick white flash on each cut
            fr = Image.blend(fr, Image.new("RGB", (W, H), (255, 255, 255)), 0.45 * (1 - lt / 0.15))
        ImageDraw.Draw(fr).rectangle([0, 0, W * t / total, 14], fill=accent)            # progress bar
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
    # audio: music bed + voice (via make_shorts.mix) + whooshes
    tmp = f"out/{name}.tmp.wav"; ms.mix(tmp, total, starts, voice)
    with wave.open(tmp) as w: base = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32767
    wh = whooshes(total, starts[1:]); n = min(len(base), len(wh)); pp = pops(total, POP_TIMES); n = min(n, len(pp)); mixed = base[:n] + wh[:n] * 0.35 + pp[:n] * 0.22
    mixed = (mixed / np.abs(mixed).max() * 0.89 * 32767).astype(np.int16)
    audio = f"out/{name}.wav"
    with wave.open(audio, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100); w.writeframes(mixed.tobytes())
    os.remove(tmp)
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", silent, "-i", audio, "-c:v", "copy",
                        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-c:a", "aac", "-b:a", "160k",
                        "-shortest", "-movflags", "+faststart", f"out/{name}.mp4"])
    os.remove(silent)
    print(name, f"{total:.1f}s", "ok" if p.returncode == 0 and r.returncode == 0 else "FAILED")

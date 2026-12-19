"""Render vertical money-math Shorts with narration (1080x1920, 30 fps) with PIL + ffmpeg, plus an original synth music bed."""
import math, subprocess, sys, wave, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
F = "/usr/share/fonts/opentype/inter/"
def font(w, s): return ImageFont.truetype(F + f"Inter-{w}.otf", s)
BG, WHITE, GREY = (14, 16, 22), (245, 246, 250), (150, 156, 170)
RED, GREEN, GOLD = (255, 84, 89), (46, 214, 125), (255, 196, 61)

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3

def center(d, y, text, f, fill):
    w = d.textlength(text, font=f); d.text(((W - w) / 2, y), text, font=f, fill=fill)

def lines(d, y, rows):
    """rows: list of (text, font, color, gap_after)"""
    y += 140
    for text, f, c, gap in rows:
        center(d, y, text, f, c); y += f.size + gap
    return y

def bar(d, y, frac, color, label=None):
    x0, x1 = 140, W - 140; y += 140
    d.rounded_rectangle([x0, y, x1, y + 46], 23, fill=(40, 44, 56))
    if frac > 0.01: d.rounded_rectangle([x0, y, x0 + (x1 - x0) * frac, y + 46], 23, fill=color)
    if label: center(d, y + 62, label, font("SemiBold", 40), GREY)

def frame_base(tag):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    center(d, 250, tag, font("Bold", 38), GOLD)
    return im, d

def money(x): return f"${x:,.0f}"

VOICE = os.environ.get("VOICE", "af_heart")      # Kokoro voice; "none" = music only
MODEL = os.environ.get("KOKORO_DIR", "model")
_tts = None
def speak(text):
    """Narration as float32 mono at 24 kHz (Kokoro, Apache-2.0, runs locally)."""
    global _tts
    if _tts is None:
        from kokoro_onnx import Kokoro
        _tts = Kokoro(f"{MODEL}/kokoro-v1.0.onnx", f"{MODEL}/voices-v1.0.bin")
    a, sr = _tts.create(text, voice=VOICE, speed=1.08, lang="en-us")
    return np.asarray(a, dtype=np.float32), sr

def render(name, tag, scenes, footer):
    """scenes: list of (min_seconds, draw(d, t, local_frac), narration). Each scene lasts at least as long as its line."""
    os.makedirs("out", exist_ok=True)
    lines_audio = []
    if VOICE != "none":
        for sec, _, text in scenes:
            a, sr = speak(text); lines_audio.append(a)
        scenes = [(max(sec, len(a) / 24000 + 0.45), draw, text) for (sec, draw, text), a in zip(scenes, lines_audio)]
    scenes = [(sec, draw) for sec, draw, _ in scenes]
    total = sum(s for s, _ in scenes); n = int(total * FPS)
    starts = [sum(s for s, _ in scenes[:i]) for i in range(len(scenes))]
    audio = f"out/{name}.wav"; mix(audio, total, starts, lines_audio)
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-i", audio, "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                          "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", f"out/{name}.mp4"], stdin=subprocess.PIPE)
    for k in range(n):
        t = k / FPS; acc = 0
        for sec, draw in scenes:
            if t < acc + sec or (sec, draw) == scenes[-1]:
                im, d = frame_base(tag); draw(d, t - acc, (t - acc) / sec)
                for k, ln in enumerate(footer.split("\n")): center(d, 1500 + 46 * k, ln, font("SemiBold", 34), GREY)
                break
            acc += sec
        p.stdin.write(im.tobytes())
        if k == int(1.5 * FPS): im.save(f"out/{name}-cover.png")
    p.stdin.close(); p.wait()
    print(name, f"{total:.1f}s", "ok" if p.returncode == 0 else "FAILED")

def mix(path, secs, starts, voice):
    """Music bed (ducked under narration) plus each scene's line, 44.1 kHz mono."""
    sr = 44100; bed = music(secs, starts[1:]); out = bed * (0.28 if voice else 1.0)
    for st, a in zip(starts, voice):
        up = np.interp(np.arange(int(len(a) * sr / 24000)) * 24000 / sr, np.arange(len(a)), a)
        i = int((st + 0.12) * sr); j = min(len(out), i + len(up)); out[i:j] += up[: j - i] * 0.95
    out = (out / max(1e-9, np.abs(out).max()) * 0.89 * 32767).astype(np.int16)
    with wave.open(path, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(out.tobytes())

def music(secs, hits):
    """Original ambient pad (I-V-vi-IV in C) with a soft pulse and a chime on each scene change."""
    sr = 44100; t = np.arange(int(sr * secs)) / sr; out = np.zeros_like(t)
    chords = [[261.6, 329.6, 392.0], [196.0, 246.9, 293.7], [220.0, 261.6, 329.6], [174.6, 220.0, 261.6]]
    bar_len = 2.0
    for i, ch in enumerate(chords * int(secs / (bar_len * 4) + 2)):
        s = i * bar_len
        if s >= secs: break
        m = (t >= s) & (t < s + bar_len + 0.5); tt = t[m] - s
        env = np.minimum(1, tt / 0.4) * np.exp(-tt * 0.6)
        for f in ch: out[m] += 0.06 * env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt))
        out[m] += 0.08 * env * np.sin(2 * np.pi * ch[0] / 2 * tt)
    beat = 60 / 100
    for b in np.arange(0, secs, beat):
        m = (t >= b) & (t < b + 0.15); tt = t[m] - b
        out[m] += 0.05 * np.exp(-tt * 30) * np.sin(2 * np.pi * 70 * tt)
    for h in hits:
        m = (t >= h) & (t < h + 1.2); tt = t[m] - h
        out[m] += 0.07 * np.exp(-tt * 4) * (np.sin(2 * np.pi * 1046.5 * tt) + 0.5 * np.sin(2 * np.pi * 1568 * tt))
    fade = np.minimum(1, np.minimum(t / 0.05, (secs - t) / 0.4)); out *= fade
    return out / max(1e-9, np.abs(out).max()) * 0.6

# ---------- numbers (checked in calc.py) ----------
def min_payoff(b, apr):
    r = apr / 1200; m = 0; tot = 0.0
    while b > 0.005:
        i = b * r; p = min(max(25, i + 0.01 * b), b + i); b = b + i - p; tot += i; m += 1
    return m, tot
def fixed(b, apr, p):
    r = apr / 1200; m = 0; tot = 0.0
    while b > 0.005:
        i = b * r; q = min(p, b + i); b = b + i - q; tot += i; m += 1
    return m, tot
def fv(pm, yrs, rate=0.07):
    i = rate / 12; n = yrs * 12; return pm * ((1 + i) ** n - 1) / i
def yrs(m):
    y, mo = divmod(m, 12); return f"{y} years {mo} months" if mo else f"{y} years"

B = font("Black", 120); BIG = font("Black", 170); M = font("Bold", 64); S = font("SemiBold", 48); XS = font("SemiBold", 38)

# ---------- Short 1: credit card minimum ----------
mm, mi = min_payoff(5000, 24); f150, i150 = fixed(5000, 24, 150); f250, i250 = fixed(5000, 24, 250)
def s1_hook(d, t, f):
    lines(d, 560, [("$5,000", BIG, WHITE, 30), ("on a credit card.", M, WHITE, 30), ("24% interest.", M, RED, 90),
                   ("You pay only", S, GREY, 16), ("the minimum.", S, GREY, 16), ("How long until it's gone?", S, WHITE, 0)])
def s1_min(d, t, f):
    e = ease(f / 0.6)
    lines(d, 520, [("Paying the minimum:", M, GREY, 40), (f"{mm * e / 12:.1f} years", BIG, RED, 40),
                   (f"Interest: {money(mi * e)}", M, WHITE, 60)])
    bar(d, 1080, e * 0.98, RED, f"You pay back {money(5000 + mi)} for $5,000")
def s1_150(d, t, f):
    e = ease(f / 0.6)
    lines(d, 470, [("Same card. But keep paying", S, GREY, 14), ("$150 every month", M, GOLD, 14),
                   ("even when the minimum drops:", S, GREY, 50),
                   (f"{f150 * e / 12:.1f} years", BIG, GOLD, 40), (f"Interest: {money(i150 * e)}", M, WHITE, 0)])
    bar(d, 1160, e * f150 / mm, GOLD)
def s1_250(d, t, f):
    e = ease(f / 0.6)
    lines(d, 520, [("Pay $250 a month:", M, GREY, 40), (f"{f250 * e / 12:.1f} years", BIG, GREEN, 40),
                   (f"Interest: {money(i250 * e)}", M, WHITE, 0)])
    bar(d, 1080, e * f250 / mm, GREEN, f"You save {money(mi - i250)} in interest")
def s1_end(d, t, f):
    lines(d, 600, [("The minimum keeps you", M, WHITE, 14), ("paying for decades.", M, RED, 70),
                   ("Pick a fixed payment", S, GREY, 14), ("and never lower it.", S, GREY, 70),
                   ("So... how long does $5,000 take?", XS, GOLD, 0)])

# ---------- Short 2: $5 a day ----------
pm = 5 * 365 / 12
def s2_hook(d, t, f):
    lines(d, 600, [("What if you saved", M, WHITE, 20), ("$5 a day?", BIG, GREEN, 50),
                   ("One coffee. One snack.", S, GREY, 16), ("Here's where it goes.", S, WHITE, 0)])
def s2_year(y):
    def draw(d, t, f):
        e = ease(f / 0.6); v = fv(pm, y)
        lines(d, 520, [(f"After {y} years", M, GREY, 40), (money(v * e), BIG, GREEN, 40),
                       (f"You put in {money(pm * 12 * y)}", S, WHITE, 0)])
        bar(d, 1050, e * v / fv(pm, 40), GREEN, "the rest is growth")
    return draw
def s2_end(d, t, f):
    lines(d, 560, [("$5 a day for 40 years:", M, WHITE, 30), (money(fv(pm, 40)), BIG, GREEN, 60),
                   ("Time does most of the work.", S, GREY, 16), ("Start with whatever you can.", S, GREY, 70),
                   ("So... what if you saved $5 a day?", XS, GOLD, 0)])

# ---------- Short 3: $20 subscription ----------
def s3_hook(d, t, f):
    lines(d, 600, [("That $20 a month", M, WHITE, 20), ("subscription", M, WHITE, 40),
                   ("isn't $20.", BIG, RED, 50), ("Here's the real price.", S, GREY, 0)])
def s3_cost(y):
    def draw(d, t, f):
        e = ease(f / 0.6)
        lines(d, 520, [(f"In {y} years you pay", M, GREY, 40), (money(20 * 12 * y * e), BIG, RED, 40),
                       (f"Invested instead: {money(fv(20, y) * e)}", M, GREEN, 0)])
        bar(d, 1050, e * fv(20, y) / fv(20, 30), GREEN)
    return draw
def s3_end(d, t, f):
    lines(d, 520, [("3 forgotten subscriptions", M, WHITE, 14), ("= $60 a month.", M, RED, 40),
                   ("Invested for 30 years:", S, GREY, 20),
                   (f"{money(fv(60, 30))}", BIG, GREEN, 70),
                   ("Check your statement today.", S, GREY, 70),
                   ("So... is it really $20?", XS, GOLD, 0)])

if __name__ == "__main__":
    note1 = "24% APR, minimum = interest + 1% (at least $25)"
    note2 = "Invested at 7% a year. Returns not guaranteed."
    render("01-credit-card-minimum", "MONEY MATH", [
        (3.5, s1_hook, "Five thousand dollars on a credit card, at twenty-four percent interest. You only pay the minimum. How long until it's gone?"),
        (5, s1_min, "Nineteen and a half years. And almost nine thousand dollars in interest."),
        (5.5, s1_150, "Now keep paying a hundred and fifty dollars every month, even when the minimum drops. Four point seven years, and about thirty-three hundred in interest."),
        (5, s1_250, "Pay two hundred and fifty a month, and it's gone in just over two years. You save over seven thousand dollars."),
        (4, s1_end, "The minimum keeps you paying for decades. Pick a fixed payment, and never lower it. So, how long does five thousand dollars take?")], note1)
    render("02-five-dollars-a-day", "MONEY MATH", [
        (3, s2_hook, "What if you saved five dollars a day? One coffee. One snack. Here's where it goes."),
        (3.5, s2_year(10), "After ten years, about twenty-six thousand dollars."),
        (3.5, s2_year(20), "After twenty years, seventy-nine thousand."),
        (3.5, s2_year(30), "After thirty, a hundred and eighty-five thousand. You only put in about fifty-five."),
        (4.5, s2_end, "Keep going for forty years, and it's almost four hundred thousand dollars. That's at seven percent a year, which isn't guaranteed. So, what if you saved five dollars a day?")], note2)
    render("03-twenty-dollar-subscription", "MONEY MATH", [
        (3, s3_hook, "That twenty dollar a month subscription isn't twenty dollars. Here's the real price."),
        (4, s3_cost(10), "In ten years, you pay twenty-four hundred dollars. Invested instead, almost thirty-five hundred."),
        (4, s3_cost(20), "In twenty years, forty-eight hundred. Invested, over ten thousand."),
        (4, s3_cost(30), "In thirty years, seventy-two hundred. Invested, over twenty-four thousand."),
        (5, s3_end, "Three forgotten subscriptions is sixty dollars a month. Invested for thirty years, that's seventy-three thousand dollars. Check your statement today. So, is it really twenty dollars?")], note2)
    print("check:", mm, round(mi), f150, round(i150), f250, round(i250), round(fv(pm, 40)), round(fv(60, 30)))

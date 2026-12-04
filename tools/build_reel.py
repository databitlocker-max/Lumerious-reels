#!/usr/bin/env python3
"""Build a Lumerious reel from a Gemini clip + a spec.json, using the locked house style.

Usage:
    python3 tools/build_reel.py reels/<id_slug>/spec.json

The spec holds only what changes per reel (source clip, hook, lesson lines, cover moment).
Everything else (fonts, sizes, colours, positions, timing, grade, slow-down, cover ending)
is fixed here so every reel looks the same. See STYLE_GUIDE.md before changing any constant.
"""
import json, os, subprocess, sys, tempfile, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, "brand/fonts/Lora-Variable.ttf")
FONT_I = os.path.join(ROOT, "brand/fonts/Lora-Italic-Variable.ttf")

# ---------------- LOCKED HOUSE STYLE ----------------
W, H, FPS = 1080, 1920, 30
SLOW = 1.5                 # Gemini clip plays at 2/3 speed (natural, unhurried pace)
SHIFT = 440                # picture moved down: frees the top for text, frames out the Gemini mark
WHITE = (255, 250, 242, 255)          # warm white (hook sentence)
SOFT = (240, 233, 222, 240)           # softer warm white (payoff sentence)
AMBER = (255, 198, 112, 255)          # lamp amber accent (italic key phrases)
SIG_COLOR = (255, 236, 205, 215)
HOOK_SIZE, A_SIZE, B_SIZE, SIG_SIZE = 94, 50, 44, 24
WEIGHTS = {"Medium": 500, "SemiBold": 600}
HOOK_Y = (290, 402)        # cover / opening hook lines
HOOK_SIG_Y = 560
A_Y0, A_STEP = 220, 64     # lesson sentence A
B_GAP, B_STEP = 24, 58     # lesson sentence B
SIG_GAP = 16
HOOK_OUT = 1.4             # opening hook fades out 1.4–1.8s
A_IN, A_STAGGER = 1.9, 0.25
B_DELAY, B_STAGGER = 0.65, 0.2
FADE_IN = 0.9
COVER_LEN, XFADE = 1.2, 0.7
# ----------------------------------------------------


def run(cmd):
    print("+", " ".join(cmd)[:200], "...")
    subprocess.run(cmd, check=True)


def font(path, size, weight):
    f = ImageFont.truetype(path, size)
    f.set_variation_by_axes([WEIGHTS[weight]])
    return f


def text_line(segs, size, weight, color=WHITE, spacing=0):
    """segs = [[text, accent(0/1)], ...] -> RGBA strip W wide, centred, soft shadow."""
    fonts = [font(FONT_I if acc else FONT, size, weight) for _, acc in segs]
    total = sum(f.getlength(t) + spacing * len(t) for (t, _), f in zip(segs, fonts)) - spacing
    pad = 26
    im = Image.new("RGBA", (W, int(size * 1.55) + 2 * pad), (0, 0, 0, 0))
    sh = im.copy()
    ds, dt = ImageDraw.Draw(sh), ImageDraw.Draw(im)
    x = (W - total) / 2
    for (t, acc), f in zip(segs, fonts):
        for ch in t:
            ds.text((x + 1, pad + 3), ch, font=f, fill=(0, 0, 0, 235))
            dt.text((x, pad), ch, font=f, fill=AMBER if acc else color)
            x += f.getlength(ch) + spacing
    return Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), im)


def gradient():
    g = Image.new("L", (1, H))
    for y in range(H):
        g.putpixel((0, y), int(175 * max(0, 1 - y / 820) ** 1.2))
    return Image.merge("RGBA", [Image.new("L", (W, H), 0)] * 3 + [g.resize((W, H))])


def build(spec_path):
    spec = json.load(open(spec_path))
    global SHIFT
    SHIFT = int(spec.get("shift", 440))  # allowed 300-520 (300 approved by owner 4 Dec 2026): lower the picture if her head rises into the text
    assert 300 <= SHIFT <= 520, "shift must stay between 300 and 520"
    outdir = os.path.dirname(os.path.abspath(spec_path))
    src = spec["source"] if os.path.isabs(spec["source"]) else os.path.join(outdir, spec["source"])
    tmp = tempfile.mkdtemp(prefix="reel_")
    P = lambda n: os.path.join(tmp, n)

    # ---- text layers
    layers = []  # (file, y, fade_in_start, fade_out_start, fade_out_dur)
    sig = text_line([["— LUMERIOUS", 0]], SIG_SIZE, "SemiBold", SIG_COLOR, spacing=5)
    sig.save(P("sig.png"))
    for i, segs in enumerate(spec["hook"]):
        text_line(segs, HOOK_SIZE, "SemiBold").save(P(f"hook{i}.png"))

    dur_src = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                              "-of", "csv=p=0", src]).decode())
    MAIN = round(min(dur_src * SLOW, 18.0) - 0.04, 1)  # 10s Gemini clip -> 15.0s
    LESSON_OUT = MAIN - 1.3

    for i in range(len(spec["hook"])):
        layers.append((P(f"hook{i}.png"), HOOK_Y[i], None, HOOK_OUT, 0.4))
    layers.append((P("sig.png"), HOOK_SIG_Y, None, HOOK_OUT, 0.4))
    y = A_Y0
    for i, segs in enumerate(spec["lesson_a"]):
        text_line(segs, A_SIZE, "Medium").save(P(f"a{i}.png"))
        layers.append((P(f"a{i}.png"), y, A_IN + A_STAGGER * i, LESSON_OUT, 0.55)); y += A_STEP
    y += B_GAP
    b_in = A_IN + A_STAGGER * (len(spec["lesson_a"]) - 1) + B_DELAY
    for i, segs in enumerate(spec["lesson_b"]):
        text_line(segs, B_SIZE, "Medium", SOFT).save(P(f"b{i}.png"))
        layers.append((P(f"b{i}.png"), y, b_in + B_STAGGER * i, LESSON_OUT, 0.55)); y += B_STEP
    layers.append((P("sig.png"), y + SIG_GAP, b_in + B_STAGGER * len(spec["lesson_b"]) + 0.2, LESSON_OUT, 0.55))
    gradient().save(P("grad.png"))

    # ---- cover frame (also the thumbnail; sits at the end of the reel)
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(spec["cover_time"]), "-i", src, "-frames:v", "1", P("coversrc.png")])
    c = Image.open(P("coversrc.png")).convert("RGB")
    zoom = spec.get("cover_zoom", 1.2)
    cw, ch = int(W * zoom), int(H * zoom)
    c = c.resize((cw, ch), Image.LANCZOS)
    cx = int((cw - W) * spec.get("cover_x", 0.5))
    c = c.crop((cx, 0, cx + W, ch))
    cov = Image.new("RGB", (W, H))
    cov.paste(c.crop((0, 0, W, 70)).resize((W, SHIFT), Image.BICUBIC).filter(ImageFilter.GaussianBlur(28)), (0, 0))
    cov.paste(c.crop((0, 0, W, H - SHIFT)), (0, SHIFT))
    cov = Image.alpha_composite(ImageEnhance.Contrast(cov).enhance(1.05).convert("RGBA"), Image.open(P("grad.png")))
    for i in range(len(spec["hook"])):
        l = Image.open(P(f"hook{i}.png")); cov.alpha_composite(l, (0, HOOK_Y[i]))
    cov.alpha_composite(sig, (0, HOOK_SIG_Y))
    cov.convert("RGB").save(os.path.join(outdir, "cover.png"))
    cov.convert("RGB").save(P("cover.png"))

    # ---- pass 1: slow + interpolate + upscale + grade + reframe
    run(["ffmpeg", "-v", "error", "-y", "-i", src, "-i", P("grad.png"), "-filter_complex",
         f"[0:v]setpts={SLOW}*PTS,minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none,"
         f"scale={W}:{H}:flags=lanczos,unsharp=5:5:0.45:3:3:0,eq=contrast=1.04:saturation=1.06:gamma=0.98,split[m1][m2];"
         f"[m1]crop={W}:{H - SHIFT}:0:0[body];[m2]crop={W}:70:0:0,scale={W}:{SHIFT},gblur=sigma=28[top];"
         f"[top][body]vstack,vignette=angle=PI/5,setsar=1[b];[b][1]overlay,format=yuv420p[v];"
         f"[0:a]atempo={1 / SLOW:.4f},aresample=48000[a]",
         "-map", "[v]", "-map", "[a]", "-t", str(MAIN), "-r", str(FPS), "-c:v", "libx264", "-preset", "slow",
         "-crf", "14", "-c:a", "pcm_s16le", P("main.mov")])

    # ---- pass 2: text, cover ending, audio
    inputs = ["-i", P("main.mov"), "-loop", "1", "-framerate", str(FPS), "-t", str(COVER_LEN), "-i", P("cover.png")]
    fc = [f"[0:v]fps={FPS},settb=1/{FPS},format=yuv420p,setsar=1[s0]"]
    prev = "s0"
    for k, (f, y, tin, tout, dout) in enumerate(layers):
        idx = k + 2
        inputs += ["-loop", "1", "-framerate", str(FPS), "-t", str(MAIN), "-i", f]
        chain = "format=rgba"
        if tin is not None:
            chain += f",fade=in:st={tin}:d={FADE_IN}:alpha=1"
            yexpr = f"{y}+12*max(0\\,1-(t-{tin})/{FADE_IN})"
        else:
            yexpr = str(y)
        chain += f",fade=out:st={tout}:d={dout}:alpha=1"
        fc.append(f"[{idx}]{chain}[l{k}];[{prev}][l{k}]overlay=x=0:y='{yexpr}':eval=frame[s{k + 1}]")
        prev = f"s{k + 1}"
    total = MAIN + COVER_LEN - XFADE
    fc.append(f"[1]scale={int(W * 1.1)}:{int(H * 1.1)},zoompan=z='1.0+0.02*on/{int(COVER_LEN * FPS)}':"
              f"x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{H}:fps={FPS},format=yuv420p,setsar=1,settb=1/{FPS}[c]")
    fc.append(f"[{prev}]format=yuv420p[mt];[mt][c]xfade=transition=fade:duration={XFADE}:offset={MAIN - XFADE},format=yuv420p[v]")
    fc.append(f"[0:a]asplit[a1][a2];[a1]atrim=0:{MAIN},asetpts=PTS-STARTPTS[full];"
              f"[a2]atrim={MAIN - 2.6}:{MAIN - 2.6 + COVER_LEN},asetpts=PTS-STARTPTS[tail];"
              f"[full][tail]acrossfade=d={XFADE},loudnorm=I=-16:TP=-1.5:LRA=11,afade=in:st=0:d=0.15,"
              f"afade=out:st={total - 0.3}:d=0.3,aresample=48000[a]")
    out = os.path.join(outdir, f"{spec['id']}_{spec['slug']}.mp4")
    run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
         "-t", f"{total}", "-r", str(FPS), "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-profile:v", "high",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", P("out.mp4")])
    shutil.move(P("out.mp4"), out)
    thumb_ms = int((total - 0.3) * 1000)
    print(json.dumps({"video": out, "cover": os.path.join(outdir, "cover.png"),
                      "duration": total, "thumbnail_offset_ms": thumb_ms}))
    shutil.rmtree(tmp)


if __name__ == "__main__":
    build(sys.argv[1])

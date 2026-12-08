#!/usr/bin/env python3
"""v2 TEST template (not yet approved as the house style): a 2-clip story reel.

    python3 tools/build_reel_v2.py reels/<id_slug>/spec_v2.json

Hook on the moving opening, inner-voice captions one at a time in the lower third,
optional voiceover track, and a final card = hook + share line (also the thumbnail).
Reuses the v1 fonts, colours, signature and grade from build_reel.py.
"""
import json, os, subprocess, sys, tempfile, shutil
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_reel as v1

W, H, FPS = 1080, 1920, 30
SLOW = 1.25                 # gentler slow-down than v1 (two clips carry the story)
SHIFT = 260                 # frames out the Gemini mark, keeps more of the picture
XF = 0.6                    # crossfade between clips
HOLD = 1.0                  # freeze on the last frame for the final card
CAP_SIZE, CAP_Y, CAP_STEP = 56, 1250, 74


def run(cmd):
    subprocess.run(cmd, check=True)


def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())


def gradients():
    top = Image.open  # placeholder to keep names readable
    g = Image.new("L", (1, H))
    for y in range(H):
        t = int(170 * max(0, 1 - y / 760) ** 1.2)                      # top, for the hook
        b = int(120 * min(1, max(0, (y - 1080) / 360)))  # soft band behind the captions, capped
        g.putpixel((0, y), min(255, max(t, b)))
    return Image.merge("RGBA", [Image.new("L", (W, H), 0)] * 3 + [g.resize((W, H))])


def caption_layer(lines):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    y = CAP_Y
    for segs in lines:
        l = v1.text_line(segs, CAP_SIZE, "SemiBold")
        im.alpha_composite(l, (0, y))
        y += CAP_STEP
    return im


def build(spec_path):
    spec = json.load(open(spec_path))
    outdir = os.path.dirname(os.path.abspath(spec_path))
    tmp = tempfile.mkdtemp(prefix="reel2_")
    P = lambda n: os.path.join(tmp, n)
    clips = [os.path.join(outdir, c) for c in spec["clips"]]
    d = [dur(c) * SLOW for c in clips]
    main = d[0] + d[1] - XF
    total = main + HOLD

    # ---- pass 1: both clips slowed, interpolated, graded, reframed, joined
    fc = []
    for i, c in enumerate(clips):
        fc.append(f"[{i}:v]setpts={SLOW}*PTS,minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none,"
                  f"scale={W}:{H}:flags=lanczos,unsharp=5:5:0.45:3:3:0,eq=contrast=1.04:saturation=1.06:gamma=0.98,split[a{i}][b{i}];"
                  f"[a{i}]crop={W}:{H - SHIFT}:0:0[body{i}];[b{i}]crop={W}:70:0:0,scale={W}:{SHIFT},gblur=sigma=28[top{i}];"
                  f"[top{i}][body{i}]vstack,vignette=angle=PI/5,setsar=1,fps={FPS},settb=1/{FPS},format=yuv420p[v{i}]")
        fc.append(f"[{i}:a]atempo={1 / SLOW:.4f},aresample=48000[au{i}]")
    fc.append(f"[v0][v1]xfade=transition=fade:duration={XF}:offset={d[0] - XF},tpad=stop_mode=clone:stop_duration={HOLD + 0.2}[v]")
    fc.append(f"[au0][au1]acrossfade=d={XF},apad=pad_dur={HOLD}[a]")
    run(["ffmpeg", "-v", "error", "-y", "-i", clips[0], "-i", clips[1], "-filter_complex", ";".join(fc),
         "-map", "[v]", "-map", "[a]", "-t", f"{total}", "-r", str(FPS), "-c:v", "libx264", "-preset", "slow", "-crf", "14",
         "-c:a", "pcm_s16le", P("main.mov")])

    # ---- layers
    gradients().save(P("grad.png"))
    hook = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for i, segs in enumerate(spec["hook"]):
        hook.alpha_composite(v1.text_line(segs, spec.get("hook_size", 84), "SemiBold"), (0, 290 + i * 104))
    sig = v1.text_line([["— LUMERIOUS", 0]], 24, "SemiBold", v1.SIG_COLOR, spacing=5)
    hook.alpha_composite(sig, (0, 290 + len(spec["hook"]) * 104 + 30))
    hook.save(P("hook.png"))
    layers = [(P("hook.png"), 0.0, 1.8)]
    for k, c in enumerate(spec["captions"]):
        caption_layer(c["lines"]).save(P(f"cap{k}.png"))
        layers.append((P(f"cap{k}.png"), c["start"], c["end"]))
    caption_layer(spec["share"]).save(P("share.png"))
    end_start = main - 0.4
    layers.append((P("hook.png"), end_start, total + 1))
    layers.append((P("share.png"), end_start, total + 1))

    # ---- cover = final frame with hook + share line
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{main - 0.7:.2f}", "-i", P("main.mov"), "-frames:v", "1", "-update", "1", P("last.png")])

    cov = Image.open(P("last.png")).convert("RGBA")
    cov.alpha_composite(Image.open(P("grad.png")))
    cov.alpha_composite(Image.open(P("hook.png")))
    cov.alpha_composite(Image.open(P("share.png")))
    cov.convert("RGB").save(os.path.join(outdir, "cover.png"))

    # ---- pass 2: overlays, fades, audio (optional voiceover)
    inputs = ["-i", P("main.mov"), "-loop", "1", "-framerate", str(FPS), "-t", f"{total}", "-i", P("grad.png")]
    fc = [f"[0:v]format=yuv420p[s0]", "[1]format=rgba[g];[s0][g]overlay[s1]"]
    prev = "s1"
    for k, (f, st, en) in enumerate(layers):
        idx = k + 2
        inputs += ["-loop", "1", "-framerate", str(FPS), "-t", f"{total}", "-i", f]
        fin = "" if st == 0 else f",fade=in:st={st}:d=0.35:alpha=1"
        fout = f",fade=out:st={en - 0.3}:d=0.3:alpha=1" if en < total else ""
        fc.append(f"[{idx}]format=rgba{fin}{fout}[l{k}];[{prev}][l{k}]overlay=x=0:y='8*max(0\\,1-(t-{st})/0.35)':eval=frame[s{k + 2}]")
        prev = f"s{k + 2}"
    fc.append(f"[{prev}]format=yuv420p[v]")
    vo = spec.get("voiceover")
    if vo:
        inputs += ["-i", os.path.join(outdir, vo)]
        vi = len(layers) + 2
        fc.append(f"[0:a]volume=0.35[amb];[{vi}:a]adelay={int(spec.get('voiceover_delay', 1.8) * 1000)}:all=1,aresample=48000[voc];"
                  f"[amb][voc]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,afade=out:st={total - 0.4}:d=0.4[a]")
    else:
        fc.append(f"[0:a]loudnorm=I=-16:TP=-1.5:LRA=11,afade=in:st=0:d=0.15,afade=out:st={total - 0.4}:d=0.4[a]")
    out = os.path.join(outdir, f"{spec['id']}_{spec['slug']}_v2.mp4")
    run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
         "-t", f"{total}", "-r", str(FPS), "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-profile:v", "high",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", P("out.mp4")])
    shutil.move(P("out.mp4"), out)
    print(json.dumps({"video": out, "duration": round(total, 2), "thumbnail_offset_ms": int((total - 0.3) * 1000)}))
    shutil.rmtree(tmp)


if __name__ == "__main__":
    build(sys.argv[1])

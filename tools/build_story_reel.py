#!/usr/bin/env python3
"""Story-reel TEST template (v3, not yet approved): bright, music-led, nearly wordless.

    python3 tools/build_story_reel.py reels/<id_slug>/spec_story.json

Clips play at normal speed, a short crossfade joins them, a bright Pixar-style grade,
a hook for the first ~2 s, one closing line at the end, an original music bed under
the clips' own ambient sound. The last frame (hook + closing line) is the thumbnail.
"""
import json, os, subprocess, sys, tempfile, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 24
XF, HOLD = 0.4, 2.2
BOLD = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
MED = "/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf"
WHITE, AMBER = (255, 255, 255, 255), (255, 206, 120, 255)


def run(cmd):
    subprocess.run(cmd, check=True)


def line(segs, size, path, y, im):
    """Centred line, segs = [[text, accent]], soft drop shadow + thin dark outline."""
    f = ImageFont.truetype(path, size)
    total = sum(f.getlength(t) for t, _ in segs)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    x = (W - total) / 2
    for t, _ in segs:
        d.text((x, y + 4), t, font=f, fill=(0, 0, 0, 190)); x += f.getlength(t)
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7)))
    d = ImageDraw.Draw(im); x = (W - total) / 2
    for t, acc in segs:
        d.text((x, y), t, font=f, fill=AMBER if acc else WHITE, stroke_width=2, stroke_fill=(30, 20, 10, 150))
        x += f.getlength(t)


def text_card(hook, closing, cy=1230, csize=58, cstep=78):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if hook:
        line(hook[0], 92, BOLD, 250, im)
        if len(hook) > 1:
            line(hook[1], 60, MED, 365, im)
    if closing:
        y = cy
        for segs in closing:
            line(segs, csize, BOLD, y, im); y += cstep
        sig = ImageFont.truetype(MED, 26)
        ImageDraw.Draw(im).text(((W - sig.getlength("LUMERIOUS")) / 2, y + 14), "LUMERIOUS", font=sig,
                                fill=(255, 255, 255, 200), stroke_width=1, stroke_fill=(0, 0, 0, 120))
    return im


def build(spec_path):
    spec = json.load(open(spec_path))
    outdir = os.path.dirname(os.path.abspath(spec_path))
    tmp = tempfile.mkdtemp(prefix="story_"); P = lambda n: os.path.join(tmp, n)
    clips = spec["clips"]                       # [{"file", "start", "end"}]
    lens = [c["end"] - c["start"] for c in clips]
    main = sum(lens) - XF * (len(clips) - 1)
    total = main + HOLD

    # bright grade + reframe: zoom 1.13 anchored at the top (frames out the Gemini mark)
    fc, ins = [], []
    for i, c in enumerate(clips):
        ins += ["-ss", str(c["start"]), "-t", str(lens[i]), "-i", os.path.join(outdir, c["file"])]
        fc.append(f"[{i}:v]fps={FPS},scale=1220:2170:flags=lanczos,crop={W}:{H}:70:0,"
                  f"unsharp=5:5:0.5:3:3:0,eq=brightness=0.025:contrast=1.03:saturation=1.10:gamma=1.05,"
                  f"setsar=1,settb=1/{FPS},format=yuv420p[v{i}]")
        fc.append(f"[{i}:a]aresample=48000,volume=0.30[a{i}]")
    if len(clips) == 1:
        fc.append(f"[v0]tpad=stop_mode=clone:stop_duration={HOLD + 0.2}[v]")
        fc.append(f"[a0]apad=pad_dur={HOLD + 0.2}[amb]")
    else:
        fc.append(f"[v0][v1]xfade=transition=fade:duration={XF}:offset={lens[0] - XF},tpad=stop_mode=clone:stop_duration={HOLD + 0.2}[v]")
        fc.append(f"[a0][a1]acrossfade=d={XF},apad=pad_dur={HOLD + 0.2}[amb]")
    music = os.path.join(outdir, spec["music"])
    ins += ["-i", music]
    mi = len(clips)
    mstart = spec.get("music_start", 0)
    fc.append(f"[{mi}:a]atrim=start={mstart},asetpts=PTS-STARTPTS,afade=in:st=0:d=0.3,aresample=48000,volume=1.0[mus];[amb][mus]amix=inputs=2:normalize=0:duration=first,"
              f"loudnorm=I=-15:TP=-1.5:LRA=9,afade=in:st=0:d=0.3,afade=out:st={total - 0.8}:d=0.8[a]")
    run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
         "-t", f"{total}", "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-c:a", "pcm_s16le", P("main.mov")])

    text_card(spec["hook"], None).save(P("hook.png"))
    cy, cs, cst = spec.get("closing_y", 1230), spec.get("closing_size", 58), spec.get("closing_step", 78)
    text_card(None, spec["closing"], cy, cs, cst).save(P("closing.png"))
    end_card = text_card(spec["hook"], None if spec.get("end_card") == "hook" else spec["closing"], cy, cs, cst)

    # cover = the final frame with hook + closing line
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{main - 0.3:.2f}", "-i", P("main.mov"), "-frames:v", "1", "-update", "1", P("last.png")])
    cov = Image.open(P("last.png")).convert("RGBA"); cov.alpha_composite(end_card)
    cov.convert("RGB").save(os.path.join(outdir, "cover.png"))

    ch = spec.get("closing_at", main - 1.2)
    fc = ["[0:v]format=yuv420p[s0]",
          f"[1]format=rgba,fade=out:st={spec.get('hook_out', 2.2)}:d=0.35:alpha=1[h];[s0][h]overlay[s1]",
          f"[2]format=rgba,fade=in:st={ch}:d=0.6:alpha=1{',fade=out:st=' + str(round(main - 0.5, 2)) + ':d=0.4:alpha=1' if spec.get('end_card') == 'hook' else ''}[c];[s1][c]overlay=y='10*max(0\\,1-(t-{ch})/0.6)':eval=frame[s2]",
          f"[3]format=rgba,fade=in:st={main}:d=0.5:alpha=1[h2];[s2][h2]overlay,format=yuv420p[v]"]
    out = os.path.join(outdir, f"{spec['id']}_{spec['slug']}_story.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-i", P("main.mov"),
         "-loop", "1", "-framerate", str(FPS), "-t", f"{total}", "-i", P("hook.png"),
         "-loop", "1", "-framerate", str(FPS), "-t", f"{total}", "-i", P("closing.png"),
         "-loop", "1", "-framerate", str(FPS), "-t", f"{total}", "-i", P("hook.png"),
         "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "0:a", "-t", f"{total}",
         "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-profile:v", "high", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", P("out.mp4")])
    shutil.move(P("out.mp4"), out)
    print(json.dumps({"video": out, "duration": round(total, 2), "thumbnail_offset_ms": int((total - 0.3) * 1000)}))
    shutil.rmtree(tmp)


if __name__ == "__main__":
    build(sys.argv[1])

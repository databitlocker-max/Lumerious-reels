#!/usr/bin/env python3
"""Quote-reel TEST template (v4): a near-still mood scene, ONE big centred line, the Lumerious theme.

    python3 tools/build_quote_reel.py reels/<id_slug>/spec_quote.json

The calm stretch of a Gemini clip (no action) is slowed until only light and dust move.
The line appears in the first half-second and holds to the end, so it can be read twice.
"""
import json, os, subprocess, sys, tempfile, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
BOLD = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
MED = "/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf"
WHITE, AMBER = (255, 255, 255, 255), (255, 206, 120, 255)


def run(cmd):
    subprocess.run(cmd, check=True)


def quote_card(lines, size, y_center, step):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    f = ImageFont.truetype(BOLD, size)
    total_h = step * len(lines)
    y = y_center - total_h / 2
    for segs in lines:
        width = sum(f.getlength(t) for t, _ in segs)
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh); x = (W - width) / 2
        for t, _ in segs:
            d.text((x, y + 5), t, font=f, fill=(0, 0, 0, 200)); x += f.getlength(t)
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
        d = ImageDraw.Draw(im); x = (W - width) / 2
        for t, acc in segs:
            d.text((x, y), t, font=f, fill=AMBER if acc else WHITE, stroke_width=2, stroke_fill=(25, 18, 10, 140))
            x += f.getlength(t)
        y += step
    sig = ImageFont.truetype(MED, 28)
    ImageDraw.Draw(im).text(((W - sig.getlength("LUMERIOUS")) / 2, y + 22), "LUMERIOUS", font=sig,
                            fill=(255, 255, 255, 210), stroke_width=1, stroke_fill=(0, 0, 0, 120))
    return im


def build(spec_path):
    spec = json.load(open(spec_path))
    outdir = os.path.dirname(os.path.abspath(spec_path))
    tmp = tempfile.mkdtemp(prefix="quote_"); P = lambda n: os.path.join(tmp, n)
    seg_s, seg_e, total = spec["calm_start"], spec["calm_end"], spec.get("duration", 12.0)
    slow = total / (seg_e - seg_s)
    src = os.path.join(outdir, spec["clip"])
    # near-still background: slow the calm stretch, interpolate, gentle push-in, bright grade, soft dim for the text
    vf = (f"setpts={slow:.4f}*PTS,minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none,"
          f"scale=1220:2170:flags=lanczos,crop={W}:{H}:70:0,"
          f"zoompan=z='1+0.035*on/{int(total * FPS)}':x='iw/2-iw/zoom/2':y='ih*0.35-ih*0.35/zoom':d=1:s={W}x{H}:fps={FPS},"
          f"eq=brightness=0.01:contrast=1.03:saturation=1.08:gamma=1.04,colorlevels=romax=0.86:gomax=0.86:bomax=0.86,"
          f"unsharp=5:5:0.4:3:3:0,format=yuv420p")
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(seg_s), "-t", str(seg_e - seg_s), "-i", src, "-vf", vf,
         "-t", f"{total}", "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "14", P("bg.mp4")])
    quote_card(spec["lines"], spec.get("size", 76), spec.get("y_center", 760), spec.get("step", 96)).save(P("quote.png"))
    # cover = middle frame with the line
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{total / 2:.2f}", "-i", P("bg.mp4"), "-frames:v", "1", "-update", "1", P("mid.png")])
    cov = Image.open(P("mid.png")).convert("RGBA"); cov.alpha_composite(Image.open(P("quote.png")))
    cov.convert("RGB").save(os.path.join(outdir, "cover_quote.png"))
    music = os.path.join(outdir, spec["music"])
    out = os.path.join(outdir, f"{spec['id']}_{spec['slug']}_quote.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-i", P("bg.mp4"), "-loop", "1", "-framerate", str(FPS), "-t", f"{total}", "-i", P("quote.png"),
         "-i", music, "-filter_complex",
         f"[1]format=rgba,fade=in:st=0.2:d=0.5:alpha=1[q];[0][q]overlay,fade=out:st={total - 0.5}:d=0.5,format=yuv420p[v];"
         f"[2:a]atrim=start={spec.get('music_start', 0)},asetpts=PTS-STARTPTS,afade=in:st=0:d=0.4,"
         f"afade=out:st={total - 1.2}:d=1.2,loudnorm=I=-15:TP=-1.5:LRA=9[a]",
         "-map", "[v]", "-map", "[a]", "-t", f"{total}", "-c:v", "libx264", "-preset", "slow", "-crf", "17",
         "-profile:v", "high", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", P("out.mp4")])
    shutil.move(P("out.mp4"), out)
    print(json.dumps({"video": out, "duration": total, "thumbnail_offset_ms": int(total / 2 * 1000)}))
    shutil.rmtree(tmp)


if __name__ == "__main__":
    build(sys.argv[1])

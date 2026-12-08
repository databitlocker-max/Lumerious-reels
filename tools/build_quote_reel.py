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


LORA = os.path.join(os.path.dirname(__file__), "..", "brand", "fonts", "Lora-Variable.ttf")
LORA_I = os.path.join(os.path.dirname(__file__), "..", "brand", "fonts", "Lora-Italic-Variable.ttf")
CREAM, WARM_AMBER = (255, 244, 226, 238), (255, 208, 140, 240)


def natural_card(lines, size, y_center, step):
    """Soft serif text that sits in the scene: cream + warm-amber italic, glow-like shadow, no hard outline."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    reg = ImageFont.truetype(LORA, size); reg.set_variation_by_name("Medium")
    ita = ImageFont.truetype(LORA_I, size + 4); ita.set_variation_by_name("SemiBold Italic")
    y = y_center - step * len(lines) / 2
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); dt = ImageDraw.Draw(im)
    for segs in lines:
        width = sum((ita if a else reg).getlength(t) for t, a in segs); x = (W - width) / 2
        for t, a in segs:
            f = ita if a else reg
            ds.text((x, y + 3), t, font=f, fill=(20, 10, 0, 170))
            dt.text((x, y), t, font=f, fill=WARM_AMBER if a else CREAM)
            x += f.getlength(t)
        y += step
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    sig = ImageFont.truetype(LORA, 26); sig.set_variation_by_name("Medium")
    ImageDraw.Draw(sh).text(((W - sig.getlength("L U M E R I O U S")) / 2, y + 18), "L U M E R I O U S", font=sig, fill=(255, 244, 226, 170))
    sh.alpha_composite(im)
    return sh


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
    natural = spec.get("text_style") == "natural"
    card = natural_card if natural else quote_card
    card(spec["lines"], spec.get("size", 76), spec.get("y_center", 760), spec.get("step", 96)).save(P("quote.png"))
    # cover = middle frame with the line
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{total / 2:.2f}", "-i", P("bg.mp4"), "-frames:v", "1", "-update", "1", P("mid.png")])
    cov = Image.open(P("mid.png")).convert("RGBA"); cov.alpha_composite(Image.open(P("quote.png")))
    cov.convert("RGB").save(os.path.join(outdir, "cover_quote.png"))
    music = os.path.join(outdir, spec["music"])
    out = os.path.join(outdir, f"{spec['id']}_{spec['slug']}_quote.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-i", P("bg.mp4"), "-loop", "1", "-framerate", str(FPS), "-t", f"{total}", "-i", P("quote.png"),
         "-i", music, "-filter_complex",
         (f"[1]format=rgba,gblur=sigma=0.7,fade=in:st=0.3:d=1.2:alpha=1[q];[0][q]overlay=x=0:y='14-14*t/{total}',"
          f"noise=alls=5:allf=t,fade=out:st={total - 0.5}:d=0.5,format=yuv420p[v];" if natural else
          f"[1]format=rgba,fade=in:st=0.2:d=0.5:alpha=1[q];[0][q]overlay,fade=out:st={total - 0.5}:d=0.5,format=yuv420p[v];") +
         f"[2:a]atrim=start={spec.get('music_start', 0)},asetpts=PTS-STARTPTS,afade=in:st=0:d=0.4,"
         f"afade=out:st={total - 1.2}:d=1.2,loudnorm=I=-15:TP=-1.5:LRA=9[a]",
         "-map", "[v]", "-map", "[a]", "-t", f"{total}", "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-maxrate", "9M", "-bufsize", "18M",
         "-profile:v", "high", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", P("out.mp4")])
    shutil.move(P("out.mp4"), out)
    print(json.dumps({"video": out, "duration": total, "thumbnail_offset_ms": int(total / 2 * 1000)}))
    shutil.rmtree(tmp)


if __name__ == "__main__":
    build(sys.argv[1])

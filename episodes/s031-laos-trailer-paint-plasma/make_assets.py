#!/usr/bin/env python3
"""s031 assets -> /home/claude/clips: page inserts pg_s31_* (s2), number cards card_s31_* (s1), footage composites s31_log (s1), s31_cavB (s2), s31_cav (s3).
All footage ILLUSTRATIVE archival Army film (see sources.md). usage: make_assets.py [fetch|docs|cards|clips]
fetch: 1cav.mp4 = archive.org 56814TheBigPictureTheFirstCalvaryDivisionInVietnam (640x360 mp4, 179 MB); logi.ogv = gov.dod.dimoc.30229 (400x304 ogv, 144 MB); page leaves of Dust Off from archive.org."""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageFont
Image.MAX_IMAGE_PIXELS = None
CL = "/home/claude/clips"; IMG = "/home/claude/work/img"; DL = "/home/claude/dl031"; TMP = "/home/claude/dl_s031/seg"; F = "/root/.fonts/"
os.makedirs(TMP, exist_ok=True); os.makedirs(IMG, exist_ok=True); os.makedirs(DL, exist_ok=True)
def run(c): subprocess.run(["nice", "-n", "19"] + c, check=True)
def meta_add(name, entry):
    p = f"{CL}/clips.json"; m = json.load(open(p)) if os.path.exists(p) else {}; m[name] = entry; json.dump(m, open(p, "w"), indent=1)
def fetch():
    jobs = [(f"{DL}/1cav.mp4", "https://archive.org/download/56814TheBigPictureTheFirstCalvaryDivisionInVietnam/56814%20The%20Big%20Picture%20The%20First%20Calvary%20Division%20In%20Vietnam.mp4"),
            (f"{DL}/logi.ogv", "https://archive.org/download/gov.dod.dimoc.30229/gov.dod.dimoc.30229.ogv")]
    for leaf in (97, 98):   # Dust Off printed pp.86-87
        jobs.append((f"{IMG}/p{leaf}.jpg", f"https://archive.org/download/dustoffarmyaerom00dorl_0/page/n{leaf}.jpg"))
    for out, url in jobs:
        if not os.path.exists(out) or os.path.getsize(out) < 10000: run(["curl", "-sSL", "-o", out, url])
# ---------- s2 page inserts: Dorland & Nanney, Dust Off (1982), leaf = printed page + 11; rows in original pixels 2598x4361 (found with locate.py)
SHOTS = {"eight": (98, 3268, 3496), "aug": (97, 3321, 3474), "leaf": (98, 656, 867), "sa7": (98, 2766, 3258), "green": (98, 3434, 3674)}
def docs():
    for k, (p, y0, y1) in SHOTS.items():
        out = f"{CL}/pg_s31_{k}.mp4"
        page = Image.open(f"{IMG}/p{p}.jpg").convert("RGB")
        hl = Image.new("RGB", page.size, (255, 225, 60)); mask = Image.new("L", page.size, 0); ImageDraw.Draw(mask).rectangle([150, y0 - 12, page.width - 130, y1 + 12], fill=255)
        page = Image.composite(ImageChops.multiply(page, hl), page, mask)
        yc = (y0 + y1) // 2; H = 2806; top = max(0, min(page.height - H, yc - H // 2))
        fg = page.crop((0, top, page.width, top + H)).resize((980, 1080), Image.LANCZOS)
        bg = page.resize((1920, int(page.height * 1920 / page.width))).crop((0, 200, 1920, 1280)).filter(ImageFilter.GaussianBlur(25)).point(lambda v: int(v * 0.35))
        bg.paste(fg, (470, 0)); bg = bg.resize((3840, 2160), Image.LANCZOS); bg.save(f"/tmp/pg_s31_{k}.png")
        vf = "zoompan=z='min(zoom+0.0004,1.3)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=600:s=1920x1080:fps=30,format=yuv420p"
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-i", f"/tmp/pg_s31_{k}.png", "-vf", vf, "-frames:v", "600", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-t", "20", out])
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", out, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-c:v", "copy", "-c:a", "aac", "-shortest", out + ".a.mp4"]); os.replace(out + ".a.mp4", out)
        meta_add(f"pg_s31_{k}", {"cuts": [], "card": 1})
# ---------- s1 number cards (s019/s030 style)
NIGHT, GAUZE, SCRUB, MON, IOD, STEEL, PANEL = "#0A1214", "#EEF2EF", "#2BB3A3", "#6CF29A", "#F2B33D", "#8A9AA0", "#13242A"
W, H = 3840, 2160; CX = W // 2; COL = int(H * 9 / 16)
def font(n, s): return ImageFont.truetype(F + n, s)
def card(name, kicker, rows, foot):
    im = Image.new("RGB", (W, H), NIGHT); d = ImageDraw.Draw(im); d.rectangle([CX - COL // 2, 0, CX + COL // 2, H], fill=PANEL)
    tot = sum(int(sz * 1.02) for _, sz, _ in rows); y = 950 - tot // 2
    for txt, size, col in rows:
        fnt = font("SairaCondensed-ExtraBold.ttf", size)
        while d.textlength(txt, font=fnt) > COL - 90: size -= 4; fnt = font("SairaCondensed-ExtraBold.ttf", size)
        d.text((CX, y + size // 2), txt, font=fnt, fill=col, anchor="mm"); y += int(size * 1.02)
    d.rectangle([CX - 160, 1600, CX + 160, 1614], fill=SCRUB)
    for txt, yy, fn, sz, col in ((foot, 1690, "SourceSans3-SemiBold.ttf", 56, GAUZE), (kicker, 1790, "MartianMono-Medium.ttf", 40, STEEL)):
        fnt = font(fn, sz)
        while d.textlength(txt, font=fnt) > COL - 200: sz -= 2; fnt = font(fn, sz)
        d.text((CX, yy), txt, font=fnt, fill=col, anchor="mm")
    os.makedirs("cards", exist_ok=True); im.save(f"cards/{name}.jpg", quality=94)
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", f"cards/{name}.jpg", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
         "-filter_complex", "[0:v]scale=7680:-2,zoompan=z='1+0.0003*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=600:s=1920x1080:fps=30,format=yuv420p[v]",
         "-map", "[v]", "-map", "1:a", "-t", "20", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-c:a", "aac", f"{CL}/{name}.mp4"])
    meta_add(name, {"cuts": [], "card": 1})
def cards():
    FOOT = "Army Vietnam Studies, Neel, p.125"
    card("card_s31_week", "FRESH FROZEN PLASMA · VIETNAM", [("A WEEK", 300, MON), ("OR TWO", 300, MON), ("IN AN ORDINARY FREEZER", 70, GAUZE)], FOOT)
    card("card_s31_m20", "FACTOR V · MOST CRITICAL CLOTTING FACTOR", [("-20°C", 330, MON), ("ABOVE THIS IT", 80, GAUZE), ("DETERIORATES SLOWLY", 80, GAUZE)], FOOT)
    card("card_s31_rivet", "THE ARMY HISTORY CALLS IT IDEAL", [("RIVET", 200, MON), ("FREEZER", 200, MON), ("USED BY CONSTRUCTION", 70, GAUZE), ("ENGINEERS TO COOL STEEL RIVETS", 70, GAUZE)], FOOT)
    card("card_s31_all", "AFTER 'DILIGENT SEARCHING'", [("ENOUGH FOR", 130, GAUZE), ("ALL HOSPITALS", 170, MON), ("IN VIETNAM", 170, MON)], FOOT)
    card("card_s31_1969", "JULY 1969", [("4 CUBIC FEET", 190, MON), ("NEW DESIGN, SIMILAR TO", 70, GAUZE), ("THE ENGINEERS' FREEZER", 70, GAUZE), ("ISSUED IN VIETNAM", 90, IOD)], FOOT)
# ---------- footage composites (windows chosen on 1-s contact sheets 2026-12-12; none overlaps ep 019/020 composites: different films)
CAV = ("1cav.mp4", "crop=480:300:80:0,setsar=1,framerate=fps=30")   # 'The Big Picture: The First Cavalry Division (Airmobile)' (U.S. Army, 1969; Periscope copy: burned-in timecode cropped out)
LOG = ("logi.ogv", "crop=368:276:16:12,setsar=1")                    # 'Logistics in Vietnam: Pipeline to Victory' (U.S. Army/DoD; DIMOC 30229)
COMP = {
 "s31_cav":  (CAV, [(36, 39.9), (68, 72.9), (130, 136.9), (179, 183.9), (681, 691.9), (372, 375.9), (790, 793.9)]),
 "s31_cavB": (CAV, [(416, 421.9), (140, 146.9), (184, 191.9), (1006, 1009.9), (958, 964.9)]),
 "s31_log":  (LOG, [(232, 239.9), (242, 249.9), (261, 268.9), (372, 380.9), (387, 391.9), (1330, 1336.0)]),
}
def clips(only=None):
    for name, ((src, vf), wins) in COMP.items():
        if only and name not in only: continue
        parts = []; t = 0.0; cuts = []
        for a, b in wins:
            o = f"{TMP}/{name}_{len(parts)}.mp4"
            run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(a), "-i", f"{DL}/{src}", "-t", f"{b - a:.3f}", "-vf", vf, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", o])
            parts.append(o); t += b - a; cuts.append(round(t, 2))
        lst = f"{TMP}/{name}.txt"; open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest", "-c:v", "copy", "-c:a", "aac", "-b:a", "64k", f"{CL}/{name}.mp4"])
        meta_add(name, {"cuts": cuts[:-1]}); print("made", name, round(t, 1), cuts, flush=True)
if __name__ == "__main__":
    a = sys.argv[1:] or ["fetch", "docs", "cards", "clips"]
    if "fetch" in a: fetch()
    if "docs" in a: docs()
    if "cards" in a: cards()
    if "clips" in a: clips()

#!/usr/bin/env python3
"""s030 assets -> /home/claude/clips: page inserts pg_s30_* (s1), number cards card_s30_* (s2), footage composites s30_vA/s30_vB/s30_ku/s30_km.
All footage ILLUSTRATIVE archival film (see sources.md). usage: make_assets.py [docs|cards|clips]"""
import json, os, subprocess, sys, hashlib
from PIL import Image, ImageDraw, ImageFilter, ImageChops
Image.MAX_IMAGE_PIXELS = None
CL = "/home/claude/clips"; IMG = "/home/claude/work/img"; DL = "/home/claude/dl019"; TMP = "/home/claude/dl_s030/seg"; F = "/root/.fonts/"
os.makedirs(TMP, exist_ok=True)
def run(c): subprocess.run(["nice", "-n", "19"] + c, check=True)
def meta_add(name, entry):
    p = f"{CL}/clips.json"; m = json.load(open(p)); m[name] = entry; json.dump(m, open(p, "w"), indent=1)
# ---------- s1 page inserts: Dorland & Nanney p.116 = leaf 127 (rows in original pixels 2598x4361)
SHOTS = {"hits": (127, 2811, 3052), "adm": (127, 2317, 2469), "despite": (127, 2483, 2801), "link": (127, 3066, 3392)}
def docs():
    for k, (p, y0, y1) in SHOTS.items():
        out = f"{CL}/pg_s30_{k}.mp4"
        page = Image.open(f"{IMG}/p{p}.jpg").convert("RGB")
        hl = Image.new("RGB", page.size, (255, 225, 60)); mask = Image.new("L", page.size, 0); ImageDraw.Draw(mask).rectangle([150, y0 - 12, page.width - 130, y1 + 12], fill=255)
        page = Image.composite(ImageChops.multiply(page, hl), page, mask)
        yc = (y0 + y1) // 2; H = 2806; top = max(0, min(page.height - H, yc - H // 2))
        fg = page.crop((0, top, page.width, top + H)).resize((980, 1080), Image.LANCZOS)
        bg = page.resize((1920, int(page.height * 1920 / page.width))).crop((0, 200, 1920, 1280)).filter(ImageFilter.GaussianBlur(25)).point(lambda v: int(v * 0.35))
        bg.paste(fg, (470, 0)); bg = bg.resize((3840, 2160), Image.LANCZOS); bg.save(f"/tmp/pg_s30_{k}.png")
        vf = "zoompan=z='min(zoom+0.0004,1.3)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=600:s=1920x1080:fps=30,format=yuv420p"
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-i", f"/tmp/pg_s30_{k}.png", "-vf", vf, "-frames:v", "600", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-t", "20", out])
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", out, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-c:v", "copy", "-c:a", "aac", "-shortest", out + ".a.mp4"]); os.replace(out + ".a.mp4", out)
        meta_add(f"pg_s30_{k}", {"cuts": [], "card": 1})
# ---------- s2 number cards (s019 style)
NIGHT, GAUZE, SCRUB, MON, IOD, STEEL, PANEL = "#0A1214", "#EEF2EF", "#2BB3A3", "#6CF29A", "#F2B33D", "#8A9AA0", "#13242A"
W, H = 3840, 2160; CX = W // 2; COL = int(H * 9 / 16)
from PIL import ImageFont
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
    FOOT = "Army history, Dust Off, p.116"
    card("card_s30_90", "AIR AMBULANCE PATIENTS · BEFORE 1965", [("~90%", 380, MON), ("WERE VIETNAMESE", 110, GAUZE)], FOOT)
    card("card_s30_21", "AIR AMBULANCE PATIENTS · 1966", [("21%", 380, MON), ("WERE VIETNAMESE", 110, GAUZE), ("AFTER THE U.S. BUILDUP", 70, STEEL)], FOOT)
    card("card_s30_62", "AIR AMBULANCE PATIENTS · 1970", [("62%", 380, MON), ("WERE VIETNAMESE", 110, GAUZE)], FOOT)
    card("card_s30_850", "MAY 1962 - MARCH 1973", [("850,000-", 230, MON), ("900,000", 230, MON), ("ALLIED MILITARY + VIETNAMESE", 80, GAUZE), ("CIVILIANS MOVED BY ARMY", 80, GAUZE), ("AIR AMBULANCES", 90, IOD)], "Army history, Dust Off, pp.115-116")
    card("card_s30_120", "U.S. ARMY WOUNDED IN ACTION", [("UP TO 120,000", 190, MON), ("90% OF ALL SUCH WOUNDED ADMITTED", 70, GAUZE), ("PROBABLY CARRIED", 100, IOD), ("BY AIR AMBULANCE", 100, IOD)], FOOT)
# ---------- footage composites (windows chosen on contact sheets 2026-12-11; none overlaps EP 19's windows)
HU = ("huey63.mp4", "crop=480:300:80:0,setsar=1")      # 'U.S. Army Helicopter Operations in South Vietnam' (81322, 1960s), 640x360 incl. pillarbox + burned-in timecode (cropped out)
US = ("usmc.mov", "crop=720:440:120:0,setsar=1")        # USMC and the Helicopter (Korean War era), 960x540
ME = ("medivac.mov", "crop=720:440:120:0,setsar=1")     # Korean War colour film, 960x540 18 fps
COMP = {
 "s30_vA": (HU, [(203, 209.9), (216, 221.9), (643, 657.5), (936, 944.9), (132, 139.8), (628, 635.9)]),
 "s30_vB": (HU, [(243, 247.9), (253, 256.9), (614, 617.9), (636, 638.9), (692, 695.4), (666, 669.2), (148, 154.9), (971, 974.9), (300, 307.9), (313, 315.9)]),
 "s30_ku": (US, [(30, 38.5), (103, 108.9), (115, 118.9), (418.5, 425), (494, 498.6)]),
 "s30_km": (ME, [(574.3, 581), (582, 586.5), (214.5, 217.9), (587, 593)]),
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
    a = sys.argv[1:] or ["docs", "cards", "clips"]
    if "docs" in a: docs()
    if "cards" in a: cards()
    if "clips" in a: clips()

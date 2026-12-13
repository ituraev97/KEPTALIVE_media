#!/usr/bin/env python3
"""s032 assets -> /home/claude/clips: page inserts pg_s32_* (s2 Dust Off pp.102; s4 Kendrick pp.465, 494), number cards card_s32_* (s1, s4), footage composites k32_nat (s1), k32_cam (s2), k32_tet (s3), k32_air (s4).
All footage ILLUSTRATIVE archival film (see sources.md). Inputs expected in DL (downloaded from archive.org, see sources.md).  usage: make_assets.py [docs|cards|clips]"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageFont
Image.MAX_IMAGE_PIXELS = None
CL = "/home/claude/clips"; DL = "/home/claude/dl_s032"; IMG = DL + "/img"; F = "/root/.fonts/"; TMP = DL + "/seg"
os.makedirs(TMP, exist_ok=True); os.makedirs(DL + "/cards", exist_ok=True)
def run(c): subprocess.run(["nice", "-n", "19"] + c, check=True)
def meta_add(name, entry):   # ONE quick read-modify-write (another agent appends to clips.json too)
    p = f"{CL}/clips.json"; m = json.load(open(p)) if os.path.exists(p) else {}; m[name] = entry; json.dump(m, open(p, "w"), indent=1)
# page rows in ORIGINAL pixels (found with tesseract image_to_data, locate32.py): file -> {key: (y0, y1)}
SHOTS = {"hoist": ("do_113", 1947, 2183), "plt": ("do_113", 1601, 1851), "jungle": ("do_113", 1862, 2017), "ships": ("do_113", 2113, 2347),
         "rej": ("k_490", 1037, 1251), "why": ("k_490", 1261, 1644), "same": ("k_490", 1988, 2204), "first": ("k_519", 1695, 1915)}
def docs():
    for k, (f, y0, y1) in SHOTS.items():
        out = f"{CL}/pg_s32_{k}.mp4"
        page = Image.open(f"{IMG}/{f}.jpg").convert("RGB")
        hl = Image.new("RGB", page.size, (255, 225, 60)); mask = Image.new("L", page.size, 0); ImageDraw.Draw(mask).rectangle([150, y0 - 12, page.width - 130, y1 + 12], fill=255)
        page = Image.composite(ImageChops.multiply(page, hl), page, mask)
        yc = (y0 + y1) // 2; H = int(page.width * 1080 / 980); top = max(0, min(page.height - H, yc - H // 2))
        fg = page.crop((0, top, page.width, top + H)).resize((980, 1080), Image.LANCZOS)
        bg = page.resize((1920, int(page.height * 1920 / page.width))).crop((0, 200, 1920, 1280)).filter(ImageFilter.GaussianBlur(25)).point(lambda v: int(v * 0.35))
        bg.paste(fg, (470, 0)); bg = bg.resize((3840, 2160), Image.LANCZOS); bg.save(f"{DL}/cards/pg_{k}.png")
        vf = "zoompan=z='min(zoom+0.0004,1.3)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=600:s=1920x1080:fps=30,format=yuv420p"
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-i", f"{DL}/cards/pg_{k}.png", "-vf", vf, "-frames:v", "600", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-t", "20", out])
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", out, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-c:v", "copy", "-c:a", "aac", "-shortest", out + ".a.mp4"]); os.replace(out + ".a.mp4", out)
        meta_add(f"pg_s32_{k}", {"cuts": [], "card": 1})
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
    im.save(f"{DL}/cards/{name}.jpg", quality=94)
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", f"{DL}/cards/{name}.jpg", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
         "-filter_complex", "[0:v]scale=7680:-2,zoompan=z='1+0.0003*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=600:s=1920x1080:fps=30,format=yuv420p[v]",
         "-map", "[v]", "-map", "1:a", "-t", "20", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-c:a", "aac", f"{CL}/{name}.mp4"])
    meta_add(name, {"cuts": [], "card": 1})
def cards():
    F1 = "Army history, Kendrick, p.136"
    card("card_s32_1200", "RED CROSS BLOOD DONATIONS · NOV 1941", [("1,200", 340, MON), ("A WEEK", 120, GAUZE)], F1)
    card("card_s32_4600", "DECEMBER 1941 · AFTER PEARL HARBOR", [("4,600", 340, MON), ("A WEEK", 120, GAUZE)], F1)
    card("card_s32_50k", "END OF APRIL · THEN SEPTEMBER 1943", [("50,000+", 230, MON), ("100,000", 230, MON), ("A WEEK", 100, GAUZE)], F1)
    card("card_s32_110k", "JAN-JUL 1944 · AVERAGE PER WEEK", [("110,923", 260, MON), ("PINTS A WEEK", 110, GAUZE)], F1)
    card("card_s32_2sec", "BASED ON A 48-HOUR WORKING WEEK", [("1 PINT", 260, MON), ("EVERY 2", 200, MON), ("SECONDS", 200, MON)], F1)
    card("card_s32_201k", "UNITS SHIPPED · ARMY FINAL REPORT", [("201,105", 250, MON), ("UNITS OF BLOOD", 100, GAUZE), ("WHOLE AIRLIFT TO EUROPE", 70, GAUZE)], "Army history, Kendrick, p.560")
# footage composites: (file, vf-crop, [(start,end)...]); normalised to 1280x720 30 fps square pixels
def N(crop, fr="framerate=fps=30"): return f"{crop},scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,setsar=1,{fr},format=yuv420p"   # 24p/29p sources: blend to 30p (plain fps=30 duplicates frames = REPEAT)
PH = ("f/ph.mp4", N("crop=640:340:0:0"))           # NPC-16231 Pearl Harbor Activities 04/1942 (US Navy)
CAM = ("f/a34265.ogv", N("crop=400:298:0:0", "fps=30"))      # arc.34265 A-1-5 1st Air Cavalry 1971 (NARA 111-LC-56667)
TET = ("f/rts.mp4", N("crop=480:300:80:0"))        # 81964 'Ready to Strike' Big Picture 25th Inf Div 1966-68 (timecode cropped)
NAT = ("f/nats.mp4", N("crop=480:360:0:0", "fps=30"))        # NATS_1944 Naval Air Transport Service (US Navy 1944)
LOD = ("f/loading.mp4", N("crop=640:400:102:0"))   # 86354 Loading of Cargo Aircraft 1943 (US Army Air Forces training film; Periscope copy, watermark cropped)
COMP = {
 "k32_nat": [(LOD, 360, 368), (LOD, 90, 98), (LOD, 150, 158), (LOD, 210, 218), (LOD, 270, 278), (LOD, 300, 308), (LOD, 330, 338), (LOD, 390, 398)],
 "k32_cam": [(CAM, 941, 948), (CAM, 957, 963), (CAM, 989, 996), (CAM, 1041, 1049), (CAM, 1053, 1059), (CAM, 1069, 1075)],
 "k32_tet": [(TET, 1089, 1097), (TET, 760, 766), (TET, 792, 797), (TET, 286, 295), (TET, 217, 224), (TET, 1101, 1105), (TET, 265, 271)],
 "k32_air": [(NAT, 120, 128), (LOD, 450, 458), (NAT, 228, 236), (LOD, 794, 802), (NAT, 408, 416), (LOD, 420, 426), (NAT, 156, 162), (LOD, 690, 698)],
}
def clips(only=None):
    for name, wins in COMP.items():
        if only and name not in only: continue
        parts = []; t = 0.0; cuts = []
        for (src, vf), a, b in wins:
            o = f"{TMP}/{name}_{len(parts)}.mp4"
            run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(a), "-i", f"{DL}/{src}", "-t", f"{b - a:.3f}", "-vf", vf, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", o])
            parts.append(o); t += b - a; cuts.append(round(t, 2))
        lst = f"{TMP}/{name}.txt"; open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest", "-c:v", "copy", "-c:a", "aac", "-b:a", "64k", f"{CL}/{name}.mp4"])
        meta_add(name, {"cuts": cuts[:-1]}); print("made", name, round(t, 1), cuts, flush=True)
if __name__ == "__main__":
    a = sys.argv[1:] or ["docs", "cards", "clips"]
    if "docs" in a: docs()
    if "cards" in a: cards()
    if "clips" in a: clips()
